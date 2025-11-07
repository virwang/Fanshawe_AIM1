import unittest
import YunJiungWang_Project1 as app
from unittest.mock import patch

class TestContactApp(unittest.TestCase):

    def setUp(self):
        # 每次測試前重置 contact_info_dic
        app.contact_info_dic["contacts"].clear()

    @patch("builtins.input", side_effect=["John", "john@email.com", "416-555-1234"])
    def test_create_contact_valid(self, mock_input):
        app.create_contact()
        self.assertEqual(len(app.contact_info_dic["contacts"]), 1)
        self.assertEqual(app.contact_info_dic["contacts"][0]["name"], "John")

    @patch("builtins.input", side_effect=["", "john@email.com", "416-555-1234"])
    def test_create_contact_invalid_name(self, mock_input):
        app.create_contact()
        # 不應新增任何資料
        self.assertEqual(len(app.contact_info_dic["contacts"]), 0)

    @patch("builtins.input", side_effect=["John"])
    def test_read_contact_found(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "John", "email": "john@email.com", "phone": "416-555-1234"
        })
        with patch("builtins.print") as mock_print:
            app.read_contact()
            mock_print.assert_any_call("Name: John, Email: john@email.com, Phone: 416-555-1234")

    @patch("builtins.input", side_effect=["John", "new@email.com", "416-000-1111"])
    def test_update_contact(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "John", "email": "old@email.com", "phone": "416-555-1234"
        })
        app.update_contact()
        self.assertEqual(app.contact_info_dic["contacts"][0]["email"], "new@email.com")
        self.assertEqual(app.contact_info_dic["contacts"][0]["phone"], "416-000-1111")

    @patch("builtins.input", side_effect=["John"])
    def test_delete_contact(self, mock_input):
        app.contact_info_dic["contacts"].append({
            "name": "John", "email": "john@email.com", "phone": "416-555-1234"
        })
        app.delete_contact()
        self.assertEqual(len(app.contact_info_dic["contacts"]), 0)


if __name__ == "__main__":
    unittest.main()
