from django.db import models

# Create your models here.

class Transactions(models.Model):
    title = models.CharField(max_length=500)
    amount  = models.FloatField()
    transaction_type = models.CharField(max_length=100, choices=[('CREDIT','CREDIT'),('DEBIT','DEBIT')])

    def save(self, *args, **kwargs):
        if self.transaction_type == 'DEBIT':
            self.amount = -abs(self.amount)
             
        return super().save(*args, **kwargs)    
    

    # async function getData(){ 
    #    const data = await fetch(http://127.0.0.1:8000/api/get-transactions/).then((res)=>res.json())
    #    console.log(data)
    # }