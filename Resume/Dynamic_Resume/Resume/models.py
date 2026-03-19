from django.db import models
from django.utils import timezone

class ResumeEntry(models.Model):
    resume_id = models.CharField(max_length=20, unique=True, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    skills = models.TextField()
    content = models.TextField() # This is Professional Summary
    project_details = models.TextField(blank=True, null=True) # NEW FIELD
    created_at = models.DateTimeField(auto_now_add=True)
    download_count = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.resume_id:
            year = timezone.now().year
            count = ResumeEntry.objects.filter(resume_id__contains=f'RES-{year}').count()
            self.resume_id = f"RES-{year}-{1001 + count}"
        super().save(*args, **kwargs)

class ActivityLog(models.Model):
    resume_id = models.CharField(max_length=20)
    action = models.CharField(max_length=100)
    method = models.CharField(max_length=50, blank=True)
    recipient = models.CharField(max_length=100, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)