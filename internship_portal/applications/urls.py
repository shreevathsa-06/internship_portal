from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:id>/', views.apply_internship, name='apply_internship'),
    path('update/<int:id>/<str:status>/', views.update_status, name='update_status'),
    path('accept/<int:application_id>/', views.accept_offer, name='accept_offer'),
]