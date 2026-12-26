
from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER
    path(
        'customer/my-account/',
        views.my_account,
        name='my_account'
    ),

    # BANK
    path(
        'bank/accounts/',
        views.bank_accounts,
        name='bank_accounts'
    ),

    path(
        'bank/account-details/<int:account_id>/',
        views.bank_account_detail,
        name='bank_account_detail'
    ),

    path(
        'bank/update-account-status/<int:account_id>/',
        views.update_account_status,
        name='update_account_status'
    ),

    path(
    'admin/accounts/',
    views.admin_accounts,
    name='admin_accounts'
   ),

    path(
    'admin/account-details/<int:account_id>/',
    views.admin_account_detail,
    name='admin_account_detail'
    ),

     path(
    'admin/update-account-status/<int:account_id>/',
    views.admin_update_account_status,
    name='admin_update_account_status'
    ),
        # ADMIN - VIEW ALL USERS
    path(
        'admin/users/',
        views.admin_users,
        name='admin_users'
    ),
        # ADMIN - UPDATE USER STATUS
    path(
        'admin/update-user-status/<int:user_id>/',
        views.admin_update_user_status,
        name='admin_update_user_status'
    ),
]
