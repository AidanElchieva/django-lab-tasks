import asyncio
import time

from django.http import HttpResponse
from .models import Student


def sync_view(request):
    start_time = time.perf_counter()

    time.sleep(1)
    time.sleep(1)
    time.sleep(1)

    student_count = Student.objects.count()

    try:
        student = Student.objects.get(id=1)
        student_name = student.name
    except Student.DoesNotExist:
        student_name = "Tələbə tapılmadı"

    names = list(
        Student.objects.filter(name__icontains="a")
        .values_list("name", flat=True)
    )

    elapsed_time = time.perf_counter() - start_time

    return HttpResponse(
        f"Sinxron sorğu<br>"
        f"Tələbələrin sayı: {student_count}<br>"
        f"İlk tələbə: {student_name}<br>"
        f"Axtarış nəticələri: {', '.join(names)}<br>"
        f"İcra müddəti: {elapsed_time:.2f} saniyə"
    )


async def async_view(request):
    start_time = time.perf_counter()

    async def get_count():
        return await Student.objects.acount()

    async def get_student():
        try:
            return await Student.objects.aget(id=1)
        except Student.DoesNotExist:
            return None

    async def get_students():
        names = []
        async for student in Student.objects.filter(name__icontains="a"):
            names.append(student.name)
        return names

    await asyncio.gather(
        asyncio.sleep(1),
        asyncio.sleep(1),
        asyncio.sleep(1)
    )

    count, student, names = await asyncio.gather(
        get_count(),
        get_student(),
        get_students()
    )

    elapsed_time = time.perf_counter() - start_time

    student_name = student.name if student else "Tələbə tapılmadı"

    return HttpResponse(
        f"Asinxron sorğu<br>"
        f"Tələbələrin sayı: {count}<br>"
        f"İlk tələbə: {student_name}<br>"
        f"Axtarış nəticələri: {', '.join(names)}<br>"
        f"İcra müddəti: {elapsed_time:.2f} saniyə"
    )