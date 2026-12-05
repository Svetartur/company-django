from django.urls import path, re_path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("", views.home, name="home"),
    path("news/", views.section, {"name": "news"}, name="news"),
    path("management/", views.section, {"name": "management"}, name="management"),
    path("about/", views.section, {"name": "about"}, name="about"),
    path("contacts/", views.section, {"name": "contacts"}, name="contacts"),
    path("contact/", views.section, {"name": "contact"}, name="contact"),
    path("contact/send/", views.contact_send, name="contact_send"),
    path("api/services/", views.api_services, name="api_services"),
    re_path(r"^(?P<name>.+)/$", views.section, name="section"),
]
