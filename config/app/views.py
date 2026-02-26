from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Car
from .forms import CategoryForm, CarForm


def index(request):
    categories = Category.objects.all()
    cars = Car.objects.all()
    context = {
        "categories": categories,
        "cars": cars,
    }
    return render(request, 'app/index.html', context)




def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()

    return render(request, 'app/category_form.html', {"form": form})


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        form = CategoryForm(data=request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'app/category_form.html', {"form": form})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
    return redirect('home')




def car_create(request):
    if request.method == "POST":
        form = CarForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CarForm()

    return render(request, 'app/car_form.html', {"form": form})


def car_update(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == "POST":
        form = CarForm(data=request.POST, files=request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CarForm(instance=car)

    return render(request, 'app/car_form.html', {"form": form})


def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        car.delete()
    return redirect('home')


def get_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'app/car_detail.html', {'car': car})