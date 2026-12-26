
from django.shortcuts import render

from login.views import role_required
from accounts.models import Accounts
from .models import LedgerEntries


# CUSTOMER - ACCOUNT LEDGER
@role_required('customer')
def account_ledger(request):

    customer_id = request.session.get('user_id')

    customer_accounts = Accounts.objects.filter(
        customer_id=customer_id
    )

    ledger_details = LedgerEntries.objects.filter(
        account_id__in=customer_accounts
    ).select_related(
        'account_id',
        'transaction_id'
    ).order_by('-entry_date')

    context = {
        'ledger_details': ledger_details
    }

    return render(
        request,
        'customer/account_ledger.html',
        context
    )

# BANK - VIEW ALL LEDGER ENTRIES
@role_required('bank')
def bank_ledger(request):

    ledger_details = LedgerEntries.objects.select_related(
        'account_id',
        'transaction_id'
    ).all().order_by('-entry_date')

    return render(
        request,
        'bank/ledger.html',
        {'ledger_details': ledger_details}
    )
@role_required('admin')
def admin_ledger(request):
    ledger_details = LedgerEntries.objects.select_related(
        'account_id',
        'transaction_id'
    ).all().order_by('-entry_date')

    return render(
        request,
        'admin/ledger.html',
        {'ledger_details': ledger_details}
    )