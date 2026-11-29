from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, permission_required
from .models import StudentRecord
from .forms import StudentRecordForm


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "accounts/register.html", {
        "form": form
    })


@login_required(login_url="login")
def home(request):
    records = StudentRecord.objects.all()

    return render(request, "accounts/home.html", {
        "records": records
    })


@login_required(login_url="login")
@permission_required("accounts.change_studentrecord", raise_exception=True)
def edit_record(request, pk):
    record = get_object_or_404(StudentRecord, pk=pk)

    if request.method == "POST":
        form = StudentRecordForm(request.POST, instance=record)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = StudentRecordForm(instance=record)

    return render(request, "accounts/edit.html", {
        "form": form
    })


@login_required(login_url="login")
@permission_required("accounts.delete_studentrecord", raise_exception=True)
def delete_record(request, pk):
    record = get_object_or_404(StudentRecord, pk=pk)

    if request.method == "POST":
        record.delete()
        return redirect("home")

    return render(request, "accounts/delete.html", {
        "record": record
    })


def forbidden(request, exception=None):
    return render(
        request,
        "accounts/forbidden.html",
        status=403
    )