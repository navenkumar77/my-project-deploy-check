from django.http import HttpResponse
from django.template import loader
from .models import Members


def members(request):
    member = Members.objects.all()
    template = loader.get_template("myfirst.html")
    context = {
        "members": member,
    }
    return HttpResponse(template.render(context, request))


def details(request, id):
    detailsmem = Members.objects.get(id=id)
    template = loader.get_template("details.html")
    context = {
        "member": detailsmem,
    }
    return HttpResponse(template.render(context, request))
