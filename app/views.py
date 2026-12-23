from django.shortcuts import render
from app.forms import *
from django.core.mail import send_mail
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.http import HttpResponse
# Create your views here.
def home(request):

    if request.session.get('username'):
        user=request.session.get('username')
        return render(request,'home.html',context={'username':user})
    return render(request,'home.html')


def registration(request):
    EUMFO = UserForm()
    EPMFO = ProfileForm()

    d = {'EUMFO': EUMFO, 'EPMFO': EPMFO}

    if request.method == 'POST' and request.FILES:
        NMUMFDO = UserForm(request.POST)
        NMPMFDO = ProfileForm(request.POST, request.FILES)

        if NMUMFDO.is_valid() and NMPMFDO.is_valid():

            MUFDO = NMUMFDO.save(commit=False)
            pw = NMUMFDO.cleaned_data['password']
            MUFDO.set_password(pw)
            MUFDO.save()

            MPFDO = NMPMFDO.save(commit=False)
            MPFDO.username = MUFDO
            MPFDO.save()


            send_mail('Registration',
                                  'Ur registration is Successfull',
                                  'balu1435reddy@gmail.com',
                                  [MUFDO.email],
                                  fail_silently=False)

            return HttpResponse('registration is successful')

        else:
            return HttpResponse('invalid data')

        

    return render(request, 'registration.html', d)


def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(username=username,password=password)
        if user and user.is_active:
            login(request,user)
            request.session['username']=username
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('not a active User')
    return render(request,'login.html')

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))




@login_required
def profile(request):
    username=request.session['username']
    user=User.objects.get(username=username)
    profile=Profile.objects.get(user=user)
    return render(request,'profile.html',context={'profile':profile,'user':user})


@login_required
def change_password(request):
    username=request.session['username']
    user=User.objects.get(username=username)
    if request.method=='POST':
        password=request.POST['password']
        user.set_password(password)
        user.save()
        
    return render(request,'change_password.html')