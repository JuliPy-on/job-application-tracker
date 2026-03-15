from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import JobApplication
from django.http import JsonResponse



def job_list(request):
    """"Main page with a list of all job applications"""
    # Главная страница со списком всех вакансий
    jobs = JobApplication.objects.all()
    
    # Statistics, Статистика
    total_jobs = jobs.count()
    applied = jobs.filter(status='applied').count()
    interview = jobs.filter(status='interview').count()
    offers = jobs.filter(status='offer').count()
    
    context = {
        'jobs': jobs,
        'total_jobs': total_jobs,
        'applied': applied,
        'interview': interview,
        'offers': offers,
    }
    return render(request, 'tracker/job_list.html', context)


def job_create(request):
    """Page for adding a new job application"""
    #Страница добавления новой вакансии
    if request.method == 'POST':
        # Get data from the form, Получаем данные из формы
        company = request.POST.get('company')
        position = request.POST.get('position')
        url = request.POST.get('url')
        status = request.POST.get('status')
        notes = request.POST.get('notes')
        
        # Create a new record, Создаём новую запись
        JobApplication.objects.create(
            company=company,
            position=position,
            url=url,
            status=status,
            notes=notes
        )
        
        return redirect('job_list')
    
    return render(request, 'tracker/job_form.html')


def job_update(request, pk):
    """Page for editing a job application"""
    #Страница редактирования вакансии
    job = get_object_or_404(JobApplication, pk=pk)
    
    if request.method == 'POST':
        job.company = request.POST.get('company')
        job.position = request.POST.get('position')
        job.url = request.POST.get('url')
        job.status = request.POST.get('status')
        job.notes = request.POST.get('notes')
        job.save()
        
        return redirect('job_list')
    
    context = {'job': job}
    return render(request, 'tracker/job_form.html', context)


def job_delete(request, pk):
    """Page for deleting a job application"""
    #Удаление вакансии
    job = get_object_or_404(JobApplication, pk=pk)
    
    if request.method == 'POST':
        job.delete()
        return redirect('job_list')
    
    context = {'job': job}
    return render(request, 'tracker/job_confirm_delete.html', context)
