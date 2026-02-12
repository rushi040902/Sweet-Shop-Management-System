from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Sweet


class SweetAPITestCase(TestCase):
    """Test cases for Sweet API endpoints"""

    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.admin = User.objects.create_user(
            username='admin',
            password='adminpass123',
            is_staff=True
        )
        self.sweet = Sweet.objects.create(
            name='Gulab Jamun',
            category='Fried/Syrup',
            price=15.00,
            quantity=100
        )

    def test_list_sweets_requires_auth(self):
        """Test that listing sweets requires authentication"""
        response = self.client.get('/api/sweets/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_sweets_authenticated(self):
        """Test listing sweets when authenticated"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/sweets/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_search_sweets_by_name(self):
        """Test searching sweets by name"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/sweets/search/?q=Gulab')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Gulab Jamun')

    def test_purchase_sweet(self):
        """Test purchasing a sweet decreases quantity"""
        self.client.force_authenticate(user=self.user)
        initial_quantity = self.sweet.quantity
        
        response = self.client.post(
            f'/api/sweets/{self.sweet.id}/purchase/',
            {'quantity': 5}
        )
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.sweet.refresh_from_db()
        self.assertEqual(self.sweet.quantity, initial_quantity - 5)

    def test_purchase_insufficient_stock(self):
        """Test purchasing more than available stock"""
        self.client.force_authenticate(user=self.user)
        response = self.client.post(
            f'/api/sweets/{self.sweet.id}/purchase/',
            {'quantity': 200}  # More than available
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_sweet_admin_only(self):
        """Test that only admins can create sweets"""
        # Regular user
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/sweets/', {
            'name': 'New Sweet',
            'category': 'Test',
            'price': 10.00,
            'quantity': 50
        })
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        # Admin user
        self.client.force_authenticate(user=self.admin)
        response = self.client.post('/api/sweets/', {
            'name': 'New Sweet',
            'category': 'Test',
            'price': 10.00,
            'quantity': 50
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_restock_admin_only(self):
        """Test that only admins can restock"""
        self.client.force_authenticate(user=self.user)
        response = self.client.post(
            f'/api/sweets/{self.sweet.id}/restock/',
            {'quantity': 50}
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.admin)
        initial_quantity = self.sweet.quantity
        response = self.client.post(
            f'/api/sweets/{self.sweet.id}/restock/',
            {'quantity': 50}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.sweet.refresh_from_db()
        self.assertEqual(self.sweet.quantity, initial_quantity + 50)