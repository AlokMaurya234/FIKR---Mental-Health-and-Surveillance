
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('signup', views.signup, name="signup"),
    path('signin', views.signin, name="signin"),
    path('signout' ,views.signout, name="signout"),
    path('survey',views.survey,name="survey"),
    path('result',views.result,name="result"),
  # path('welcome',views.blogs,name="blogs"),
    path('blog',views.blog,name="blog"),
   
]
