from django.core.management.base import BaseCommand
from jobs.models import Job

SAMPLES = [
 {"title":"توسعه‌دهنده بک‌اند پایتون", "company_name":"راهکار نو", "location":"تهران", "employment_type":"full_time", "experience_level":"mid", "salary":"توافقی", "description":"طراحی و توسعه سرویس‌های وب مقیاس‌پذیر با Python و Django. همکاری نزدیک با تیم محصول و بازبینی کد.", "skills":"Python, Django, REST API, PostgreSQL"},
 {"title":"طراح رابط کاربری UI/UX", "company_name":"استودیو آبی", "location":"دورکاری", "employment_type":"remote", "experience_level":"junior", "salary":"۲۵ تا ۳۵ میلیون تومان", "description":"طراحی تجربه‌های دیجیتال ساده و دسترس‌پذیر، ساخت وایرفریم و همکاری با توسعه‌دهندگان فرانت‌اند.", "skills":"Figma, UI, UX, Design systems"},
 {"title":"کارشناس بازاریابی دیجیتال", "company_name":"فردا مارکت", "location":"اصفهان", "employment_type":"full_time", "experience_level":"mid", "salary":"توافقی", "description":"برنامه‌ریزی کمپین‌های دیجیتال، تحلیل عملکرد کانال‌ها و تولید گزارش‌های رشد.", "skills":"SEO, Google Analytics, Content"},
 {"title":"Frontend Developer", "company_name":"Northstar Labs", "location":"Remote", "employment_type":"remote", "experience_level":"senior", "salary":"Negotiable", "description":"Build fast, accessible web interfaces and collaborate with a distributed product team.", "skills":"JavaScript, HTML, CSS, React"},
 {"title":"کارآموز تحلیل داده", "company_name":"داده‌نگار", "location":"تهران", "employment_type":"part_time", "experience_level":"entry", "salary":"پرداخت کمک‌هزینه", "description":"همراهی با تیم تحلیل در پاک‌سازی داده‌ها، ساخت داشبورد و پاسخ به پرسش‌های کسب‌وکار.", "skills":"Excel, SQL, Python"},
 {"title":"مهندس DevOps", "company_name":"ابر سپید", "location":"شیراز", "employment_type":"contract", "experience_level":"senior", "salary":"توافقی", "description":"بهبود فرایند استقرار، نگهداری زیرساخت ابری و افزایش پایداری سرویس‌ها.", "skills":"Linux, Docker, CI/CD, Cloud"},
]
class Command(BaseCommand):
    help = "Create or refresh the sample job listings."
    def add_arguments(self, parser): parser.add_argument("--clear", action="store_true", help="Remove all current listings first")
    def handle(self, *args, **options):
        if options["clear"]: Job.objects.all().delete()
        for data in SAMPLES:
            Job.objects.update_or_create(title=data["title"], company_name=data["company_name"], defaults=data)
        self.stdout.write(self.style.SUCCESS(f"نمونه آگهی‌ها آماده است ({len(SAMPLES)} آگهی)."))
