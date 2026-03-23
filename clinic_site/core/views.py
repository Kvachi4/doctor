from django.http import HttpResponse
from django.shortcuts import render
from .models import Service, Doctor, Advice

def home(request):
    #return HttpResponse("<h1>ტესტი: მთავარი გვერდი მუშაობს!</h1>")
    return render(request, 'index.html', {'title': 'მთავარი'})

def services(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'title': 'მომსახურებები', 'services': services})

def doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors.html', {'title': 'ექიმები', 'doctors': doctors})

def advices(request):
    advices = Advice.objects.all().order_by('-created_at')
    return render(request, 'advices.html', {'title': 'რჩევები', 'advices': advices})
