

from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from django.contrib import messages

from login.views import role_required
from accounts.models import Accounts
from ledger_entries.models import LedgerEntries
from .models import Transactions


# CUSTOMER - TRANSACTION HISTORY
@role_required('customer')
def transaction_history(request):

    customer_id = request.session.get('user_id')

    customer_accounts = Accounts.objects.filter(
        customer_id=customer_id
        
    )

    transaction_details = Transactions.objects.filter(
        Q(from_account_id__in=customer_accounts) |
        Q(to_account_id__in=customer_accounts)
    ).select_related(
        'from_account_id',
        'to_account_id'
    ).order_by('-trans_date')

    context = {
        'transaction_details': transaction_details
    }

    return render(
        request,
        'customer/transaction_history.html',
        context
    )


# CUSTOMER - TRANSFER MONEY
@role_required('customer')
def transfer_money(request):

    customer_id = request.session.get('user_id')

    customer_accounts = Accounts.objects.filter(
        customer_id=customer_id,
        status__iexact='Active'
    ).select_related('type_id')

    if request.method == 'POST':

        sender_id = request.POST.get('from_account_id')
        receiver_number = request.POST.get('to_account_number', '').strip()
        amount_text = request.POST.get('amount', '').strip()
        description = request.POST.get('description', '').strip()

        try:
            sender_id = int(sender_id)
            amount = Decimal(amount_text)

            if not amount.is_finite() or amount <= 0:
                raise ValueError

        except (TypeError, ValueError, InvalidOperation):
            messages.error(request, 'Enter a valid account and amount.')
            return render(request, 'customer/transfer_money.html', {
                'customer_accounts': customer_accounts
            })

        try:
            # Find receiver account before locking both accounts
            receiver = Accounts.objects.get(
                account_number=receiver_number
            )

            # Lock both accounts in account ID order
            account_ids = sorted([sender_id, receiver.account_id])

            with transaction.atomic():

                locked_accounts = list(
                    Accounts.objects.select_for_update()
                    .filter(account_id__in=account_ids)
                    .select_related('type_id')
                    .order_by('account_id')
                )

                account_map = {
                    account.account_id: account
                    for account in locked_accounts
                }

                sender = account_map.get(sender_id)
                receiver_account = account_map.get(receiver.account_id)

                if sender is None or receiver_account is None:
                    messages.error(request, 'Account not found.')

                elif sender.customer_id != customer_id:
                    messages.error(request, 'You cannot use another customer account.')

                elif sender.account_id == receiver_account.account_id:
                    messages.error(request, 'Sender and receiver accounts cannot be the same.')

                elif sender.status.lower() != 'active' or receiver_account.status.lower() != 'active':
                    messages.error(request, 'Both accounts must be active.')

                elif amount > sender.type_id.transfer_limit:
                    messages.error(request, 'Transfer amount exceeds your account limit.')

                elif sender.balance < amount:
                    messages.error(request, 'Insufficient account balance.')

                elif sender.balance - amount < sender.type_id.min_balance:
                    messages.error(request, 'Minimum balance requirement will not be maintained.')

                else:

                    # Calculate updated balances
                    sender.balance -= amount
                    receiver_account.balance += amount

                    # Save updated balances
                    sender.save(update_fields=['balance'])
                    receiver_account.save(update_fields=['balance'])

                    # Create transaction record
                    new_transaction = Transactions.objects.create(
                        from_account_id=sender,
                        to_account_id=receiver_account,
                        trans_type='Transfer',
                        amount=amount,
                        status='Completed',
                        description=description or 'Money transfer',
                        trans_date=timezone.now()
                    )

                    # Create sender's debit ledger entry
                    LedgerEntries.objects.create(
                        transaction_id=new_transaction,
                        account_id=sender,
                        entry_type='Debit',
                        amount=amount,
                        balance_after=sender.balance,
                        entry_date=timezone.now()
                    )

                    # Create receiver's credit ledger entry
                    LedgerEntries.objects.create(
                        transaction_id=new_transaction,
                        account_id=receiver_account,
                        entry_type='Credit',
                        amount=amount,
                        balance_after=receiver_account.balance,
                        entry_date=timezone.now()
                    )

                    messages.success(
                        request,
                        'Money transferred successfully.'
                    )

                    return redirect('transaction_history')

        except Accounts.DoesNotExist:
            messages.error(request, 'Receiver account does not exist.')

        except Exception:
            messages.error(
                request,
                'Transfer could not be completed. Please try again.'
            )

    return render(
        request,
        'customer/transfer_money.html',
        {'customer_accounts': customer_accounts}
    )


# CUSTOMER - TRANSACTION DETAILS
@role_required('customer')
def transaction_detail(request, transaction_id):

    customer_id = request.session.get('user_id')

    customer_accounts = Accounts.objects.filter(
        customer_id=customer_id
    )

    transaction_record = get_object_or_404(
        Transactions.objects.filter(
            Q(from_account_id__in=customer_accounts) |
            Q(to_account_id__in=customer_accounts)
        ).select_related(
            'from_account_id',
            'to_account_id'
        ),
        transaction_id=transaction_id
    )

    return render(
        request,
        'customer/transaction_detail.html',
        {'transaction': transaction_record}
    )


# BANK - VIEW ALL TRANSACTIONS
@role_required('bank')
def bank_transactions(request):

    transaction_details = Transactions.objects.select_related(
        'from_account_id',
        'to_account_id'
    ).all().order_by('-trans_date')

    return render(
        request,
        'bank/transactions.html',
        {'transaction_details': transaction_details}
    )


# BANK - VIEW TRANSACTION DETAILS
@role_required('bank')
def bank_transaction_detail(request, transaction_id):

    transaction_record = get_object_or_404(
        Transactions.objects.select_related(
            'from_account_id',
            'to_account_id'
        ),
        transaction_id=transaction_id
    )

    return render(
        request,
        'bank/transaction_detail.html',
        {'transaction': transaction_record}
    )

# ADMIN TRANSACTION MANAGEMENT

@role_required('admin')
def admin_transactions(request):

    transaction_details = Transactions.objects.select_related(
        'from_account_id',
        'to_account_id'
    ).all().order_by('-trans_date')

    context = {
        'transaction_details': transaction_details
    }

    return render(
        request,
        'admin/transactions.html',
        context
    )


# ADMIN TRANSACTION DETAILS

@role_required('admin')
def admin_transaction_detail(request, transaction_id):

    transaction_record = get_object_or_404(
        Transactions.objects.select_related(
            'from_account_id',
            'to_account_id'
        ),
        transaction_id=transaction_id
    )

    return render(
        request,
        'admin/transaction_detail.html',
        {'transaction': transaction_record}
    )
