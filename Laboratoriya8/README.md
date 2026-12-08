Laboratoriya 8 – Səhifələr, şablonlar və statik fayllar

Məqsəd

Bu laboratoriya işində Django vasitəsilə veb səhifələrin yaradılması, HTML şablonlarından istifadə, template inheritance və statik faylların qoşulması öyrənilmişdir.

İstifadə olunan texnologiyalar

- Python
- Django
- HTML
- CSS
- JavaScript

Layihənin strukturu

- "template_project/" – Django layihəsinin əsas qovluğu
- "pages/" – səhifələri idarə edən tətbiq
- "templates/pages/" – HTML şablonları
- "static/css/" – CSS faylları
- "static/js/" – JavaScript faylları
- "static/images/" – şəkillər
- "manage.py" – layihənin idarəetmə faylı

Hazırlanmış səhifələr

1. Ana səhifə
2. Xidmətlər
3. Haqqımızda

Yerinə yetirilən işlər

- "base.html" əsas şablonu yaradılmışdır.
- Digər HTML səhifələri "base.html" şablonundan miras alır.
- Django URL sistemi vasitəsilə səhifələr əlaqələndirilmişdir.
- CSS ilə veb saytın dizaynı hazırlanmışdır.
- JavaScript vasitəsilə interaktivlik əlavə edilmişdir.
- Şəkil statik fayl kimi layihəyə qoşulmuşdur.
- "STATIC_URL" və "STATICFILES_DIRS" parametrləri konfiqurasiya edilmişdir.

Layihənin işə salınması

python -m venv venv

pip install django

python manage.py migrate

python manage.py runserver

Brauzerdə "http://127.0.0.1:8000/" ünvanını açın.

Nəticə

Laboratoriya işi uğurla yerinə yetirilmiş, Django-da şablonlardan istifadə, səhifələr arasında keçid və statik faylların qoşulması praktik olaraq tətbiq edilmişdir.