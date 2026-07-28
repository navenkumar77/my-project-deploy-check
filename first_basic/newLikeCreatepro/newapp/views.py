from django.shortcuts import render, redirect
from django.http import HttpResponse
from newapp.models import Tour
from newapp.form import ContactForm


def index(request):
    to1 = Tour.objects.all()
    return render(request, "index.html", {"to1": to1})


def Home(request):
    return render(request, "form_app/home.html")


def Contact(request):

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.send_email()
            return redirect("contact-success")
    #   else:
    #       return render(request, 'form_app/contact.html', {'form': form})
    else:
        form = ContactForm()
        return render(request, "form_app/contact.html", {"form": form})


def ContactSuccess(request):
    return render(request, "form_app/contact-success.html")


# Create your views here.
