from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:external_id>/', views.post_detail, name='post_detail'),
    path('repeat/', views.repeat_string, name='repeat_string'),
]
