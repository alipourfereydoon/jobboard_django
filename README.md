# جابینو | سامانه کاریابی — مرحله اول

یک پروژه آموزشی و قابل توسعه با Python، Django، HTML، CSS و JavaScript. رابط کاربری فارسی و راست‌به‌چپ است؛ داده‌ها و متن‌های انگلیسی نیز با UTF-8 پشتیبانی می‌شوند. مرحله اول شامل نمایش، جست‌وجو، فیلتر و جزئیات آگهی‌هاست. ثبت درخواست و پنل شرکت‌ها هنوز پیاده‌سازی نشده‌اند.

## نقشه راه
- **مرحله ۱ — آماده:** آگهی‌ها، جست‌وجو و فیلتر، صفحه جزئیات، پنل مدیریت، داده نمونه و CI.
- **مرحله ۲ — برنامه بعدی:** حساب کاربری و ارسال/پیگیری درخواست شغلی و رزومه.
- **مرحله ۳ — برنامه آینده:** پنل شرکت‌ها و مدیریت آگهی‌ها.
- **مرحله ۴ — توسعه بیشتر:** رابط API، بهبود امنیت استقرار، مستندات و قابلیت‌های تکمیلی.

## پیش‌نیاز
Python 3.10 یا بالاتر. دستورات را از پوشه پروژه اجرا کنید.

### Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_jobs
python manage.py runserver
```
اگر فعال‌سازی در PowerShell محدود است، به‌جای آن در Command Prompt از `.venv\Scripts\activate.bat` استفاده کنید.

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_jobs
python manage.py runserver
```
سپس صفحه اصلی را در نشانی پیش‌فرض نمایش‌داده‌شده در ترمینال باز کنید؛ معمولاً `http://127.0.0.1:8000/` است. آگهی‌ها در `/jobs/` و پنل مدیریت در `/admin/` قرار دارند. برای ورود به مدیریت، ابتدا با `python manage.py createsuperuser` مدیر بسازید.

اجرای دوباره `python manage.py seed_jobs` آگهی‌های نمونه را تکراری نمی‌کند. گزینه `python manage.py seed_jobs --clear` همه آگهی‌های موجود را حذف و نمونه‌ها را دوباره وارد می‌کند.

## آزمون و بررسی
```bash
python manage.py check
python manage.py test
```

## تنظیمات محیطی
در حالت توسعه `DJANGO_DEBUG` به‌صورت پیش‌فرض روشن است. پیش از استقرار، `DJANGO_SECRET_KEY` را روی مقداری امن تنظیم کنید، `DJANGO_DEBUG=0` بگذارید و `DJANGO_ALLOWED_HOSTS` را با میزبان‌های واقعی پر کنید. مقدار پیش‌فرض کلید فقط برای توسعه محلی است.

## کار با Git و GitHub
```bash
git init
git add .
git commit -m "Build stage 1 job board"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```
برای نمایش فعالیت حرفه‌ای، تغییرات را در چند commit کوچک و روشن ثبت کنید؛ مثلاً `Add job search and filters` یا `Create responsive Persian homepage`. پیش از commit، `python manage.py check` و `python manage.py test` را اجرا کنید. پایگاه داده محلی و محیط مجازی به‌واسطه `.gitignore` به مخزن افزوده نمی‌شوند.

## تصاویر پروژه
پس از اجرای پروژه، از صفحه اصلی، فهرست آگهی‌ها و جزئیات یک آگهی اسکرین‌شات بگیرید و در پوشه‌ای به نام `screenshots/` قرار دهید. سپس تصاویر را در این بخش README معرفی کنید. فایل تصویری نمونه در این بسته درج نشده است.

## فناوری‌ها
Django 5.2، SQLite، قالب‌های Django، CSS واکنش‌گرا، JavaScript ساده و GitHub Actions. پروژه برای آموزش و توسعه مرحله‌ای آماده شده است؛ درخواست شغلی هنوز عمداً غیرفعال است.
