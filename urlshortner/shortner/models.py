from django.db import models

# Create your models here.
class Url(models.Model):
    link = models.CharField(max_length=10000)
    uuid = models.CharField(max_length=10)
    password = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.uuid
    