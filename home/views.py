from django.http import HttpResponse
from django.shortcuts import render
from home.models import Contact
from datetime import datetime
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request, 'index.html')

    

def about(request):
    return render(request, 'about.html')
    
def service(request):
    return render(request, 'services.html')
    


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        desc = request.POST.get("desc")
        contact = Contact(name=name, phone=phone, email=email, desc=desc, date=datetime.today())
        contact.save()
        messages.success(request, "Message has been sent successfully!")



    return render(request, 'contact.html')
    


