
from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER
    path(
        'customer/account-ledger/',
        views.account_ledger,
        name='account_ledger'
    ),

    # BANK
    path(
        'bank/ledger/',
        views.bank_ledger,
        name='bank_ledger'
    ),
    path('admin/ledger/', views.admin_ledger, name='admin_ledger'),

]
