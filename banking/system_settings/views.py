from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from login.views import role_required
from login.models import Login

from .models import SystemSettings
from .forms import SystemSettingsForm


# 1. View System Settings

@role_required('admin')
def admin_system_settings(request):

    settings_details = SystemSettings.objects.select_related(
        'updated_by'
    ).all().order_by('setting_id')

    return render(
        request,
        'admin/system_settings.html',
        {'settings_details': settings_details}
    )


# 2. Add System Setting

@role_required('admin')
def admin_add_system_setting(request):

    if request.method == 'POST':

        form = SystemSettingsForm(request.POST)

        if form.is_valid():

            setting = form.save(commit=False)

            setting.updated_by = get_object_or_404(
                Login,
                user_id=request.session.get('user_id')
            )

            setting.save()

            messages.success(
                request,
                'System setting added successfully.'
            )

            return redirect('admin_system_settings')

    else:

        form = SystemSettingsForm()

    return render(
        request,
        'admin/system_setting_form.html',
        {
            'form': form,
            'page_title': 'Add System Setting'
        }
    )


# 3. Edit System Setting

@role_required('admin')
def admin_edit_system_setting(request, setting_id):

    setting = get_object_or_404(
        SystemSettings,
        setting_id=setting_id
    )

    if request.method == 'POST':

        form = SystemSettingsForm(
            request.POST,
            instance=setting
        )

        if form.is_valid():

            updated_setting = form.save(commit=False)

            updated_setting.updated_by = get_object_or_404(
                Login,
                user_id=request.session.get('user_id')
            )

            updated_setting.save()

            messages.success(
                request,
                'System setting updated successfully.'
            )

            return redirect('admin_system_settings')

    else:

        form = SystemSettingsForm(instance=setting)

    return render(
        request,
        'admin/system_setting_form.html',
        {
            'form': form,
            'page_title': 'Edit System Setting'
        }
    )


# 4. Delete System Setting

@role_required('admin')
def admin_delete_system_setting(request, setting_id):

    setting = get_object_or_404(
        SystemSettings,
        setting_id=setting_id
    )

    if request.method == 'POST':

        setting.delete()

        messages.success(
            request,
            'System setting deleted successfully.'
        )

    return redirect('admin_system_settings')