from unittest.mock import MagicMock, patch
from django.test import TransactionTestCase
from django.test.client import Client
from django.contrib.auth.models import User


class TestAPI(TransactionTestCase):
    def setUp(self):
        self.client = Client()

    def authenticate(self, username: str = 'test', password: str = 'test') -> None:
        self.client.force_login(
            User.objects.create_user(username=username, password=password)
        )

    def test_get_payouts(self):
        self.authenticate()
        response = self.client.get('/api/payouts/')
        self.assertEqual(response.status_code, 200)

    def test_create_payouts(self):
        self.authenticate()
        data = {
            "amount": 100,
            "currency": "USD",
            "status": "pending",
        }
        with patch('payouts.core.payout.celery.CeleryPayoutManager.process_payout', MagicMock()) as mock:
            response = self.client.post('/api/payouts/', data)
            self.assertEqual(response.status_code, 201)
            mock.assert_called_once()

    def test_get_payouts_by_id(self):
        self.authenticate()
        data = {
            "amount": 100,
            "currency": "USD",
            "status": "pending",
        }
        with patch('payouts.core.payout.celery.CeleryPayoutManager.process_payout', MagicMock()):
            response = self.client.post('/api/payouts/', data)
            payout_id = response.json()['id']
            self.assertEqual(response.status_code, 201)
            response = self.client.get(f'/api/payouts/{payout_id}/')
            self.assertEqual(response.status_code, 200)
            resp_json = response.json()
            self.assertEqual(resp_json["amount"], data["amount"])

    def test_update_payouts_by_id(self):
        self.authenticate()
        data = {
            "amount": 100,
            "currency": "USD",
            "status": "pending",
        }
        with patch('payouts.core.payout.celery.CeleryPayoutManager.process_payout', MagicMock()):
            response = self.client.post('/api/payouts/', data)
            self.assertEqual(response.status_code, 201)
            payout_id = response.json()['id']
            created_at = response.json()['created_at']
            patch_data = {
                "status": "done",
                "description": "test"
            }
            response = self.client.patch(
                f'/api/payouts/{payout_id}/', patch_data, content_type='application/json'
            )
            self.assertEqual(response.status_code, 200)
            resp_json = response.json()
            self.assertNotEqual(resp_json["status"], patch_data["status"])
            self.assertEqual(resp_json["amount"], data["amount"])
            self.assertNotEqual(resp_json["updated_at"], created_at)

    def test_delete_payouts_by_id(self):
        self.authenticate()
        data = {
            "amount": 100,
            "currency": "USD",
            "status": "pending",
        }
        with patch('payouts.core.payout.celery.CeleryPayoutManager.process_payout', MagicMock()):
            response = self.client.post('/api/payouts/', data)
            self.assertEqual(response.status_code, 201)
            payout_id = response.json()['id']
            response = self.client.delete(f'/api/payouts/{payout_id}/')
            self.assertEqual(response.status_code, 204)
