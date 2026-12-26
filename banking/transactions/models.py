from django.db import models
#create your models here

class Transactions(models.Model):
    transaction_id = models.BigAutoField(primary_key=True)
    from_account_id = models.ForeignKey('accounts.Accounts',on_delete=models.PROTECT,db_column='from_account_id',null=False,
                                        related_name='outgoing_transactions')
    to_account_id = models.ForeignKey('accounts.Accounts',on_delete=models.PROTECT,db_column='to_account_id',null=False,
                                      related_name='incoming_transactions')
    trans_type = models.CharField(max_length=20,null=False)
    amount = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    status = models.CharField(max_length=20,null=False)
    description = models.CharField(max_length=255,null=True)
    trans_date = models.DateTimeField(null=False)
    class Meta:
        db_table = 'transactions'