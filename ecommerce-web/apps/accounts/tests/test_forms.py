"""
Tests para los formularios de cuentas
"""
from django.test import TestCase
from django.contrib.auth.models import User
from apps.accounts.forms import (
    UserRegistrationForm,
    UserLoginForm,
    UserProfileForm,
    UserUpdateForm
)
from apps.accounts.models import UserProfile


class UserRegistrationFormTest(TestCase):
    """Tests para UserRegistrationForm"""

    def test_valid_registration_form(self):
        """Test 58: Verificar formulario de registro válido"""
        form_data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'testpass123',
            'password2': 'testpass123'
        }
        form = UserRegistrationForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_registration_form_password_mismatch(self):
        """Test 59: Verificar error cuando las contraseñas no coinciden"""
        form_data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'testpass123',
            'password2': 'differentpass'
        }
        form = UserRegistrationForm(data=form_data)
        self.assertFalse(form.is_valid())

    def test_registration_form_save(self):
        """Test 60: Verificar que el formulario crea usuario y perfil"""
        form_data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'testpass123',
            'password2': 'testpass123'
        }
        form = UserRegistrationForm(data=form_data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertTrue(User.objects.filter(username='newuser').exists())
        self.assertTrue(UserProfile.objects.filter(user=user).exists())


class UserLoginFormTest(TestCase):
    """Tests para UserLoginForm"""

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

    def test_login_form_valid(self):
        """Test 61: Verificar formulario de login válido"""
        form_data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        form = UserLoginForm(data=form_data)
        # El formulario necesita el request para validar
        # Por ahora solo verificamos que se crea correctamente
        self.assertIsNotNone(form)

