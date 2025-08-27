from django.shortcuts import render
from django.http import HttpResponse
from .models import track
from django.shortcuts import redirect   
# Create your views here.
def alltracks (request) :
   context={}
   context['track']=track.objects.all()
   return render (request,'track/list.html',context)
def gettrackbyid (request) :
    return HttpResponse('<h1>hello this is gettrackbyid </h1>')
def inserttrack(request):
    if request.method == "POST":
        track_name = request.POST.get('track')
        image = request.FILES.get('image')
        track.objects.create(track=track_name, image=image)
    return render (request ,'track/insert.html')

def updatetrack (request,id) :
    tracks=track.objects.get(id=id)
    context={}
    context['track']=tracks
    if request.method == 'POST':
        tracks.track=request.POST.get('track')
        if request.FILES.get("image"):
            tracks.image = request.FILES.get("image")
        tracks.save()
        return redirect('alltracks')
    return render (request,'track/update.html',context)


def deletetrack (request,id) :
    track.objects.filter(id=id).update(status=False)
    return redirect('alltracks')