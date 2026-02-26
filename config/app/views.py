from django.shortcuts import render, redirect
from .models import Category, Car
from .forms import CategoryForm, CarForm

# Create your views here.

def index(request):
    categories = Category.objects.all()
    cars = Car.objects.all()
    context = {
        "categories": categories,
        "cars": cars,
    }
    return render(request, 'app/index.html', context)


def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'app/category_form.html', {"form": form})


def category_update(request, pk):
    category = Category.objects.get(pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'app/category_form.html', {"form": form})


def category_delete(request, pk):
    Category.objects.get(pk=pk).delete()
    return redirect('home')

def car_create(request):
    form = CarForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'app/car_form.html', {"form": form})


def car_update(request, pk):
    car = Car.objects.get(pk=pk)
    form = CarForm(request.POST or None, request.FILES or None, instance=car)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'app/car_form.html', {"form": form})


def car_delete(request, pk):
    Car.objects.get(pk=pk).delete()
    return redirect('home')



def get_car(request, pk):
    car = Car.objects.get(pk=pk)
    return render(request, 'app/car_detail.html', {'car': car})