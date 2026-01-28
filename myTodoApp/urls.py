
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home-page'),
    path('register/', views.SignupPage, name='register-page'),
    path('login/', views.LoginPage, name='login-page'),
    path('delete/<str:name>/', views.DeleteTask, name='delete'),
    path('update/<str:name>/', views.Update, name='update'),
    path('logout/', views.LogoutPage, name='logout'),
  
]