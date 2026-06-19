from django.shortcuts import render, redirect
from main.models import User

def index_view(request):

    users = User.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email", None)
        user = User.objects.create(
            name=name,
            age=age,
            email=email
        )
        return redirect("asosiy")

    context = {
        "users": users
    }

    return render(request, "index.html", context)