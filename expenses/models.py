from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Transaction(models.Model):
    status_choices = [
        ("E", "Доход"),
        ("P", "Расход")
    ]
    amount = models.DecimalField(max_digits=6, decimal_places=2)
    comment = models.CharField(max_length=60)
    date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=2,
                              choices=status_choices,
                              verbose_name="Вид операции")
    user = models.ForeignKey(User, on_delete=models.CASCADE)



    def get_absolute_url(self):
        return reverse("home")
