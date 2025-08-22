from django.db import models

# Create your models here.
# about page
class AboutMe(models.Model):
    professional_background = models.TextField()
    vision_goals = models.TextField()


class TechnicalExpertise(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tool1 = models.CharField(max_length=200)
    tool2 = models.CharField(max_length=200)
    tool3 = models.CharField(max_length=200)
    tool4 = models.CharField(max_length=200)
    tool5 = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)