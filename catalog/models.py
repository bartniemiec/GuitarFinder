from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Guitar(models.Model):
  name = models.CharField(max_length=255, default="DefaultName")
  type = models.CharField(max_length=255)
  shape = models.CharField(max_length=255, null=True, blank=True)
  genre = models.CharField(max_length=255)
  sound = models.CharField(max_length=255)
  url = models.URLField(blank=True, null=True)
  price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
  image = models.ImageField(upload_to='guitars/', null=True, blank=True)


  def __str__(self):
    return f"{self.name}"
  

class Comment(models.Model):
    guitar = models.ForeignKey(Guitar, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.text[:20]}"