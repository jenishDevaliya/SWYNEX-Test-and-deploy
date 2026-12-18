from django.contrib.auth.models import Group, Permission, User
from django.test import TestCase
from django.urls import reverse
from .models import InventoryRecord

class InventoryPortalTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.record = InventoryRecord.objects.create(
            sku="SKU-001", name="Practice Item", quantity=10, warehouse="WH-A", role="owner"
        )
        cls.owner = cls.make_user("owner_user", ["view_inventoryrecord", "add_inventoryrecord", "change_inventoryrecord", "delete_inventoryrecord"])
        cls.agent = cls.make_user("agent_user", ["view_inventoryrecord", "add_inventoryrecord", "change_inventoryrecord"])
        cls.requester = cls.make_user("requester_user", ["view_inventoryrecord"])

    @classmethod
    def make_user(cls, username, codenames):
        user = User.objects.create_user(username=username, password="Test-pass-12345")
        group, _ = Group.objects.get_or_create(name=f"{username}_group")
        perms = Permission.objects.filter(content_type__app_label="inventory", codename__in=codenames)
        group.permissions.set(perms)
        user.groups.add(group)
        return user

    def test_inventory_model_string_and_non_negative_constraint(self):
        self.assertIn("SKU-001", str(self.record))
        with self.assertRaises(Exception):
            InventoryRecord.objects.create(sku="BAD", name="Bad", quantity=-1, warehouse="WH-A", role="owner")

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(reverse("inventory_list"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_owner_can_view_add_edit_and_delete(self):
        self.client.login(username="owner_user", password="Test-pass-12345")
        self.assertEqual(self.client.get(reverse("inventory_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_add")).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_edit", args=[self.record.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_delete", args=[self.record.pk])).status_code, 200)

    def test_agent_can_add_and_edit_but_cannot_delete(self):
        self.client.login(username="agent_user", password="Test-pass-12345")
        self.assertEqual(self.client.get(reverse("inventory_add")).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_edit", args=[self.record.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_delete", args=[self.record.pk])).status_code, 403)

    def test_requester_is_read_only(self):
        self.client.login(username="requester_user", password="Test-pass-12345")
        self.assertEqual(self.client.get(reverse("inventory_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("inventory_add")).status_code, 403)
        self.assertEqual(self.client.get(reverse("inventory_edit", args=[self.record.pk])).status_code, 403)
        self.assertEqual(self.client.get(reverse("inventory_delete", args=[self.record.pk])).status_code, 403)
