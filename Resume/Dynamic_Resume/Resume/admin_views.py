from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.db.models.functions import TruncDate
from .models import ResumeEntry, ActivityLog

@staff_member_required
def admin_dashboard(request):
    # Data for Requirement 3.0: Daily Resume Creation
    daily_resumes = ResumeEntry.objects.annotate(date=TruncDate('created_at')) \
        .values('date').annotate(count=Count('id')).order_by('date')
    
    # Data for Daily Downloads
    daily_downloads = ActivityLog.objects.filter(action="PDF Downloaded") \
        .annotate(date=TruncDate('timestamp')) \
        .values('date').annotate(count=Count('id')).order_by('date')

    context = {
        'dates': [d['date'].strftime("%Y-%m-%d") for d in daily_resumes],
        'counts': [d['count'] for d in daily_resumes],
        'download_counts': [d['count'] for d in daily_downloads],
    }
    return render(request, 'admin/dashboard.html', context)