from django.http import JsonResponse
from django.shortcuts import render, redirect
from. models import * #importing models from project
from shop.form import CustomUserForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
import json


# Create your views here.
# here we are going to do business logic and functions 
def home(request):
    products=Product.objects.filter(status=0)
    return render(request,"shop/index.html", {"products":products}) #just here to display the trend products in home page

def favviewpage(request):
    if request.user.is_authenticated:
        fav=Favourite.objects.filter(user=request.user)
        return render(request, "shop/fav.html", {"fav":fav})
    else:
        return redirect('login')
    
def remove_fav(request,fid):
    item=Favourite.objects.get(id=fid)
    item.delete()
    return redirect("/favviewpage")
    
        

def fav_page(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.load(request)
            #product_qty=data['product_qty']
            product_id=data['pid']
            product_status=Product.objects.get(id=product_id)
            if product_status:
            #print(request.user.id)
               if Favourite.objects.filter(user=request.user.id, product_id=product_id):
                   return JsonResponse({'status': 'Product Already in Favourite'}, status=500)
               else:
                Favourite.objects.create(user=request.user,product_id=product_id)
                return JsonResponse({'status': 'Product Added to  Favourite'}, status=500)
        else:
          return JsonResponse({'status': 'login to add Favourite'}, status=500)
    else:
     return JsonResponse({'status': 'invalid Access'}, status=500)

#create a add to cart
def add_to_cart(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.load(request)
            product_qty=data['product_qty']
            product_id=data['pid']
            # print(request.user.id)
            product_status=Product.objects.get(id=product_id)
            if product_status:
                if Cart.objects.filter(user=request.user.id,product_id=product_id):
                     return JsonResponse({'status': 'Product Already in Cart'}, status=200)
                else:
                    if product_status.quantity>=product_qty:
                      Cart.objects.create(user=request.user,product_id=product_id, product_qty=product_qty)
                      return JsonResponse({'status': 'Product Added To Cart'}, status=200)
                    else:
                        return JsonResponse({'status': 'Product Stock Not Available'}, status=200)
        else:
          return JsonResponse({'status': 'login to add cart'}, status=200)
    else:
     return JsonResponse({'status': 'invalid Access'}, status=200)
    
    # cart page function
def cart_page(request):
    if request.user.is_authenticated:
        cart=Cart.objects.filter(user=request.user)
        return render(request,"shop/cart.html",{'cart':cart})
    else:
        return redirect("/")
    
def remove_cart(request,cid):
    cartitem=Cart.objects.get(id=cid)
    cartitem.delete()
    return redirect('/cart')
    

# Login function here should be done
def login_page(request):
    if request.user.is_authenticated:
        return redirect("/")
    else:
        if request.method=='POST':
            name=request.POST.get('username') #here username refers to name in input text field
            pwd=request.POST.get('password')
            user=authenticate(request,username=name, password=pwd)
            if user is not None:
                login(request,user)
                messages.success(request,"Logged in Successfully")
                return redirect("/") #home page redirection
            else:
                messages.error(request,"Inavalid User Name or Password")
                return redirect("/Login")
        return render(request,"shop/login.html")

#logout function
def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,"Logged out Successfully")
        return redirect("/")


# register function
def register(request): 
    form=CustomUserForm()
    if request.method=='POST':
        form=CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Registeration success You Can Login Now...!')
            return redirect('/Login')
    return render(request,"shop/register.html",{'form':form})

# for collections
def collections(request):
    category=Category.objects.filter(status=0) #here hidden the show tick box by filtering
    return render(request,"shop/collections.html",{"category":category})

#collectionsview
def collectionsview(request,name):
  if(Category.objects.filter(name=name,status=0)):
      products=Product.objects.filter(category__name=name)
      return render(request,"shop/products/index.html",{"products":products,"category_name":name})
  else:
      messages.warning(request,"NO such category Found")
      return redirect('collections')

#product_details, just here im filtering the particular category products need to be display or else message should display
# here what i did means that just filtering the categories and products
# after that rendering to html page to display
def product_details(request,cname,pname):
    if(Category.objects.filter(name=cname,status=0)):
        if(Product.objects.filter(name=pname,status=0)):
            products=Product.objects.filter(name=pname, status=0).first()
            return render(request,"shop/products/product_details.html",{"products":products})
        else:
            messages.error(request,"No Such Product Found")
            return redirect('collections')
    else:
        messages.error(request,"No Such Category Found")
        return redirect('collections')

    
  





