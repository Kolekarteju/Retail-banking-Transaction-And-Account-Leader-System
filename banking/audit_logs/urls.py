from django.urls import path
from . import views

urlpatterns = [
    path(
        'admin/audit-logs/',
        views.admin_audit_logs,
        name='admin_audit_logs'
    ),
]