from django.db.models import Count
from .models import Faculty, Student, Subject


def run_orm_queries():
    print("1. FILTER:")
    print(Student.objects.filter(name__icontains="A"))

    print("2. EXCLUDE:")
    print(Student.objects.exclude(name__icontains="A"))

    print("3. ORDER_BY:")
    print(Student.objects.order_by("name"))

    print("4. ANNOTATE:")
    print(
        Faculty.objects.annotate(
            student_count=Count("students")
        ).values("name", "student_count")
    )

    print("5. SELECT_RELATED:")
    print(
        Student.objects.select_related("faculty").values(
            "name", "faculty__name"
        )
    )