from django.urls import path
from instamart.views import *

app_name='chocolates'

urlpatterns=[
    path('chocolates/',chocolates,name='chocolates'),
    path('details/',details,name='details')
]