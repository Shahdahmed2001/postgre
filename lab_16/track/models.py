from django.db import models

class track (models.Model):
    id = models.AutoField(primary_key=True)
    track = models.CharField(max_length=100)
    image = models.ImageField(upload_to='track/images', null=True, blank=True)
    status=models.BooleanField(default=True)

    @classmethod
    def getalltracks(cls):
     return cls.objects.all()

    @classmethod
    def gettrackbyid(cls,id):
     return cls.objects.get(id=id)

