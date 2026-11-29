Laboratoriya №4 – Verilənlər bazası və modellər

Məqsəd

Django ORM sistemini öyrənmək, verilənlər bazası ilə işləmək, modellər yaratmaq və müxtəlif ORM sorğularından istifadə etmək.

İstifadə olunan texnologiyalar

- Python
- Django 6.1.3
- SQLite
- PostgreSQL (konfiqurasiya nümunəsi)

Yerinə yetirilən tapşırıqlar

1. Modellərin yaradılması

"models.py" faylında üç model yaradılmışdır:

- Faculty – fakültə məlumatlarını saxlayır.
- Student – tələbə məlumatlarını saxlayır və Faculty modeli ilə ForeignKey əlaqəsinə malikdir.
- Subject – fənn məlumatlarını saxlayır və Student modeli ilə ManyToManyField əlaqəsinə malikdir.

2. Django Admin

Modellər "admin.py" faylında qeydiyyatdan keçirilmişdir. Superuser yaradılmış və test məlumatları əlavə edilmişdir.

3. ORM sorğuları

"orm_queries.py" faylında aşağıdakı sorğular tətbiq edilmişdir:

- filter() – məlumatları filtrləmək.
- exclude() – müəyyən şərtə uyğun olmayan məlumatları seçmək.
- order_by() – məlumatları sıralamaq.
- annotate() – əlavə hesablanmış məlumat əldə etmək.
- select_related() – əlaqəli məlumatları birlikdə əldə etmək.

Sorğuların icrası:

python manage.py shell -c "from university.orm_queries import run_orm_queries; run_orm_queries()"

4. Verilənlər bazası konfiqurasiyası

Layihədə əsas verilənlər bazası kimi SQLite istifadə olunur. "settings.py" faylında PostgreSQL üçün nümunə konfiqurasiya da əlavə edilmişdir.

SQLite və PostgreSQL fərqləri:

- SQLite məlumatları bir faylda saxlayır və əlavə server tələb etmir.
- PostgreSQL server əsaslı verilənlər bazası sistemidir.
- SQLite kiçik layihələr və öyrənmə üçün əlverişlidir.
- PostgreSQL daha böyük layihələrdə və çoxistifadəçili sistemlərdə geniş istifadə olunur.

PostgreSQL nümunəsinin işlədilməsi üçün PostgreSQL serveri və uyğun Python sürücüsü tələb olunur.

Layihənin işə salınması

1. Virtual mühiti aktivləşdirmək.
2. Asılılıqları quraşdırmaq:

pip install django

3. Miqrasiyaları tətbiq etmək:

python manage.py migrate

4. Serveri işə salmaq:

python manage.py runserver

5. Admin panelə daxil olmaq:

"http://127.0.0.1:8000/admin/"

Nəticə

Laboratoriya işi zamanı Django modelləri yaradılmış, modellər arasında əlaqələr qurulmuş, Admin panel vasitəsilə test məlumatları əlavə edilmiş və əsas ORM sorğuları uğurla icra olunmuşdur.