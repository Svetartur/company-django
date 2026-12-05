from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from .models import Department, Employee, News, Service
from .serializers import DepartmentSerializer, EmployeeSerializer, NewsSerializer, ServiceSerializer


class CompanyPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 25


class ServiceListAPIView(generics.ListAPIView):
    serializer_class = ServiceSerializer
    pagination_class = CompanyPagination

    def get_queryset(self):
        return Service.objects.filter(is_available=True).order_by("id")


class NewsListAPIView(generics.ListAPIView):
    serializer_class = NewsSerializer
    pagination_class = CompanyPagination

    def get_queryset(self):
        return News.objects.filter(is_published=True).order_by("-published_at")


class EmployeeListAPIView(generics.ListAPIView):
    queryset = Employee.objects.select_related("department").all().order_by("id")
    serializer_class = EmployeeSerializer
    pagination_class = CompanyPagination


class DepartmentListAPIView(generics.ListAPIView):
    queryset = Department.objects.all().order_by("id")
    serializer_class = DepartmentSerializer
    pagination_class = CompanyPagination
