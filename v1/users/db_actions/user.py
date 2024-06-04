from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ObjectDoesNotExist, BadRequest
from django.http import Http404
from django.shortcuts import get_object_or_404

from users.models import User


class UserActions:

    @staticmethod
    def get_user(**kwargs):
        """
        return user based on the given keyword arguments
        """
        try:
            return get_object_or_404(User, **kwargs)
        except Http404:
            raise ObjectDoesNotExist('User Does not Exists!')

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

    @staticmethod
    def activate_user(user):
        """
        Update the user's 'is_active' status to True.
        """
        user.is_active = True
        user.save()

    @staticmethod
    def verified_user(user):
        """
        Update the user's 'is_verified' status to True.
        """
        user.is_verified = True
        user.save()

    @staticmethod
    def set_user_password(user, password):
        """
        validate and set user password
        """
        validate_password(password)
        user.set_password(password)
        user.save()
