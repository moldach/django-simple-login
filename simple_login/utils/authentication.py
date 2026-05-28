#
# Copyright (C) CODEBASE
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
#

from datetime import timedelta

from django.conf import settings
from django.utils import timezone
from rest_framework import exceptions
from rest_framework.authentication import TokenAuthentication as TokenAuth

from simple_login.models.api import Tokens


class TokenAuthentication(TokenAuth):
    model = Tokens

    def authenticate_credentials(self, key):
        user, token = super().authenticate_credentials(key)
        if self.has_token_expired(token):
            token.delete()
            raise exceptions.AuthenticationFailed('Token has expired.')
        return user, token

    @staticmethod
    def get_token_expiry():
        expiry = getattr(settings, 'SIMPLE_LOGIN_TOKEN_EXPIRY', timedelta(days=30))
        if isinstance(expiry, int):
            return timedelta(seconds=expiry)
        return expiry

    @classmethod
    def has_token_expired(cls, token):
        expiry = cls.get_token_expiry()
        if expiry is None:
            return False
        return token.created + expiry < timezone.now()
