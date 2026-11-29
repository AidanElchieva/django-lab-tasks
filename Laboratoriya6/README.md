# Laboratoriya 6 – Autentifikasiya və avtorizasiya

## Məqsəd
Django framework-də istifadəçi qeydiyyatı, sistemə giriş və çıxış, həmçinin icazələrin idarə edilməsini öyrənmək.

## İstifadə olunan texnologiyalar
- Python
- Django
- SQLite
- HTML

## Əsas funksiyalar
1. İstifadəçi qeydiyyatı (Register).
2. Sistemə giriş (Login).
3. Sistemdən çıxış (Logout).
4. `@login_required` dekoratoru ilə səhifələrin qorunması.
5. `@permission_required` ilə redaktə və silmə icazələrinin yoxlanılması.
6. İcazəsiz istifadəçilər üçün 403 xəbərdarlıq səhifəsi.

## Layihənin işə salınması

1. Virtual mühiti aktivləşdirin.
2. Lazımi paketləri quraşdırın:
   `pip install -r ../requirements.txt`
3. Miqrasiyaları tətbiq edin:
   `python manage.py migrate`
4. Serveri başladın:
   `python manage.py runserver`

## URL ünvanları
- `/register/` – qeydiyyat
- `/login/` – sistemə giriş
- `/logout/` – sistemdən çıxış
- `/` – ana səhifə
- `/edit/1/` – məlumatın redaktəsi
- `/delete/1/` – məlumatın silinməsi

## Nəticə
Laboratoriya işində Django-nun autentifikasiya və avtorizasiya sistemi tətbiq edilmiş, istifadəçilərin giriş və əməliyyat icazələri yoxlanılmışdır.