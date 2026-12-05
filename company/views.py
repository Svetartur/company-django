from django.shortcuts import render, redirect
from django.views import View
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import News, Service, Employee, Department, ContactMessage
from .users import register_user, check_user


def login_view(request):
    error = ""
    if request.method == "POST":
        login = request.POST.get("login", "").strip()
        password = request.POST.get("password", "")
        if check_user(login, password):
            request.session["user_login"] = login
            return redirect("home")
        error = "Неверный логин или пароль"
    return render(request, "login.html", {"error": error})


def register_view(request):
    error = ""
    if request.method == "POST":
        login = request.POST.get("login", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm", "")
        if not login or not email or not password:
            error = "Заполните все поля"
        elif password != confirm:
            error = "Пароли не совпадают"
        elif not register_user(login, email, password):
            error = "Такой логин уже занят"
        else:
            request.session["user_login"] = login
            return redirect("home")
    return render(request, "register.html", {"error": error})


def logout_view(request):
    request.session.pop("user_login", None)
    return redirect("login")


def home(request):
    if not request.session.get("user_login"):
        return redirect("login")
    paginator = Paginator(Service.objects.filter(is_available=True), 24)
    page = paginator.get_page(request.GET.get("page"))
    return render(request, "home.html", {"page": page})


class SectionView(View):
    sections = {
        "news": ("Новости", "Последние новости компании и важные события."),
        "management": ("Руководство", "Команда, которая координирует работу компании."),
        "about": ("О компании", "Мы предлагаем понятные и качественные услуги."),
        "contacts": ("Контакты", "Свяжитесь с нами удобным способом."),
        "contact": ("Контакты", "Свяжитесь с нами удобным способом."),
    }

    def get(self, request, name=""):
        title, description = self.sections.get(name, ("Раздел компании", "Информация этого раздела."))
        items = []
        if name == "news":
            items = News.objects.filter(is_published=True)
        elif name == "management":
            items = Employee.objects.all()
        elif name in ("contacts", "contact"):
            items = Department.objects.all()
        return render(request, "section.html", {"title": title, "description": description, "items": items, "section": name})


def contact_send(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name", ""),
            email=request.POST.get("email", ""),
            subject=request.POST.get("subject", ""),
            message=request.POST.get("message", "")
        )
    return redirect("contacts")


def api_services(request):
    data = list(Service.objects.filter(is_available=True).values("id", "name", "description", "price", "duration"))
    return JsonResponse({"services": data})
