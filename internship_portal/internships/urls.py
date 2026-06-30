from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.post_internship, name='post_internship'),
    path('edit/<int:id>/', views.edit_internship, name='edit_internship'),
    path('list/', views.internship_list, name='internship_list'),
]