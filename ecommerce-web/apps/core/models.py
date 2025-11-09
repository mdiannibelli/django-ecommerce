from django.db import models


class TimeStampedModel(models.Model):
    """
    Abstract model that adds creation and update date fields
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Creation date')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Update date')

    class Meta:
        abstract = True
        ordering = ['-created_at']
