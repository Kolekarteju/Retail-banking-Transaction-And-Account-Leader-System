
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from login.views import role_required
from .models import CustomerQueries
from accounts.models import Accounts
from transactions.models import Transactions
from .models import CustomerQueries
from django.db.models import Q


# CUSTOMER - SUBMIT AND VIEW QUERIES
@role_required('customer')
def customer_queries(request):

    customer_id = request.session.get('user_id')

    customer_accounts = Accounts.objects.filter(
        customer_id=customer_id
    )

    customer_transactions = Transactions.objects.filter(
    Q(from_account_id__in=customer_accounts) |
    Q(to_account_id__in=customer_accounts)
)

    if request.method == 'POST':
        subject = request.POST.get('subject', '').strip()
        trans_id = request.POST.get('trans_id', '').strip()

        try:
            trans_id = int(trans_id)
        except (TypeError, ValueError):
            messages.error(request, 'Please select a valid transaction.')

        else:
            if not subject:
                messages.error(request, 'Please enter your query subject.')

            elif not customer_transactions.filter(
                transaction_id=trans_id
            ).exists():
                messages.error(request, 'Invalid transaction selected.')

            else:
                CustomerQueries.objects.create(
                    customer_id=customer_id,
                    trans_id=trans_id,
                    subject=subject,
                    status='Open'
                )

                messages.success(request, 'Your query was submitted successfully.')

                return redirect('customer_queries')

    query_details = CustomerQueries.objects.filter(
        customer_id=customer_id
    ).order_by('-query_id')

    context = {
        'query_details': query_details,
        'customer_transactions': customer_transactions
    }

    return render(
        request,
        'customer/customer_queries.html',
        context
    )

# BANK - VIEW ALL CUSTOMER QUERIES
@role_required('bank')
def bank_customer_queries(request):

    query_details = CustomerQueries.objects.all().order_by('-query_id')

    return render(
        request,
        'bank/customer_queries.html',
        {'query_details': query_details}
    )


# BANK - UPDATE CUSTOMER QUERY STATUS
@role_required('bank')
def update_query_status(request, query_id):

    query = get_object_or_404(
        CustomerQueries,
        query_id=query_id
    )

    if request.method == 'POST':

        new_status = request.POST.get('status', '').strip().lower()

        allowed_statuses = [
            'open',
            'in progress',
            'resolved',
            'closed'
        ]

        if new_status not in allowed_statuses:
            messages.error(request, 'Invalid query status.')

        else:
            query.status = new_status.title()
            query.save(update_fields=['status'])

            messages.success(
                request,
                'Customer query status updated successfully.'
            )

    return redirect('bank_customer_queries')
@role_required('admin')
def admin_customer_queries(request):

    query_details = CustomerQueries.objects.all().order_by('-query_id')

    return render(
        request,
        'admin/customer_queries.html',
        {'query_details': query_details}
    )


    if request.method == 'POST':

        new_status = request.POST.get('status', '').strip().lower()

        allowed_statuses = [
            'open',
            'in progress',
            'resolved',
            'closed'
        ]

        if new_status not in allowed_statuses:
            messages.error(request, 'Invalid query status.')

        else:
            query.status = new_status.title()
            query.save(update_fields=['status'])

            messages.success(
                request,
                'Customer query status updated successfully.'
            )

    return redirect('admin_customer_queries')
@role_required('admin')
def admin_customer_queries(request):

    query_details = CustomerQueries.objects.all().order_by('-query_id')

    return render(
        request,
        'admin/customer_queries.html',
        {'query_details': query_details}
    )


@role_required('admin')
def admin_update_customer_query_status(request, query_id):

    query = get_object_or_404(
        CustomerQueries,
        query_id=query_id
    )

    if request.method == 'POST':

        new_status = request.POST.get('status', '').strip().lower()

        allowed_statuses = [
            'open',
            'in progress',
            'resolved',
            'closed'
        ]

        if new_status not in allowed_statuses:

            messages.error(request, 'Invalid query status.')

        else:

            query.status = new_status.title()

            query.save(update_fields=['status'])

            messages.success(
                request,
                'Customer query status updated successfully.'
            )

    return redirect('admin_customer_queries')