
from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER
    path(
        'customer/transaction-history/',
        views.transaction_history,
        name='transaction_history'
    ),
    path(
        'customer/transfer-money/',
        views.transfer_money,
        name='transfer_money'
    ),
    path(
        'customer/transaction-details/<int:transaction_id>/',
        views.transaction_detail,
        name='transaction_detail'
    ),

    # BANK
    path(
        'bank/transactions/',
        views.bank_transactions,
        name='bank_transactions'
    ),
    path(
        'bank/transaction-details/<int:transaction_id>/',
        views.bank_transaction_detail,
        name='bank_transaction_detail'
    ),

    # ADMIN
    path(
        'admin/transactions/',
        views.admin_transactions,
        name='admin_transactions'
    ),
    path(
        'admin/transaction-details/<int:transaction_id>/',
        views.admin_transaction_detail,
        name='admin_transaction_detail'
    ),
]
