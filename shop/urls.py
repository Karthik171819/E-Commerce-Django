from django.urls import path 
from .import views

# here we are routing the urls whichever we created in templates
urlpatterns= [
    path('',views.home,name='home'), #web name, function _name, additional parameter to avoid confuse
    path('register',views.register,name="register"),
    path('Login',views.login_page,name="login"),
    path('Logout',views.logout_page,name="logout"),
    path('cart',views.cart_page, name="cart"),
    path('fav',views.fav_page, name='fav'),
    path('favviewpage',views.favviewpage, name="favviewpage"),
    path('remove_fav/<str:fid>',views.remove_fav, name="remove_fav"),
    path('remove_cart/<str:cid>',views.remove_cart, name="remove_cart"),
    path('collections',views.collections,name='collections'),
    path('collections/<str:name>',views.collectionsview,name="collections"),
    path('collections/<str:cname>/<str:pname>',views.product_details,name="product_details"),
    path('addtocart',views.add_to_cart,name="addtocart"),
    
]