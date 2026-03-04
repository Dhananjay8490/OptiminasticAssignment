from django.db import models

# Create your models here.
class Account(models.Model):
    accountNo = models.CharField(max_length=1000)
    balance = models.CharField(max_length=1000)
    createdAt = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.accountNo