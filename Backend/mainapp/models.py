from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    temperature = models.FloatField()
    vibration = models.FloatField()
    pressure = models.FloatField()
    result = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.result} - {self.timestamp}"
