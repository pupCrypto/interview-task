from django.db import models


class Payouts(models.Model):
    id = models.AutoField(primary_key=True)
    amount = models.IntegerField()
    currency = models.CharField(
        max_length=10, choices=(('USD', 'USD'), ('EUR', 'EUR'), ('RUB', 'RUB')),
    )
    status = models.CharField(
        max_length=10,
        choices=(('pending', 'pending'), ('processing', 'processing'), ('done', 'done')),
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    description = models.CharField(
        max_length=255, blank=True, null=True)
