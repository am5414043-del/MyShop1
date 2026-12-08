from django.contrib import admin
from .models import Contact, Farmer, Fertilizer, Pesticide, Herbicides, Seeds, Water_Soluable, SuperSaver, Premium_View, Cart, Wishlist, OrderHistory, InvoiceCounter

admin.site.register(Contact)
admin.site.register(Farmer)
admin.site.register(Fertilizer)
admin.site.register(Pesticide)
admin.site.register(Herbicides)
admin.site.register(Seeds)
admin.site.register(Water_Soluable)
admin.site.register(SuperSaver)
admin.site.register(Premium_View)
admin.site.register(OrderHistory)
admin.site.register(InvoiceCounter)