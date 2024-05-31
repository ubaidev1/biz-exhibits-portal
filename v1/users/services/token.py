import datetime

from django.utils.http import urlsafe_base64_encode

from v1.users.db_actions.token import TokenActions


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
