from django.shortcuts import render
from .models import articlss


# Create your views here.

def blogdetail(request):
    articls=articls.objects.all()
    return render(request,'blogdetail.html',{'articlss':articlss})
def blog(request):
     return render(request,'blog.html')
