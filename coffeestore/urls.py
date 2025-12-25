from django.urls import path,include
from coffeestore.views import home


urlpatterns = [
    path("", home, name="home"),  
]


