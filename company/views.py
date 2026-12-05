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
            error = "Такой логин или email уже используются"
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
    subsections = {
        "news": ["События", "Объявления", "Пресс-релизы"],
        "management": ["Директор", "Отделы", "Сотрудники"],
        "about": ["История компании", "Наша миссия", "Преимущества"],
        "contacts": ["Адрес", "Телефоны", "Обратная связь"],
        "contact": ["Адрес", "Телефоны", "Обратная связь"],
    }

    def get(self, request, name=""):
        name = name or getattr(self, "name", "")
        main_name = name.split("/")[0]
        title, description = self.sections.get(main_name, ("Раздел компании", "Информация этого раздела."))
        if "/" in name:
            subsection = name.split("/", 1)[1].replace("-", " ").replace("/", " / ")
            title = subsection.capitalize()
            description = "Подробная информация раздела " + subsection + "."
        items = []
        if main_name == "news":
            items = News.objects.filter(is_published=True)
        elif main_name == "management":
            items = Employee.objects.all()
        elif main_name in ("contacts", "contact"):
            items = Department.objects.all()
        return render(request, "section.html", {
            "title": title,
            "description": description,
            "items": items,
            "section": main_name,
            "subsections": self.subsections.get(main_name, [])
        })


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
