
from django.shortcuts import render
from .models import LearningJourney, AboutMe

def home(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})

def about(request):
    infos = AboutMe.objects.all()
    return render(request, 'aboutMe.html', {'infos': infos})
