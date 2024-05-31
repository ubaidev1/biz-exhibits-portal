import datetime

from django.core.exceptions import BadRequest
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode

from v1.users.db_actions.token import TokenActions
from v1.users.validators import ValueValidator


class TokenService:
    """
    Token service responsible for generating token.
    """

    @staticmethod
    def generate_token(base_url, entity, email, path_name):
        """
        generate verification link with unique token
        """
        timestamp = datetime.datetime.now().timestamp()
        token = f"{entity}:{timestamp}"

        # Encode the token as base64
        encoded_token = urlsafe_base64_encode(token.encode('utf-8'))

        # Save the token
        TokenActions.create_token(email=email, token=encoded_token)

        # Construct the verification link
        return f"{base_url}/{path_name}/{encoded_token}/"

    @staticmethod
    def verify_token(token, time, length=2):
        token = TokenActions.verify_token(token)  # Verify token
        decoded_token = urlsafe_base64_decode(token).decode('utf-8')  # Decode the token from base64
        token_parts = decoded_token.split(':')

        if len(token_parts) != length:  # Check length
            raise BadRequest("Invalid Verification Link!")

        _id, timestamp = token_parts  # Split the decoded token into user_id and *extra_parts

        # Common validation for user_id and timestamp
        ValueValidator.is_valid_uuid(_id)
        ValueValidator.is_valid_timestamp(timestamp)

        # Convert timestamp back to a datetime object for comparison
        timestamp = datetime.datetime.fromtimestamp(float(timestamp))
        # Check if the link is expired or not (within 5 minutes)
        time_difference = datetime.datetime.now() - timestamp
        if time_difference.total_seconds() > time:  # time * 60 seconds
            raise BadRequest("The Link has Expired!")

        return _id
