from django.db import models
#create your model here
class AccountType(models.Model):
    type_id = models.AutoField(primary_key=True)
    type_name = models.CharField(max_length=100, null=False, unique=True)
    min_balance = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    transfer_limit = models.DecimalField(max_digits=15,decimal_places=2,null=False)
    
    class Meta:
        db_table = 'account_types'