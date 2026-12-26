

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from login.views import role_required
from .models import Accounts
from login.models import Login

# CUSTOMER - MY ACCOUNT
@role_required('customer')
def my_account(request):

    customer_id = request.session.get('user_id')

    account_details = Accounts.objects.filter(
        customer_id=customer_id
    ).select_related('type_id')

    context = {
        'account_details': account_details
    }

    return render(
        request,
        'customer/my_account.html',
        context
    )


# BANK - VIEW ALL CUSTOMER ACCOUNTS
@role_required('bank')
def bank_accounts(request):

    account_details = Accounts.objects.select_related(
        'type_id'
    ).all().order_by('account_id')

    return render(
        request,
        'bank/accounts.html',
        {'account_details': account_details}
    )


# BANK - VIEW ACCOUNT DETAILS
@role_required('bank')
def bank_account_detail(request, account_id):

    account = get_object_or_404(
        Accounts.objects.select_related('type_id'),
        account_id=account_id
    )

    return render(
        request,
        'bank/account_detail.html',
        {'account': account}
    )


# BANK - UPDATE ACCOUNT STATUS
@role_required('bank')
def update_account_status(request, account_id):

    account = get_object_or_404(
        Accounts,
        account_id=account_id
    )

    if request.method == 'POST':

        new_status = request.POST.get(
            'status', ''
        ).strip().lower()

        allowed_statuses = [
            'active',
            'inactive',
            'blocked'
        ]

        if new_status not in allowed_statuses:
            messages.error(request, 'Invalid account status.')

        else:
            account.status = new_status.capitalize()

            account.save(update_fields=['status'])

            messages.success(
                request,
                'Account status updated successfully.'
            )

        return redirect(
            'bank_account_detail',
            account_id=account.account_id
        )

    return redirect(
        'bank_account_detail',
        account_id=account.account_id
    )

# ADMIN ACCOUNT MANAGEMENT

@role_required('admin')
def admin_accounts(request):

    account_details = Accounts.objects.select_related(
        'type_id'
    ).all().order_by('account_id')

    context = {
        'account_details': account_details
    }

    return render(
        request,
        'admin/accounts.html',
        context
    )


# ADMIN ACCOUNT DETAILS

@role_required('admin')
def admin_account_detail(request, account_id):

    account = get_object_or_404(
        Accounts.objects.select_related('type_id'),
        account_id=account_id
    )

    return render(
        request,
        'admin/account_detail.html',
        {'account': account}
    )


# ADMIN UPDATE ACCOUNT STATUS

@role_required('admin')
def admin_update_account_status(request, account_id):

    account = get_object_or_404(
        Accounts,
        account_id=account_id
    )

    if request.method == 'POST':

        new_status = request.POST.get(
            'status', ''
        ).strip().lower()

        allowed_statuses = [
            'active',
            'inactive',
            'blocked'
        ]

        if new_status not in allowed_statuses:

            messages.error(
                request,
                'Invalid account status.'
            )

        else:

            account.status = new_status.capitalize()

            account.save(update_fields=['status'])

            messages.success(
                request,
                'Account status updated successfully.'
            )

        return redirect(
            'admin_account_detail',
            account_id=account.account_id
        )

    return redirect(
        'admin_account_detail',
        account_id=account.account_id
    )
# ADMIN - VIEW ALL USERS

from login.models import Login

@role_required('admin')
def admin_users(request):

    users = Login.objects.all().order_by('user_id')

    return render(
        request,
        'admin/users.html',
        {'users': users}
    )
# ADMIN - USER MANAGEMENT
@role_required('admin')
def admin_users(request):

    users = Login.objects.all().order_by('user_id')

    return render(
        request,
        'admin/users.html',
        {'users': users}
    )
# ADMIN - UPDATE USER STATUS

@role_required('admin')
def admin_update_user_status(request, user_id):

    user = get_object_or_404(
        Login,
        user_id=user_id
    )

    # Prevent admin from changing their own status
    if user.user_id == request.session.get('user_id'):
        messages.error(
            request,
            'You cannot change your own status.'
        )
        return redirect('admin_users')

    if request.method == 'POST':

        new_status = request.POST.get(
            'status', ''
        ).strip().lower()

        allowed_statuses = [
            'active',
            'inactive',
            'blocked'
        ]

        if new_status not in allowed_statuses:

            messages.error(
                request,
                'Invalid user status.'
            )

        else:

            user.status = new_status
            user.save(update_fields=['status'])

            messages.success(
                request,
                'User status updated successfully.'
            )

        return redirect('admin_users')

    return redirect('admin_users')
