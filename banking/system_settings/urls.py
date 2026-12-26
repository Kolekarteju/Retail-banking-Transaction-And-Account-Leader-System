from django.urls import path
from . import views

urlpatterns = [

    path(
        'admin/system-settings/',
        views.admin_system_settings,
        name='admin_system_settings'
    ),

    path(
        'admin/add-system-setting/',
        views.admin_add_system_setting,
        name='admin_add_system_setting'
    ),

    path(
        'admin/edit-system-setting/<int:setting_id>/',
        views.admin_edit_system_setting,
        name='admin_edit_system_setting'
    ),

    path(
        'admin/delete-system-setting/<int:setting_id>/',
        views.admin_delete_system_setting,
        name='admin_delete_system_setting'
    ),

]