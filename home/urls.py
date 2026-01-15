from django.urls import path
from home import views as home_views

app_name = 'home'
urlpatterns = [
    path('', home_views.home, name='home'),
    path('/contato', home_views.home, name='contato'),
    ]

