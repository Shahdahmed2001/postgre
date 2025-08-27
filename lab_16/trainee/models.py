from django.db import models
from track.models import track

# Create your models here.
class Trainee (models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, blank=True, null=True)
    image = models.ImageField(upload_to='trainee/images', null=True, blank=True)
    status=models.BooleanField(default=True)
    trackid=models.ForeignKey(track,on_delete=models.CASCADE,null=True)

    @classmethod
    def getalltrainees(cls):
     return cls.objects.all()

    @classmethod
    def gettraineebyid(cls,id):
     return cls.objects.get(id=id) 