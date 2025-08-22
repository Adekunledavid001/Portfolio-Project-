from django.db import models

# Create your models here.


# home page
class Hero(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title


class ContactMe(models.Model):
    Full_Name = models.CharField(max_length=200)
    Email_Address = models.CharField(max_length=200)
    Phone_Number = models.CharField(max_length=20)
    Subject = models.CharField(max_length=200)
    Message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message by {self.Full_Name}.Subject on {self.Subject}"