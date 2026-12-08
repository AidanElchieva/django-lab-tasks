# Laboratoriya 9 – Statik və Dinamik Məzmun

## Məqsəd
Bu laboratoriyanın məqsədi Django vasitəsilə SQL verilənlər bazasından dinamik məlumatların və JSON sənəd anbarından statik məlumatların birlikdə istifadəsini öyrənməkdir.

## İstifadə olunan texnologiyalar
- Python
- Django
- SQLite (SQL verilənlər bazası)
- JSON (NoSQL yanaşması)
- HTML

## Layihənin strukturu
- content_project/ – Django layihəsi
- content_app/ – Əsas tətbiq
- data/site_data.json – JSON məlumatları
- content_app/models.py – News modeli
- content_app/views.py – Məlumatların oxunması
- content_app/admin.py – Admin panel
- content_app/templates/content_app/home.html – Veb səhifə

## Görülən işlər
1. Django layihəsi yaradıldı.
2. content_app tətbiqi yaradıldı.
3. News modeli vasitəsilə SQL verilənlər bazasında xəbərlər saxlanıldı.
4. Admin panel vasitəsilə xəbərlər əlavə edildi.
5. JSON faylında saytın adı, elanlar və əlaqə məlumatları saxlanıldı.
6. Django view vasitəsilə SQL və JSON məlumatları oxundu.
7. HTML şablonunda for və if şərtlərindən istifadə edildi.
8. Hər iki məlumat mənbəyi eyni veb səhifədə nümayiş etdirildi.

## İşə salınma qaydası

```bash
python manage.py migrate
python manage.py runserver
```

Brauzerdə: http://127.0.0.1:8000/

## Nəticə
Laboratoriya işi uğurla tamamlandı. SQL verilənlər bazası və JSON sənəd anbarından alınan məlumatlar Django vasitəsilə eyni səhifədə göstərildi.