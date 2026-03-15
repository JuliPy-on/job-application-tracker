from django.db import models
from django.utils import timezone


class JobApplication(models.Model):
    """Model for storing information about job applications"""
    # Модель для хранения информации об откликах на вакансии
    
    # Response statuses
    # Статусы отклика
    STATUS_CHOICES = [
        ('applied', 'Applied'), # Отправлено
        ('viewed', 'Viewed'), # Просмотрено
        ('interview', 'Interview'), # Интервью
        ('offer', 'Offer'), # Оффер
        ('rejected', 'Rejected'), # Отказ
    ]
    
    # Model fields
    # Поля модели
    company = models.CharField(max_length=200, verbose_name ='Company') #'Компания'
    position = models.CharField(max_length=200, verbose_name ='Position') #'Позиция'
    url = models.URLField(blank=True, verbose_name = 'Job Link') #'Ссылка на вакансию'
    status = models.CharField(
        max_length = 20,
        choices = STATUS_CHOICES,
        default ='applied',
        verbose_name = 'Status' #'Статус'
    )
    applied_date = models.DateTimeField(default=timezone.now, verbose_name = 'Application date') #'Дата отклика'
    notes = models.TextField(blank=True, verbose_name = 'Notes') #'Заметки'
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Job application' #'Отклик на вакансию'
        verbose_name_plural = 'Job applications' #'Отклики на вакансии'
        ordering = ['-applied_date']  # Sort by date(Newest first), Сортировка по дате (новые сверху)
    
    def __str__(self):
        """How the onject will be displayed"""
        #"""Как будет отображаться объект"""
        return f"{self.position} в {self.company}"

