
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from login.views import role_required
from .models import AccountType
from .forms import AccountTypeForm


# VIEW ALL ACCOUNT TYPES
@role_required('admin')
def admin_account_types(request):

    account_types = AccountType.objects.all().order_by('type_id')

    context = {
        'account_types': account_types
    }

    return render(
        request,
        'admin/account_types.html',
        context
    )


# ADD ACCOUNT TYPE
@role_required('admin')
def admin_add_account_type(request):

    if request.method == 'POST':

        form = AccountTypeForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Account type added successfully.'
            )

            return redirect('admin_account_types')

    else:
        form = AccountTypeForm()

    return render(
        request,
        'admin/account_types_form.html',
        {
            'form': form,
            'page_title': 'Add Account Type'
        }
    )


# EDIT ACCOUNT TYPE
@role_required('admin')
def admin_edit_account_type(request, type_id):

    account_type = get_object_or_404(
        AccountType,
        type_id=type_id
    )

    if request.method == 'POST':

        form = AccountTypeForm(
            request.POST,
            instance=account_type
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Account type updated successfully.'
            )

            return redirect('admin_account_types')

    else:
        form = AccountTypeForm(instance=account_type)

    return render(
        request,
        'admin/account_types_form.html',
        {
            'form': form,
            'page_title': 'Edit Account Type'
        }
    )


# DELETE ACCOUNT TYPE
@role_required('admin')
def admin_delete_account_type(request, type_id):

    account_type = get_object_or_404(
        AccountType,
        type_id=type_id
    )

    if request.method == 'POST':

        try:
            account_type.delete()

            messages.success(
                request,
                'Account type deleted successfully.'
            )

        except Exception:
            messages.error(
                request,
                'Cannot delete this account type because it is being used by an account.'
            )

    return redirect('admin_account_types')
