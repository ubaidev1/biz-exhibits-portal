from django.db import models

from users.models.base import BaseModel


class Tag(BaseModel):
    name = models.CharField(unique=True, max_length=255)

    def __str__(self):
        return self.name
