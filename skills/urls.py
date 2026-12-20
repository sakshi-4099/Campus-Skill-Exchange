
from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [
    path(
    'update-request/<int:request_id>/<str:action>/',
    views.update_request,
    name='update_request'
),

    path('home/', views.home, name='home'),

    path('add-skill/', views.add_skill, name='add_skill'),

    path(
        'request-skill/<int:skill_id>/',
        views.request_skill,
        name='request_skill'
    ),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='skills/login.html'
        ),
        name='login'
    ),

    path('logout/', views.user_logout, name='logout'),
]
