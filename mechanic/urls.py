from django.urls import path

from home.urls import app_name
from mechanic import views as mechanic_views



import mechanic
app_name='mechanic'

urlpatterns = [
    path('', mechanic_views.mechanic, name='mechanic'),
    # path('blog/catalogo.html/', mechanic_views.mechanic),
]
