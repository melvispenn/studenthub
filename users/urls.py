from django.urls import path
from . import views


urlpatterns = [
    path('', views.user_index, name='user_index'),
    path('time/',views.current_time, name='current_time'),
]
