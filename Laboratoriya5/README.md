# Laboratoriya 5 – Django Forms

## Məqsəd
Django Forms və ModelForm vasitəsilə tələbə qeydiyyatı və müraciət portalı yaratmaq.

## İstifadə olunan texnologiyalar
- Python
- Django
- SQLite
- HTML

## Görülən işlər
1. RegistrationForm adlı Django Form yaradıldı.
2. ApplicationForm adlı ModelForm yaradıldı.
3. Email ünvanı @azmiu.edu.az domeninə görə yoxlanıldı.
4. Yaş və ad-soyad üçün xüsusi validasiya qaydaları yazıldı.
5. HTML şablonlarında CSRF token və form xətaları göstərildi.
6. Müraciət məlumatları SQLite verilənlər bazasında saxlanıldı.
7. Uğurlu müraciət səhifəsi yaradıldı.

## Layihəni işə salmaq

```bash
python manage.py migrate
python manage.py runserver
```

## Səhifələr
- /register/ – Qeydiyyat
- /application/ – Müraciət forması
- /admin/ – İdarəetmə paneli

## Nəticə
Django Forms və ModelForm istifadə edilərək işlək tələbə müraciət portalı hazırlandı.