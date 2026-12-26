
from django.urls import path
from . import views

urlpatterns = [

    path(
        'admin/account-types/',
        views.admin_account_types,
        name='admin_account_types'
    ),

    path(
        'admin/add-account-type/',
        views.admin_add_account_type,
        name='admin_add_account_type'
    ),

    path(
        'admin/edit-account-type/<int:type_id>/',
        views.admin_edit_account_type,
        name='admin_edit_account_type'
    ),

    path(
        'admin/delete-account-type/<int:type_id>/',
        views.admin_delete_account_type,
        name='admin_delete_account_type'
    ),

]
