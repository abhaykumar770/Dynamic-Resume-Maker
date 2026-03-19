from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import timedelta
from django.http import HttpResponse
from .models import ResumeEntry, ActivityLog
from .utils import generate_password_pdf

# Access control (20-minute lock)
DEPLOY_TIME = timezone.now()

def create_resume(request):
    if timezone.now() > DEPLOY_TIME + timedelta(minutes=20):
        return render(request, 'expired.html', {"msg": "Resume submission time has expired."})

    if request.method == "POST":
        resume = ResumeEntry.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            dob=request.POST.get('dob'),
            skills=request.POST.get('skills'),
            content=request.POST.get('content'),
            project_details=request.POST.get('project_details') # For the 2-3 page requirement
        )
        ActivityLog.objects.create(resume_id=resume.resume_id, action="Resume Created")
        return redirect('success_page', res_id=resume.resume_id)

    return render(request, 'resume_form.html')

# THIS IS THE MISSING FUNCTION CAUSING YOUR ERROR
def finalize_resume(request, res_id):
    resume = get_object_or_404(ResumeEntry, resume_id=res_id)
    expiry_time = resume.created_at + timedelta(hours=24)
    password = f"{resume.name}-{resume.dob}"
    return render(request, 'success.html', {
        'resume': resume, 
        'password': password,
        'expiry_time': expiry_time
    })

def download_resume(request, res_id):
    resume = get_object_or_404(ResumeEntry, resume_id=res_id)
    if timezone.now() > resume.created_at + timedelta(hours=24):
        return render(request, 'expired.html', {"msg": "This link has expired."})
    
    resume.download_count += 1
    resume.save()
    ActivityLog.objects.create(resume_id=res_id, action="Downloaded")

    pdf_data, password = generate_password_pdf(resume)
    response = HttpResponse(pdf_data, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Resume_{res_id}.pdf"'
    return response