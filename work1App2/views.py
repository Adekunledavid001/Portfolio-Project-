from django.shortcuts import render
from django.http import HttpResponse

# 1. import models
from .models import AboutMe
from .models import TechnicalExpertise

# Create your views here.

def about_page(requests):
    # 2. ORM
    aboutme = AboutMe.objects.all()
    techexps = TechnicalExpertise.objects.all()

    # 3. dict
    context = {
        "aboutme": aboutme,
        "techexps": techexps,
    }

    return render(requests,"about.html",context)