from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notes")
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateField(auto_now_add=True)


    def __str__(self):
        return f"{self.title} | {self.content}"
    

class ValidTokens(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tokens")
    jti = models.CharField(max_length=350, unique=True, null=True)
    refresh_token = models.CharField(max_length=500, null=True, unique=True)
    created_at = models.DateField(auto_now_add=True)

