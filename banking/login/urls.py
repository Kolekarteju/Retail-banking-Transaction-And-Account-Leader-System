from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # Signup and Login
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),

    # Customer
    path(
        'customer/dashboard/',
        views.customer_dashboard,
        name='customer_dashboard'
    ),

    path(
        'customer/profile/',
        views.customer_profile,
        name='customer_profile'
    ),

    # Bank
    path(
        'bank/dashboard/',
        views.bank_dashboard,
        name='bank_dashboard'
    ),

    # Admin
    path(
        'admin/dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    # Logout
    path('logout/', views.logout_view, name='logout'),

]