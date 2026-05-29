from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RobotForm
from .models import Category, Manufacturer, Robot


def home(request):
    context = {
        "robot_count": Robot.objects.count(),
        "manufacturer_count": Manufacturer.objects.count(),
        "category_count": Category.objects.count(),
    }
    return render(request, "catalog/home.html", context)


def robot_list(request):
    robots = (
        Robot.objects.select_related("manufacturer")
        .prefetch_related("categories")
        .order_by("name")
    )
    return render(request, "catalog/robot_list.html", {"robots": robots})


def robot_create(request):
    if request.method == "POST":
        form = RobotForm(request.POST)
        if form.is_valid():
            robot = form.save()
            messages.success(request, "Robot added successfully.")
            return redirect("catalog:robot_detail", slug=robot.slug)
        messages.error(request, "Please correct the errors below.")
    else:
        form = RobotForm()

    return render(request, "catalog/robot_form.html", {"form": form})


def robot_detail(request, slug):
    robot = get_object_or_404(
        Robot.objects.select_related("manufacturer").prefetch_related("categories"),
        slug=slug,
    )
    profile = getattr(robot, "profile", None)
    return render(
        request,
        "catalog/robot_detail.html",
        {
            "robot": robot,
            "profile": profile,
        },
    )
