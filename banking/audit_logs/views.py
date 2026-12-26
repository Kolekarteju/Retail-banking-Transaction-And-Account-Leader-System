from django.shortcuts import render
from login.views import role_required
from .models import AuditLogs


@role_required('admin')
def admin_audit_logs(request):

    audit_details = AuditLogs.objects.select_related(
        'user_id'
    ).all().order_by('-logged_at')

    return render(
        request,
        'admin/audit_logs.html',
        {'audit_details': audit_details}
    )