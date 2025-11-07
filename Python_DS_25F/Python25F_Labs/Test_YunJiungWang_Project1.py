import unittest
from unittest.mock import patch
import YunJiungWang_Project1 as app

class TestContactManager(unittest.TestCase):

    def setUp(self):
        # reset contact list before each test
        app.contact_info_dic = {"contacts": []}

    # -------------------------------
    # Test: Create Contact
    # -------------------------------
    @patch("builtins.input", side_effect=["Alice", "alice@example.com", "416-555-1234"])
    def test_create_contact_success(self, mock_input):
        result = app.create_contact()
        self.assertTrue(result)
        self.assertEqual(len(app.contact_info_dic["contacts"]), 1)
        self.assertEqual(app.contact_info_dic["contacts"][0]["name"], "Alice")

    @patch("builtins.input", side_effect=["", "bademail", "123"])
    def test_create_contact_invalid(self, mock_input):
        result = app.create_contact()
        self.assertFalse(result)
        self.assertEqual(len(app.contact_info_dic["contacts"]), 0)

    # -------------------------------
    # Test: Read Contact
    # -------------------------------
    @patch("builtins.input", side_effect=["Alice"])
    def test_read_contact_found(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "Alice", "email": "alice@example.com", "phone": "416-555-1234"
        })
        c = app.read_contact()
        self.assertIsNotNone(c)
        self.assertEqual(c["name"], "Alice")

    @patch("builtins.input", side_effect=["Bob"])
    def test_read_contact_not_found(self, mock_input):
        c = app.read_contact()
        self.assertIsNone(c)

    # -------------------------------
    # Test: Update Contact
    # -------------------------------
    @patch("builtins.input", side_effect=["Alice", "647-222-3333"])
    def test_update_phone_success(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "Alice", "email": "alice@example.com", "phone": "416-555-1234"
        })
        result = app.update_contact("phone")
        self.assertTrue(result)
        self.assertEqual(app.contact_info_dic["contacts"][0]["phone"], "647-222-3333")

    @patch("builtins.input", side_effect=["Alice", "badphone"])
    def test_update_phone_invalid(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "Alice", "email": "alice@example.com", "phone": "416-555-1234"
        })
        result = app.update_contact("phone")
        self.assertFalse(result)
        self.assertEqual(app.contact_info_dic["contacts"][0]["phone"], "416-555-1234")

    # -------------------------------
    # Test: Delete Contact
    # -------------------------------
    @patch("builtins.input", side_effect=["Alice"])
    def test_delete_contact_success(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "Alice", "email": "alice@example.com", "phone": "416-555-1234"
        })
        result = app.delete_contact()
        self.assertTrue(result)
        self.assertEqual(len(app.contact_info_dic["contacts"]), 0)

    @patch("builtins.input", side_effect=["Bob"])
    def test_delete_contact_not_found(self, mock_input):
        result = app.delete_contact()
        self.assertFalse(result)

    # -------------------------------
    # Test: List All Contacts
    # -------------------------------
    def test_list_all_contacts_sorted(self):
        app.contact_info_dic["contacts"] = [
            {"name": "Charlie", "email": "c@x.com", "phone": "647-123-0000"},
            {"name": "Alice", "email": "a@x.com", "phone": "416-111-2222"},
        ]
        result = app.list_all_contacts()
        self.assertTrue(result)
        names = [c["name"] for c in sorted(app.contact_info_dic["contacts"], key=lambda x: x["name"].lower())]
        self.assertEqual(names, ["Alice", "Charlie"])

    def test_list_all_contacts_empty(self):
        app.contact_info_dic["contacts"] = []
        result = app.list_all_contacts()
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
