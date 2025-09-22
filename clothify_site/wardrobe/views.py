from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm


from .models import Product

# Create your views here.


def home(request):
    return render(request, 'wardrobe/home.html')  # app folder ka naam bhi include karo




def about(request):
    return render(request, 'wardrobe/about.html')



def contact(request):
    return render(request, 'wardrobe/contact.html')


   

def product_list(request):
    products = Product.objects.all()
    return render(request, 'wardrobe/product_list.html', {'products': products})

from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'wardrobe/contact.html', {'form': ContactForm(), 'success': True})
    else:
        form = ContactForm()
    return render(request, 'wardrobe/contact.html', {'form': form})

def register(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('wardrobe:login')
    else:
        form=UserCreationForm()
    return render(request,'wardrobe/register.html',{'form':form})

def cust_logout(request):
    logout(request)
    return redirect('wardrobe:login')