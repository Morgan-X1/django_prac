from django.shortcuts import render, redirect, get_object_or_404
from .models import Course,Trainer

# Create your views here.
def courses(request):
    courses = Course.objects.all()
    return render(request, 'courses.html', {'courses': courses})

# This function handles the trainers page request
def trainers(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers.html', {'trainers': trainers})
    # Render and return the trainers.html template
    return render(request, 'trainers.html')

def announcements(request):
    return render(request, 'announcements.html')
def add_course(request):
    if request.method == 'POST':
        title=request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration')

        # from .models import Course
        Course.objects.create(title=title, description=description, duration=duration)
        return redirect('courses')
    return render(request, 'add_course.html')


def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('courses')


def add_trainer(request):
    if request.method=='POST':
        name=request.POST.get('name')
        experience=request.POST.get('experience')
        biography=request.POST.get('biography')

        Trainer.objects.create(name=name,experience=experience,biography=biography)
        return redirect('trainers')
    return render(request,'add_trainer.html')

def delete_trainer(request,id):
    trainer = get_object_or_404(Trainer, id=id)
    trainer.delete()
    return redirect('trainers')