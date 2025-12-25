from django.urls import path
from coffeestore.api.views import CoffeeList, CoffeeDetail

urlpatterns = [
    path("api/coffee/", CoffeeList.as_view()),       
    path("api/coffee/<int:pk>/", CoffeeDetail.as_view()),  
]
