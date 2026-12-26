from django.db import models
#create your model here
class AuditLogs(models.Model):
    log_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey('login.Login',on_delete=models.PROTECT,db_column='user_id',null=False)
    trans_id = models.IntegerField(null=False)
    action = models.CharField(max_length=255,null=False)
    logged_at = models.DateTimeField(null=False)
    class Meta:
        db_table = 'audit_logs'