from django.urls import path
from Guest import views
app_name="Guest"
urlpatterns = [
    path('Commander/',views.Commander,name="Commander"),
    path('Login/',views.Login,name="Login"),
    path('index/',views.index,name="index"),
]