from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_resume, name='create_resume'),
    path('success/<str:res_id>/', views.finalize_resume, name='success_page'),
    path('download/<str:res_id>/', views.download_resume, name='download_resume'),
]