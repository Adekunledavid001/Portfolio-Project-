from django.shortcuts import render
from django.http import HttpResponse

# 1. import models
from .models import Hero
from .models import ContactMe

# Create your views here.

def home_page(request):
    # 2. ORM
    heros = Hero.objects.all()

    # 3. dict
    context = {
        "heros": heros,
    }

    return render(request,"home.html",context)

from .forms import ContactForm
from django.shortcuts import redirect
from django.contrib import messages

def contact_page(request):
    # forms
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save() #save
            messages.success(request,"Your message has been sent successfully!")
            form = ContactForm() #reset
            return redirect("contact")
    else:
        form = ContactForm() #Get 



    # ORM
    # contactme = ContactMe.objects.all()
    context = {
        # "contactme":contactme,
        "form": form,
        "head1": "Get In Touch",
        "head2": "Ready to collaborate on innovative projects in energy and data science",
        "other_info": {
            "rt":"Response Time",
            "rts": "I typically respond to emails within 24 hours during weekdays.",
            "co": "Collaboration",
            "cos": "Open to freelance projects, consulting, and full-time opportunities.",
            "rw": "Remote Work",
            "rws": "Experienced in remote collaboration with international teams."}
            }

            
    return render(request,"contact.html",context)