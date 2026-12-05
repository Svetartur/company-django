from django.urls import path, re_path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("", views.home, name="home"),
    path("news/", views.SectionView.as_view(), {"name": "news"}, name="news"),
    path("management/", views.SectionView.as_view(), {"name": "management"}, name="management"),
    path("about/", views.SectionView.as_view(), {"name": "about"}, name="about"),
    path("contacts/", views.SectionView.as_view(), {"name": "contacts"}, name="contacts"),
    path("contact/", views.SectionView.as_view(), {"name": "contact"}, name="contact"),
    path("contact/send/", views.contact_send, name="contact_send"),
    path("api/services/", views.api_services, name="api_services"),
    re_path(r"^(?P<name>.+)/$", views.SectionView.as_view(), name="section"),
]
