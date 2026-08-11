
from django.shortcuts import render
from .models import UserAccount


def register(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        UserAccount.objects.create(
            name=name,
            email=email,
            phone=phone,
            role="user"
        )

    return render(request, "account/register.html")

def login(request):

    if request.method == "POST":
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        user = UserAccount.objects.filter(
            email=email,
            phone=phone
        ).first()

        if user:
            return render(request, "account/login.html", {
                "message": "تم تسجيل الدخول بنجاح"
            })

        else:
            return render(request, "account/login.html", {
                "message": "الإيميل أو رقم الهاتف غير صحيح"
            })

    return render(request, "account/login.html")
