from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import InventoryRecordForm
from .models import InventoryRecord

@login_required
@permission_required("inventory.view_inventoryrecord", raise_exception=True)
def inventory_list(request):
    records = InventoryRecord.objects.all()
    search = request.GET.get("search", "").strip()
    warehouse = request.GET.get("warehouse", "").strip()
    if search:
        records = records.filter(Q(sku__icontains=search) | Q(name__icontains=search))
    if warehouse:
        records = records.filter(warehouse=warehouse)
    warehouses = InventoryRecord.objects.values_list("warehouse", flat=True).distinct().order_by("warehouse")
    return render(request, "inventory/inventory_list.html", {
        "records": records,
        "search": search,
        "selected_warehouse": warehouse,
        "warehouses": warehouses,
        "total_records": InventoryRecord.objects.count(),
        "total_quantity": InventoryRecord.objects.aggregate(total=Sum("quantity"))["total"] or 0,
        "can_add": request.user.has_perm("inventory.add_inventoryrecord"),
        "can_change": request.user.has_perm("inventory.change_inventoryrecord"),
        "can_delete": request.user.has_perm("inventory.delete_inventoryrecord"),
    })

@login_required
@permission_required("inventory.add_inventoryrecord", raise_exception=True)
def inventory_add(request):
    form = InventoryRecordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Inventory record added.")
        return redirect("inventory_list")
    return render(request, "inventory/inventory_form.html", {"form": form, "title": "Add Inventory"})

@login_required
@permission_required("inventory.change_inventoryrecord", raise_exception=True)
def inventory_edit(request, pk):
    record = get_object_or_404(InventoryRecord, pk=pk)
    form = InventoryRecordForm(request.POST or None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Inventory record updated.")
        return redirect("inventory_list")
    return render(request, "inventory/inventory_form.html", {"form": form, "title": "Edit Inventory"})

@login_required
@permission_required("inventory.delete_inventoryrecord", raise_exception=True)
def inventory_delete(request, pk):
    record = get_object_or_404(InventoryRecord, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Inventory record deleted.")
        return redirect("inventory_list")
    return render(request, "inventory/inventory_confirm_delete.html", {"record": record})
