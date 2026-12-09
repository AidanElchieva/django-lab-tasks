Laboratoriya №10 – Giriş məhdudiyyətləri və JWT autentifikasiyası

1. Laboratoriyanın məqsədi

Bu laboratoriya işinin məqsədi Django REST Framework vasitəsilə istifadəçilərin autentifikasiyasını və avtorizasiyasını təmin etməkdir. Layihədə JWT (JSON Web Token) texnologiyasından istifadə olunur. İstifadəçilərə Admin, Teacher və Student rolları təyin edilir. Hər rol üçün fərqli giriş hüquqları müəyyən edilir.

2. İstifadə olunan texnologiyalar

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite

3. İstifadəçi rolları

Layihədə üç əsas istifadəçi qrupu yaradılmışdır:

- Admin: İdarəetmə hüquqlarına malikdir.
- Teacher: Müəllim bölməsinə daxil ola bilər.
- Student: Tələbə bölməsinə daxil ola bilər.

İstifadəçi rolları Django Groups vasitəsilə idarə olunur.

4. JWT autentifikasiyası

JWT (JSON Web Token) istifadəçinin kimliyini təsdiqləmək və qorunan API-lərə giriş vermək üçün istifadə olunan token sistemidir.

JWT üç hissədən ibarətdir:

1. Header: Tokenin tipi və istifadə olunan alqoritm haqqında məlumat saxlayır.
2. Payload: İstifadəçi ID-si və token haqqında digər məlumatları saxlayır.
3. Signature: Tokenin dəyişdirilmədiyini yoxlamaq üçün istifadə olunur.

5. Access Token və Refresh Token

Access Token qorunan API-lərə giriş üçün istifadə edilir. Bu layihədə onun etibarlılıq müddəti 30 dəqiqədir.

Refresh Token yeni Access Token əldə etmək üçün istifadə olunur. Onun etibarlılıq müddəti 1 gündür.

6. API ünvanları

API| Təyinatı
"/api/token/"| Access və Refresh Token əldə etmək
"/api/token/refresh/"| Yeni Access Token almaq
"/api/profile/"| İstifadəçi profilinə baxmaq
"/api/admin-only/"| Yalnız Admin üçün
"/api/teacher-only/"| Yalnız Teacher üçün
"/api/student-only/"| Yalnız Student üçün

7. API testləri

API sorğuları PowerShell və brauzer vasitəsilə yoxlanılmışdır.

Test nəticələri:

- Düzgün istifadəçi məlumatları ilə token əldə edildi.
- Token olmadan profilə giriş zamanı HTTP 401 cavabı alındı.
- Düzgün Access Token ilə profilə giriş uğurlu oldu.
- Teacher istifadəçisi müəllim bölməsinə daxil oldu.
- Teacher istifadəçisinin Student bölməsinə girişinə icazə verilmədi və HTTP 403 cavabı alındı.
- Refresh Token vasitəsilə yeni Access Token əldə edildi.

8. Postman nümunəsi

Token əldə etmək üçün:

Method: POST

URL: "http://127.0.0.1:8000/api/token/"

Body → raw → JSON:

{
    "username": "teacher1",
    "password": "YOUR_PASSWORD"
}

Qorunan API-yə giriş üçün:

Method: GET

URL: "http://127.0.0.1:8000/api/profile/"

Authorization:

- Type: Bearer Token
- Token: əldə edilmiş Access Token

9. HTTP status kodları

- 200 OK: Sorğu uğurla yerinə yetirildi.
- 401 Unauthorized: İstifadəçi autentifikasiya olunmayıb və ya token etibarsızdır.
- 403 Forbidden: İstifadəçinin həmin bölməyə giriş icazəsi yoxdur.

10. Nəticə

Laboratoriya işində Django REST Framework və Simple JWT istifadə edilərək giriş məhdudiyyətləri yaradılmışdır. İstifadəçilərə müxtəlif rollar verilmiş və rollara uyğun icazələr təyin edilmişdir. Access və Refresh Token mexanizmləri yoxlanılmışdır. Testlər nəticəsində autentifikasiya və avtorizasiya sisteminin düzgün işlədiyi təsdiqlənmişdir.