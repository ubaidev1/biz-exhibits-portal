from django.core.exceptions import BadRequest

from users.models import UsedToken


class TokenActions:
    @staticmethod
    def create_token(email, token):
        """
        Create Verification Token for a User
        """
        _token, created = UsedToken.objects.get_or_create(email=email)
        _token.token = token
        _token.save()

    @staticmethod
    def verify_token(token):
        """
        Verify Verification token for a user
        """
        if not UsedToken.objects.filter(token=token).exists():
            raise BadRequest("The Link has Expired!")
        return token

    @staticmethod
    def delete_token(token):
        """
        Set user token as empty string
        """
        UsedToken.objects.filter(token=token).update(token="")
