from django.db import models
#create your models here
class Login(models.Model):
    user_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100, null=False)
    email = models.CharField(max_length=100, null=False, unique=True)
    phone = models.CharField(max_length=20, unique=True)
    password_hash = models.TextField(null=False)
    role = models.CharField(max_length=20,choices=[('admin', 'Admin'),('bank', 'Bank'),('customer', 'Customer')],null=False)
    status = models.CharField(max_length=20,choices=[('active', 'Active'),('inactive', 'Inactive'),('blocked', 'Blocked')],null=False)
    created_at = models.DateTimeField(null=False)
    class Meta:
        db_table = 'login'