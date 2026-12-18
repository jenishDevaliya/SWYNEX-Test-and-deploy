from django import forms
from .models import InventoryRecord

class InventoryRecordForm(forms.ModelForm):
    class Meta:
        model = InventoryRecord
        fields = ["sku", "name", "quantity", "warehouse", "role"]
        widgets = {
            "sku": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "quantity": forms.NumberInput(attrs={"class": "form-control", "min": "0"}),
            "warehouse": forms.TextInput(attrs={"class": "form-control"}),
            "role": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_sku(self):
        value = self.cleaned_data["sku"].strip()
        if not value:
            raise forms.ValidationError("SKU is required.")
        return value

    def clean_name(self):
        value = self.cleaned_data["name"].strip()
        if not value:
            raise forms.ValidationError("Product name is required.")
        return value

    def clean_warehouse(self):
        value = self.cleaned_data["warehouse"].strip()
        if not value:
            raise forms.ValidationError("Warehouse is required.")
        return value

    def clean_quantity(self):
        value = self.cleaned_data["quantity"]
        if value < 0:
            raise forms.ValidationError("Quantity cannot be negative.")
        return value
