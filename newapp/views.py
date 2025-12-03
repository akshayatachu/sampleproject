from django.shortcuts import render
from .models import des
def detailes(request):
    l=[]
    if request.method=="POST":
        name=request.POST['name']
        age=request.POST['age']
        n={"name":name,"age":age}
        l.append(n)
    r={'dict':l}
    return render(request,'index.html',r)
    

def person(request):
    if request.method=="POST":
        name=request.POST['name'] 
        age=request.POST['age']
        password=request.POST['password']
        m=des.objects.create(name=name,age=age,password=password)
        m.save()
    return render(request,'p.html')
# Create your views here.




def mypro(request):
    x=des.objects.all()
    r={'l':x}
    return render(request,'h.html',r)

    