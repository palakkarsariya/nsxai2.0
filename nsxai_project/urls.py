from . import views
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from patients import views as patient_views

urlpatterns = [
    path("",patient_views.customer_report,name='customer_report'),
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='patients/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('patients/', include('patients.urls')),
]