from django.shortcuts import render
from .models import Project

def home(request):
    projects = Project.objects.all()
    # যেহেতু index.html ফাইলটি templates/portfolio ফোল্ডারের ভেতরে আছে
    return render(request, 'portfolio/index.html', {'projects': projects})

def about(request):
    return render(request, 'portfolio/about.html')
def skill(request):
    return render(request, 'portfolio/skills.html')
def my_work(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/my_work.html', {'projects': projects})
def contact(request):
    return render(request, 'portfolio/contact.html')