from django.db import models
#create your models here
class LedgerEntries(models.Model):
    ledger_id = models.AutoField(primary_key=True)
    transaction_id = models.ForeignKey('transactions.Transactions',on_delete=models.PROTECT,db_column='transaction_id',null=False)
    account_id = models.ForeignKey('accounts.Accounts',on_delete=models.PROTECT,db_column='account_id',null=False)
    entry_type = models.CharField(max_length=10,null=False)
    amount = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    balance_after = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    entry_date = models.DateTimeField(null=False)

    class Meta:
        db_table = 'ledger_entries'