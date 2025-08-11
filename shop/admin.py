from django.contrib import admin
from .models import *

# Register your models here.
'''class CategoryAdmin(admin.ModelAdmin): #creating seperate class and list
    list_display =('name', 'image', 'description') #to display the category properties in admin pannel
    admin.site.register(Category,CategoryAdmin) #passing the created parameter doing override'''

admin.site.register(Category)
admin.site.register(Product)