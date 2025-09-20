from django.urls import path
from Basics import views
urlpatterns = [
    path('Number/',views.Number,name="Number"),
    path('Calculator/',views.Calculator,name="Calculator")

]
