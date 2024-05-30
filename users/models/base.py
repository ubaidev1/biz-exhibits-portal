import uuid

from django.db import models


class BaseModel(models.Model):
    """
    An abstract class which overrides the default id of django model and
    stores the common fields such as created_at and updated_at.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
