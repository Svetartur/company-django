from django.urls import path, re_path
from . import views
from .api_views import (
    ServiceListAPIView,
    NewsListAPIView,
    EmployeeListAPIView,
    DepartmentListAPIView,
)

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
    path("api/v1/services/", ServiceListAPIView.as_view(), name="api_services"),
    path("api/v1/news/", NewsListAPIView.as_view(), name="api_news"),
    path("api/v1/employees/", EmployeeListAPIView.as_view(), name="api_employees"),
    path("api/v1/departments/", DepartmentListAPIView.as_view(), name="api_departments"),
    re_path(r"^(?P<name>.+)/$", views.SectionView.as_view(), name="section"),
]
