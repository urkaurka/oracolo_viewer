from django.db import models


class Post(models.Model):
    external_id = models.IntegerField(null=True, blank=True)
    title = models.TextField()
    text = models.TextField()

    def __str__(self):
        return self.title
