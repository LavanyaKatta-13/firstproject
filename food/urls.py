from django.urls import path
from food.views import *

app_name='biryani'
urlpatterns=[
    path('biryani/',biryani,name='biryani'),
    path('details/',details,name='details'),
]