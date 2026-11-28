from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from .forms import JobSearchForm
from .models import Job

def home(request):
    jobs = Job.objects.filter(is_active=True)
    return render(request, "jobs/home.html", {"featured_jobs": jobs[:6], "job_count": jobs.count(), "company_count": jobs.values("company_name").distinct().count()})

def job_list(request):
    form = JobSearchForm(request.GET or None)
    jobs = Job.objects.filter(is_active=True)
    if form.is_valid():
        q, location, kind = form.cleaned_data["q"], form.cleaned_data["location"], form.cleaned_data["employment_type"]
        if q: jobs = jobs.filter(models_q(q))
        if location: jobs = jobs.filter(location__icontains=location)
        if kind: jobs = jobs.filter(employment_type=kind)
    page_obj = Paginator(jobs, 8).get_page(request.GET.get("page"))
    return render(request, "jobs/job_list.html", {"form": form, "page_obj": page_obj, "jobs": page_obj.object_list})

def models_q(value):
    from django.db.models import Q
    return Q(title__icontains=value) | Q(company_name__icontains=value) | Q(description__icontains=value) | Q(skills__icontains=value)

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    return render(request, "jobs/job_detail.html", {"job": job})
