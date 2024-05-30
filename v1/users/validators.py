from django.contrib.auth import authenticate
from django.core.exceptions import BadRequest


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
        if user.is_active is False:
            raise BadRequest('Please Verify your Email First!')
        return user
