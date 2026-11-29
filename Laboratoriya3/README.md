Laboratoriya 3 – Django-da sorğuların idarə edilməsi

Məqsəd

Django framework-də verilənlər bazası ilə işləməyi, SQL sorğularını icra etməyi, tranzaksiyaları idarə etməyi və bağlantını bağlamağı öyrənmək.

İstifadə olunan texnologiyalar

- Python
- Django
- SQLite

Yerinə yetirilən işlər

1. Verilənlər bazası bağlantısı konfiqurasiya edildi.
2. İlkin miqrasiyalar icra edildi.
3. "django.db.connection" vasitəsilə SQL sorğuları yazıldı.
4. "lab3_students" cədvəli yaradıldı.
5. Tələbə məlumatı əlavə edildi və oxundu.
6. "transaction.atomic()" vasitəsilə tranzaksiya idarə edildi.
7. Xəta zamanı dəyişikliklərin geri qaytarılması (rollback) yoxlanıldı.
8. "connection.close()" vasitəsilə verilənlər bazası bağlantısı bağlandı.

Proqramın işə salınması

Virtual mühiti aktivləşdirin və aşağıdakı əmri icra edin:

python manage.py migrate

SQL əməliyyatlarını başlatmaq üçün:

python manage.py shell -c "from core.database_operations import run_database_operations; run_database_operations()"

Nəticə

Laboratoriya işi zamanı Django vasitəsilə verilənlər bazası ilə birbaşa SQL əməliyyatları yerinə yetirildi. Tranzaksiya və bağlantının bağlanması uğurla yoxlanıldı.