from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.signup, name='signup'),
    path('login/', views.custom_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='users/login.html'), name='logout'),
    path('doctor-dashboard/', views.doctor_dashboard, name='doctor-dashboard'),
    path('patient-dashboard/', views.patient_dashboard, name='patient-dashboard'),
]
