# سینما تیکت

پروژه‌ی نهایی برنامه‌سازی پیشرفته، پاییز ۱۴۰۵ - گروه ۰۲

سامانه‌ی فروش آنلاین بلیت سینما با جنگو و PostgreSQL.

## پیش‌نیازها

- پایتون 3.12 یا بالاتر
- PostgreSQL

## نصب و اجرا

دستورها برای PowerShell ویندوز هستند و باید در همین پوشه (کنار `manage.py`) اجرا شوند.

۱. ساخت محیط مجازی و نصب کتابخانه‌ها:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

۲. ساخت پایگاه داده. این دستورها را در SQL Shell (psql) یا pgAdmin با کاربر `postgres` بزنید و به‌جای `your-password` یک رمز دلخواه بگذارید:

```sql
CREATE USER cinema_user WITH PASSWORD 'your-password' CREATEDB;
CREATE DATABASE cinema_ticket OWNER cinema_user;
```

دسترسی `CREATEDB` برای اجرای تست‌ها لازم است، چون جنگو یک پایگاه داده‌ی موقت می‌سازد.

۳. ساخت فایل تنظیمات:

```powershell
copy .env.example .env
```

بعد در فایل `.env` مقدار `DB_PASSWORD` را همان رمز مرحله‌ی قبل بگذارید و `SECRET_KEY` را با خروجی این دستور پر کنید:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

۴. ساخت جدول‌ها و اجرای سایت:

```powershell
python manage.py migrate
python manage.py runserver
```

سایت روی http://127.0.0.1:8000 باز می‌شود.

## تست و بررسی کد

```powershell
python manage.py test
python manage.py makemigrations --check
ruff check .
ruff format --check .
```

## کارت مشخصات گروه ۰۲

این مقادیر فقط در `config/constants.py` تعریف شده‌اند.

| پارامتر | قاعده | مقدار |
| --- | --- | --- |
| سالن ۱: تعداد ردیف | 8 + (g mod 5) | 10 |
| سالن ۱: صندلی در هر ردیف | 12 + 2 × (g mod 4) | 16 (راهرو پس از صندلی 8) |
| سالن ۲: تعداد ردیف | 6 + (g mod 3) | 8 |
| سالن ۲: صندلی در هر ردیف | 10 + (g mod 5) | 12 (بدون راهرو) |
| فاصله‌ی آماده‌سازی سالن | 10 + 5 × (g mod 3) | 20 دقیقه |
| حداکثر صندلی در هر خرید | 6 + (g mod 3) | 8 |
| اعتبار کد یک‌بارمصرف | 90 + 30 × (g mod 4) | 150 ثانیه |
| مهلت لغو پیش از سانس | 1 + (g mod 3) | 3 ساعت |
| نگهداری موقت صندلی | 7 + (g mod 6) | 9 دقیقه |
| قالب کد پیگیری | CT-G{gg}-XXXXXXXX | CT-G02-XXXXXXXX |
| رنگ تأکید | g mod 6 | فیروزه‌ای `#12A594` |

## ساختار پروژه

| پوشه | مسئولیت |
| --- | --- |
| `config` | تنظیمات، مقادیر کارت گروه و آدرس‌های اصلی |
| `core` | چیزهای مشترک بین اپ‌ها |
| `accounts` | کاربر، ثبت‌نام و ورود با کد یک‌بارمصرف |
| `catalog` | ژانر و فیلم |
| `venues` | سالن و صندلی |
| `showtimes` | سانس و بررسی تداخل |
| `booking` | رزرو، بلیت و خرید |
| `wallet` | کیف پول و تراکنش‌ها |
| `panel` | پنل مدیریت سفارشی |
| `reports` | گزارش‌های فروش |
| `templates` و `static` | قالب پایه و فایل‌های CSS و JS مشترک |
