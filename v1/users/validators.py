import uuid

from django.contrib.auth import authenticate
from django.core.exceptions import BadRequest

from v1.users.db_actions.user import UserActions


class RequestValidators:
    @staticmethod
    def validate_login(data):
        """
        - filter data and then pass it to authenticate function
        - raise an error if credentials are wrong
        - return user object
        """
        username = data.get('email', '').strip()
        password = data.get('password', '').strip()
        user = authenticate(username=username, password=password)
        if user is None:
            raise BadRequest('Invalid username or password.')
        return user

    @staticmethod
    def validate_signup(data):
        """
        - filter data and then pass it to authenticate function
        - raise an error if credentials are wrong
        - return user object
        """
        email = data.get('email', '').strip()
        UserActions.check_user('email', email=email)
        data = {
            'email': email,
            'password': data.get('password', '').strip(),
            'first_name': data.get('first_name').strip(),
            'last_name': data.get('last_name').strip(),
            'is_active': False,
        }
        return UserActions.create_user(data)


class ValueValidator:
    @staticmethod
    def is_valid_uuid(_id):
        """
        Check if a value is a valid UUID
        """
        try:
            uuid.UUID(_id, version=4)
        except ValueError:
            raise BadRequest("Value is not a valid UUID")

    @staticmethod
    def is_valid_timestamp(timestamp):
        """
        Check if a value can be converted to a float
        """
        try:
            float(timestamp)
        except ValueError:
            raise BadRequest("This is not a valid timestamp")
