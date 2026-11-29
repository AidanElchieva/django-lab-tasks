from django.db import models


class Application(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.PositiveIntegerField()
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name