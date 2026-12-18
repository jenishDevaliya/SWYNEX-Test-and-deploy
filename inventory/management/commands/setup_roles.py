from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = "Create Owner, Agent and Requester groups with inventory permissions."

    def handle(self, *args, **options):
        mapping = {
            "Owner": ["view_inventoryrecord", "add_inventoryrecord", "change_inventoryrecord", "delete_inventoryrecord"],
            "Agent": ["view_inventoryrecord", "add_inventoryrecord", "change_inventoryrecord"],
            "Requester": ["view_inventoryrecord"],
        }
        for group_name, codenames in mapping.items():
            group, _ = Group.objects.get_or_create(name=group_name)
            permissions = Permission.objects.filter(
                content_type__app_label="inventory",
                codename__in=codenames,
            )
            group.permissions.set(permissions)
            self.stdout.write(self.style.SUCCESS(f"{group_name}: {permissions.count()} permissions assigned"))
        self.stdout.write(self.style.SUCCESS("Role groups configured."))
