from django.db import models
from django.contrib.auth.models import User

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_sent = models.BooleanField(default=False)

    def __str__(self):
        return self.user.email