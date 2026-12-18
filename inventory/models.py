from django.db import models
from django.db.models import Q

class InventoryRecord(models.Model):
    ROLE_CHOICES = [
        ("owner", "Owner"),
        ("agent", "Agent"),
        ("requester", "Requester"),
    ]
    sku = models.CharField(max_length=50, db_index=True)
    name = models.CharField(max_length=120)
    quantity = models.IntegerField()
    warehouse = models.CharField(max_length=50)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="requester")

    class Meta:
        ordering = ["sku", "warehouse", "id"]
        constraints = [
            models.CheckConstraint(condition=Q(quantity__gte=0), name="inventory_quantity_non_negative")
        ]

    def __str__(self):
        return f"{self.sku} - {self.name} ({self.quantity})"
