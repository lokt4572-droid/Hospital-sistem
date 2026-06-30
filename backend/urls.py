from django.urls import path
from . import views

urlpatterns = [
    path('', views.home1, name='home1'),
    path('registration', views.registration, name='registration' ),
    path('<int:pk>/', views.PatientView.as_view(), name='patients'),
    path('<int:pk>/update', views.PatientUpdateViews.as_view(), name='update'),
    path('<int:pk>/delete', views.PatientDeletetViews.as_view(), name='delete')
    
    
    ]
    
