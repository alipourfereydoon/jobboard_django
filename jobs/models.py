from django.db import models
from django.urls import reverse

class Job(models.Model):
    class EmploymentType(models.TextChoices):
        FULL_TIME = "full_time", "تمام‌وقت"
        PART_TIME = "part_time", "پاره‌وقت"
        CONTRACT = "contract", "قراردادی"
        REMOTE = "remote", "دورکاری"
    class ExperienceLevel(models.TextChoices):
        ENTRY = "entry", "کارآموز / تازه‌کار"
        JUNIOR = "junior", "جونیور"
        MID = "mid", "متوسط"
        SENIOR = "senior", "ارشد"
    title = models.CharField("عنوان شغلی", max_length=150)
    company_name = models.CharField("نام شرکت", max_length=120)
    location = models.CharField("موقعیت مکانی", max_length=120)
    employment_type = models.CharField("نوع همکاری", max_length=20, choices=EmploymentType.choices, default=EmploymentType.FULL_TIME)
    experience_level = models.CharField("سطح تجربه", max_length=20, choices=ExperienceLevel.choices, default=ExperienceLevel.ENTRY)
    salary = models.CharField("حقوق", max_length=120, blank=True)
    description = models.TextField("شرح شغل")
    skills = models.CharField("مهارت‌ها", max_length=300, blank=True, help_text="مهارت‌ها را با ویرگول جدا کنید")
    is_active = models.BooleanField("فعال", default=True)
    created_at = models.DateTimeField("ایجاد شده", auto_now_add=True)
    updated_at = models.DateTimeField("به‌روزرسانی", auto_now=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "آگهی شغلی"
        verbose_name_plural = "آگهی‌های شغلی"
        indexes = [models.Index(fields=["is_active", "-created_at"], name="job_active_created_idx"), models.Index(fields=["location"], name="job_location_idx"), models.Index(fields=["employment_type"], name="job_type_idx")]
    @property
    def skill_list(self):
        """Return non-empty skills split on either Persian or English commas."""
        return [skill.strip() for skill in self.skills.replace("،", ",").split(",") if skill.strip()]
    def __str__(self):
        return f"{self.title} — {self.company_name}"
    def get_absolute_url(self):
        return reverse("jobs:detail", kwargs={"pk": self.pk})
