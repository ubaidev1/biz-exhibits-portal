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
