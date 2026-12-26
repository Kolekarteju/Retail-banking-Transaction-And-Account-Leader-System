
from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER
    path(
        'customer/queries/',
        views.customer_queries,
        name='customer_queries'
    ),

    # BANK
    path(
        'bank/customer-queries/',
        views.bank_customer_queries,
        name='bank_customer_queries'
    ),
    path(
        'bank/update-query-status/<int:query_id>/',
        views.update_query_status,
        name='update_query_status'
    ),

    # ADMIN
    path(
        'admin/customer-queries/',
        views.admin_customer_queries,
        name='admin_customer_queries'
    ),
    path(
        'admin/update-customer-query-status/<int:query_id>/',
        views.admin_update_customer_query_status,
        name='admin_update_customer_query_status'
    ),
]
