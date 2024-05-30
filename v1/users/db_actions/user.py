from django.core.exceptions import BadRequest

from users.models import User


class UserActions:
    @staticmethod
    def check_user(field, **kwargs):
        """
        check if the user already exists with given kwargs
        """
        user = User.objects.filter(**kwargs).exists()
        if user:
            raise BadRequest(f'User with this {field} "{kwargs.get(field)}" already exists!')

    @staticmethod
    def create_user(data):
        """
        create user
        """
        return User.objects.create_user(**data)
