from django.db import models
#create your model here
class Accounts(models.Model):
    account_id = models.AutoField(primary_key=True)
    customer_id = models.IntegerField(null=False)
    type_id = models.ForeignKey( 'account_type.AccountType',on_delete=models.PROTECT,db_column='type_id',null=False)
    account_number = models.CharField(max_length=50,null=False,unique=True)
    balance = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    status = models.CharField(max_length=20,null=False)
    class Meta:
        db_table = 'accounts'