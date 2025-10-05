from multiprocessing import context
from django.shortcuts import render
from .models import BannerArea

# Create your views here.
def base(request):
    return render(request,'base.html')
def home(request):
    banner = BannerArea.objects.all()
    context ={
        'banner':banner
    }
    return render(request,'home.html',context)