from datetime import date
from django.db import migrations


def add_sample_data(apps, schema_editor):
    Department = apps.get_model("company", "Department")
    Employee = apps.get_model("company", "Employee")
    News = apps.get_model("company", "News")
    Service = apps.get_model("company", "Service")
    ContactMessage = apps.get_model("company", "ContactMessage")

    office = Department.objects.create(
        name="Общий отдел",
        description="Организация повседневной работы компании.",
        manager="Ирина Коваленко",
        phone="+380 48 700 10 10",
        created_at=date(2026, 1, 15),
    )
    support = Department.objects.create(
        name="Отдел поддержки",
        description="Помощь клиентам и ответы на вопросы.",
        manager="Андрей Мельник",
        phone="+380 48 700 10 20",
        created_at=date(2026, 2, 1),
    )

    Employee.objects.create(
        full_name="Ирина Коваленко",
        position="Директор",
        email="irina@example.com",
        phone="+380 48 700 10 11",
        department=office,
    )
    Employee.objects.create(
        full_name="Андрей Мельник",
        position="Руководитель поддержки",
        email="andrey@example.com",
        phone="+380 48 700 10 21",
        department=support,
    )
    Employee.objects.create(
        full_name="Мария Бондарь",
        position="Специалист",
        email="maria@example.com",
        phone="+380 48 700 10 22",
        department=support,
    )

    News.objects.create(
        title="Компания открыла новый сайт",
        text="На сайте теперь можно узнать об услугах и связаться с нашей командой.",
        author="Пресс-служба",
        published_at=date(2026, 3, 10),
    )
    News.objects.create(
        title="Расширение команды",
        text="К нашей команде присоединились новые специалисты.",
        author="Пресс-служба",
        published_at=date(2026, 4, 5),
    )

    Service.objects.create(
        name="Консультация",
        description="Первичная консультация по вопросам клиентов.",
        price=500,
        duration="30 минут",
    )
    Service.objects.create(
        name="Подготовка документов",
        description="Помощь с подготовкой и проверкой документов.",
        price=1200,
        duration="1-2 дня",
    )
    Service.objects.create(
        name="Комплексное сопровождение",
        description="Сопровождение клиента на всех этапах работы.",
        price=3500,
        duration="По договорённости",
    )

    ContactMessage.objects.create(
        name="Алексей",
        email="alex@example.com",
        subject="Вопрос об услугах",
        message="Здравствуйте! Хотел бы узнать подробнее о ваших услугах.",
    )


def remove_sample_data(apps, schema_editor):
    for model_name in ("ContactMessage", "Service", "News", "Employee", "Department"):
        apps.get_model("company", model_name).objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("company", "0001_initial")]

    operations = [
        migrations.RunPython(add_sample_data, remove_sample_data),
    ]
