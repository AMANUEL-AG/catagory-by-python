from django.db import models

# Create your models here.
class articlss(models.Model):
    title = models.CharField(max_length=500)
    descriptiom = models.TextField()
    date = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title