from django.shortcuts import render
from .models import Destination

# Create your views here.
def index(request):
     dest = Destination.objects.all()
     preview = Destination.objects.all()[:30]

     # dests = [des1,des2,des3]
     return render(request, 'index.html', {'dests': dest})


def contact(request):
    return render(request, 'contact.html')
