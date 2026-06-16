from django.shortcuts import render,redirect
from.models import*
from onroadfuelapi.models import*


# Create your views here.
def admin(request):
    count = tb_user_register.objects.count()
    count1 = tb_fuel_register.objects.count()
    return render(request,'admin.html',{"count":count,"count1":count1})

def add_price(request):
    if request.method=='POST':
        diesel=request.POST.get('diesel')
        petrol=request.POST.get('petrol')
        data=tb_add_prdct(dieselprice=diesel,petrolprice=petrol).save()
        return render(request,'add_price.html')
    else:
        return render(request,'add_price.html')

def price_table(request):
    data=tb_add_prdct.objects.all()
    return render(request,'price_table.html',{"data":data})


def edit_prdct(request,id):
    data=tb_add_prdct.objects.filter(id=id)
    if request.method=='POST':
        diesel=request.POST.get('diesel')
        petrol=request.POST.get('petrol')
        tb_add_prdct.objects.filter(id=id).update(dieselprice=diesel,petrolprice=petrol)
        return redirect('price_table')
    return render(request,'edit_prdct.html',{'data':data})

def delete(request,id):
    tb_add_prdct.objects.filter(id=id).delete()
    return redirect('price_table')

def view_user(request):
    data=tb_user_register.objects.all()
    return render(request,'view_user.html',{"data":data})


def view_fuel_station(request):
    data=tb_fuel_register.objects.all()
    return render(request,'view_fuel_station.html',{"data":data})


def login(request):
    if request.method == "POST":
        uname = request.POST['uname']
        pswd = request.POST['pswd']
        var = tb_admin_register.objects.all().filter(
            uname=uname, pswd=pswd)
        
        if var:
            for x in var:
                request.session['id'] = x.id
            return redirect('admin')
        else:
            return render(request, 'login.html',{'msg':'sorry invalid'})
    else:
        return render(request, 'login.html')
    
   
def logout(request):
    if request.session.has_key('id'):
        del request.session['id']
        logout(request)
    return render(request,'login.html')
   