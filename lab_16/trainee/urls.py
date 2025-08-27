from django.urls import path
from .views import *
urlpatterns = [
    path('alltrainee/',alltrainee,name='alltrainee'),
    path('gettraineebyid/',gettraineekbyid),
    path('updatetrainee/<int:id>/',updatetrainee,name='updatetrainee'),
    path('deletetrainee/<int:id>/',deletetrainee,name='deletetrainee'),
    path('inserttrainee/',inserttrainee,name='inserttrainee')
]