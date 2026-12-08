# myshop/urls.py
from django.contrib import admin
from django.urls import path
from myshop import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='admin_login'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.custom_logout_view, name='logout'),
    path('home1/', views.home_view, name='home1'),
    path('home/', views.premium_products, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<str:category>/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cotton_dose/', views.cotton_dose, name='cotton_dose'),
    path('maize_dose/', views.maize_dose, name='maize_dose'),
    path('onion/', views.onion_dose, name='onion_dose'),
    path('wheat/', views.wheat_dose, name='wheat_dose'),
    path('bajara/', views.bajara_dose, name='bajara_dose'),
    path('jawar/', views.jawar_dose, name='jawar_dose'),
    path('toor/', views.toor_dose, name='toor_dose'),
    path("fertilizers/", views.fertilizers_list, name="fertilizers_list"),
    path("pesticides/", views.pesticides_list, name="pesticides_list"),
    path("herbicides/", views.herbicides_list, name="herbicides_list"),
    path("water_soluable/", views.water_soluable_list, name="water_soluable_list"),
    path("supersaver/", views.supersaver_list, name="supersaver_list"),
    path("seeds/", views.seeds_list, name="seeds_list"),
    path("herbicides/", views.herbicides_list, name="herbicides_list"),
    path('contact/', views.contact_view, name='contact_us'),
    path('about/', views.about_us, name='about_us'),
    path('chatbot/', views.agri_chatbot, name='agri_chatbot'),
    path('search/', views.search_results, name='search_results'),
    path('my-account/', views.my_account_view, name='my_account'),
    path('paynow/<str:category>/<int:product_id>/<int:qty>/', views.pay_now, name='pay_now'),
    path('notification/', views.notification_view, name='notification'),
    path("my-orders/", views.my_orders, name="my_orders"),
    path('confirm-order/', views.confirm_order, name='confirm_order'),
    path('bill/<str:category>/<int:product_id>/<int:qty>/', views.bill_view, name='bill'),
    path('Add-cart/', views.cart_view, name='cart_view'),
    path("bill/premiumview/<int:pid>/<int:qty>/my_orders.html", views.premiumview, name="premiumview"),
    path("bill/fertilizer/<int:pid>/<int:qty>/my_orders.html", views.fertilizer, name="fertilizer"),
    path("bill/pesticide/<int:pid>/<int:qty>/my_orders.html", views.pesticides, name="pesticides"),
    path("bill/herbicides/<int:pid>/<int:qty>/my_orders.html", views.herbicides, name="herbicides"),
    path("bill/seeds/<int:pid>/<int:qty>/my_orders.html", views.seeds, name="seeds"),
    path("bill/supersaver/<int:pid>/<int:qty>/my_orders.html", views.supersaver, name="supersaver"),
    path("bill/watersoluable/<int:pid>/<int:qty>/my_orders.html", views.watersoluable, name="watersoluable"),
    path('add-to-cart/<str:category>/<int:product_id>/<int:qty>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<str:category>/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path("profile/", views.profile, name="profile"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("change-password/", views.change_password, name="change_password"),
    path("soil_testing/", views.soil_testing, name="soil_testing"),
    path("api/cart-count/", views.cart_count_api, name="cart_count_api"),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
