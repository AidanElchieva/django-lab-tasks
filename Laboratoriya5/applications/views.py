from django.shortcuts import render, redirect
from .forms import RegistrationForm, ApplicationForm


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            return redirect("application")

    else:
        form = RegistrationForm()

    return render(request, "applications/register.html", {
        "form": form
    })


def application(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)

        if form.is_valid():
            form.save()
            return render(request, "applications/success.html")

    else:
        form = ApplicationForm()

    return render(request, "applications/application.html", {
        "form": form
    })