from datetime import timedelta
from unittest import mock

from django.test import SimpleTestCase, override_settings
from django.utils import timezone

from simple_login.utils.authentication import TokenAuthentication


class TokenAuthenticationTests(SimpleTestCase):
    @override_settings(SIMPLE_LOGIN_TOKEN_EXPIRY=60)
    def test_integer_token_expiry_is_treated_as_seconds(self):
        self.assertEqual(TokenAuthentication.get_token_expiry(), timedelta(seconds=60))

    @override_settings(SIMPLE_LOGIN_TOKEN_EXPIRY=None)
    def test_none_disables_token_expiry(self):
        token = mock.Mock(created=timezone.now() - timedelta(days=365))

        self.assertFalse(TokenAuthentication.has_token_expired(token))

    @override_settings(SIMPLE_LOGIN_TOKEN_EXPIRY=timedelta(days=30))
    def test_old_token_is_expired(self):
        token = mock.Mock(created=timezone.now() - timedelta(days=31))

        self.assertTrue(TokenAuthentication.has_token_expired(token))

    @override_settings(SIMPLE_LOGIN_TOKEN_EXPIRY=timedelta(days=30))
    def test_recent_token_is_valid(self):
        token = mock.Mock(created=timezone.now() - timedelta(days=1))

        self.assertFalse(TokenAuthentication.has_token_expired(token))
