# Laboratoriya №7 – Asinxron veb-tətbiqetmələr

## 1. Sinxron icra nədir?
Sinxron icrada əməliyyatlar ardıcıl şəkildə yerinə yetirilir. Bir əməliyyat tamamlanmadan növbəti əməliyyat başlamır. Bu üsul sadədir, lakin uzun gözləmə tələb edən əməliyyatlarda ümumi icra vaxtını artırır.

## 2. Asinxron icra nədir?
Asinxron icrada gözləmə tələb edən əməliyyatlar digər əməliyyatların davam etməsinə mane olmur. Python dilində async və await açar sözlərindən istifadə edilir. Django-da asinxron görünüş funksiyaları async def ilə yaradılır.

## 3. Sinxron və asinxron funksiyalar
Sinxron funksiya def ilə, asinxron funksiya isə async def ilə yazılır. Sinxron funksiyada əməliyyatlar ardıcıl icra olunur. Asinxron funksiyada asyncio.gather() vasitəsilə bir neçə əməliyyat paralel gözlənilə bilər.

## 4. asyncio.sleep() metodu
asyncio.sleep() asinxron gözləmə yaratmaq üçün istifadə olunur. Bu metod digər asinxron əməliyyatların davam etməsinə imkan verir. Sinxron time.sleep() isə cari icra axınını gözlədir.

## 5. Asinxron ORM metodları
Django ORM verilənlər bazası ilə işləməyə imkan verir. Asinxron ORM metodlarına aget() və acount() daxildir. Sorğu nəticələrini asinxron oxumaq üçün async for istifadə edilir. filter() metodu ilə yaradılmış sorğular da asinxron şəkildə oxuna bilər.

## 6. ASGI və WSGI
WSGI sinxron veb-server interfeysidir. ASGI isə asinxron veb-server interfeysidir. ASGI asinxron sorğuların idarə edilməsini dəstəkləyir. Asinxron Django tətbiqlərinin imkanlarından tam yararlanmaq üçün ASGI serverindən istifadə etmək məqsədəuyğundur.

## 7. Asinxron icranın üstünlükləri
- Gözləmə vaxtından səmərəli istifadə edir.
- Eyni vaxtda bir neçə əməliyyatın idarə edilməsinə imkan verir.
- Şəbəkə və verilənlər bazası əməliyyatlarında faydalıdır.

## 8. Asinxron icranın çatışmazlıqları
- Kodun yazılması və başa düşülməsi daha mürəkkəb ola bilər.
- async və await qaydalarına düzgün əməl edilməlidir.
- Sinxron və asinxron kodun qarışdırılması problemlər yarada bilər.
- CPU tələb edən ağır əməliyyatları avtomatik sürətləndirmir.

## 9. Təcrübənin nəticəsi
Laboratoriya işində Django vasitəsilə sinxron və asinxron görünüş funksiyaları yaradılmışdır. Sinxron sorğunun icra müddəti 3.00 saniyə, asinxron sorğunun icra müddəti isə 1.01 saniyə olmuşdur. Nəticələr göstərir ki, asinxron icra gözləmə tələb edən əməliyyatlarda daha səmərəli ola bilər.

## 10. İstifadə olunan texnologiyalar
- Python
- Django
- SQLite
- asyncio
- Django ORM