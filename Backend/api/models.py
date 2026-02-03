from django.db import models
from django.core.exceptions import ValidationError

class First(models.Model):
    # Identity
    full_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150)

    def __str__(self):
        return self.full_name
