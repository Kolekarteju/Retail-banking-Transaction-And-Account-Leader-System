from django.db import models
#create your models here
class CustomerQueries(models.Model):
    query_id = models.AutoField(primary_key=True)
    customer_id = models.IntegerField(null=False)
    trans_id = models.IntegerField(null=False)
    subject = models.CharField(max_length=255,null=False)
    status = models.CharField(max_length=20,null=False)

    class Meta:
        db_table = 'customer_queries'