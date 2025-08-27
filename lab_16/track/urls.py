from django.urls import path
from .views import *
urlpatterns = [
    path('alltracks/',alltracks,name="alltracks"),
    path('gettrackbyid/',gettrackbyid),
    path('updatetrack/<int:id>',updatetrack,name="update"),
    path('deletetrack/<int:id>',deletetrack,name="delete"),
    path('inserttrack/',inserttrack, name='inserttrack')

]