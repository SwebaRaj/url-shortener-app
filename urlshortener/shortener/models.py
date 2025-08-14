from django.db import models

from django.db import models
import random, string

class ShortURL(models.Model):
    original = models.URLField()
    code = models.CharField(max_length=6, unique=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        super().save(*args, **kwargs)

