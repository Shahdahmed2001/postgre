
from django.shortcuts import render
from django.http import HttpResponse
from .models import Trainee
from django.shortcuts import redirect   
from .models import track
# Create your views here.
def alltrainee (request) :
    context={}
    context['trainee']=Trainee.objects.all()
    return render (request,'trainee/list.html',context)


def gettraineekbyid (request) :
    return HttpResponse('<h1>hello this is gettraineekbyid </h1>')

def inserttrainee(request):
    context = {}
    context['track'] = track.getalltracks()
    if request.method == 'POST':
        tr_name = request.POST.get('trname')
        tr_mail = request.POST.get('trmail')
        tr_image = request.FILES.get("trimage")
        tr_track_id = request.POST.get('trtrack')
        Trainee.objects.create(
            name=tr_name,
            email=tr_mail,
            image=tr_image,
            trackid_id=tr_track_id  
        )
        return redirect('alltrainee')
    return render(request, 'trainee/insert.html', context)

    



def updatetrainee (request,id) :
    trainee=Trainee.gettraineebyid(id)
    context={'trainee':trainee}
    context['track']=track.getalltracks()
    if request.method == 'POST':
        trainee.name=request.POST.get('trname')
        trainee.email=request.POST.get('trmail')
        trainee.track_id=track.gettrackbyid(request.POST.get('trtrack'))
        if request.FILES.get("trimage"):
            trainee.image = request.FILES.get("trimage")
        trainee.save()
        return redirect('alltrainee')
    return render (request,'trainee/update.html',context)


def deletetrainee (request,id) :
    Trainee.objects.filter(id=id).update(status=False)
    return redirect('alltrainee')