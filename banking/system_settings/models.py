from django.db import models
# Create your models here.
class SystemSettings(models.Model):
    setting_id = models.AutoField(primary_key=True)
    updated_by = models.ForeignKey('login.Login',on_delete=models.PROTECT,db_column='updated_by',null=False)
    setting_key = models.CharField(max_length=100,null=False,unique=True)
    setting_value = models.CharField(max_length=255,null=False)
    class Meta:
        db_table = 'system_settings'