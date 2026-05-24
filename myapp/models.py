from django.db import models
class Expense(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    amount = models.IntegerField()
    date = models.DateField(auto_now=True)
    def __str__(self):
        return self.name