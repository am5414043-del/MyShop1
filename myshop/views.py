from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Q
from django.http import HttpResponseServerError, JsonResponse
from datetime import datetime, timedelta

from .forms import ContactForm, FarmerEditForm, ChangePasswordForm
from .models import (
    Farmer, Premium_View, Fertilizer, Pesticide, Herbicides,
    Seeds, Water_Soluable, SuperSaver, InvoiceCounter,
    OrderHistory, Cart, Wishlist, Contact
)


# ---------- SIGNUP ----------

def signup_view(request):
    alert_message = None

    if request.method == "POST":
        full_name = request.POST.get("full_name")
        username = request.POST.get("username")
        mobile = request.POST.get("mobile")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        address = request.POST.get("address")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode")
        state = request.POST.get("state")

        # Check if username exists
        if Farmer.objects.filter(username=username).exists():
            alert_message = "Username is not available!"
            return render(request, "signup.html", {"alert_message": alert_message, **request.POST.dict()})

        # Check password match
        if password != confirm_password:
            alert_message = "Passwords do not match!"
            return render(request, "signup.html", {"alert_message": alert_message, **request.POST.dict()})

        # Save hashed password
        hashed_pwd = make_password(password)
        Farmer.objects.create(
            full_name=full_name,
            username=username,
            mobile=mobile,
            email=email,
            password=hashed_pwd,
            address=address,
            city=city,
            pincode=pincode,
            state=state
        )

        # ✅ Redirect to login page after successful signup
        return redirect("login")  

    return render(request, "signup.html")



# ---------- LOGIN ----------

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = Farmer.objects.get(username=username)
            if check_password(password, user.password):
                request.session['user_id'] = user.id  # optional
                messages.success(request, "Login successful!")
                return redirect('home1')
            else:
                messages.error(request, "Invalid username or password")
        except Farmer.DoesNotExist:
            messages.error(request, "Invalid username or password")

        return render(request, 'admin_login.html')

    return render(request, 'admin_login.html')


# ---------- ACCOUNT PAGE ----------
def my_account_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        messages.error(request, "Please login first.")
        return redirect('login')

    user = Farmer.objects.get(id=user_id)
    return render(request, 'my_account.html', {"user": user})



# ---------- OTHER VIEWS ----------
def home_view(request):
    return render(request, 'home1.html')



def about_us(request):
    return render(request, 'about_us.html')


def agri_chatbot(request):
    return render(request, 'chatbot2.html')


def custom_logout_view(request):
    logout(request)
    return redirect('admin_login')


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact_success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


def cotton_dose(request):
    return render(request, 'cottong.html', {
        'main_heading': 'Cotton CropCare Guide ',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 25kg + DAP 50kg + MOP 25kg + Zinc 10kg(for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Indofil Pixomaxxima /Godrej Hitweed max (50ml per pump).',
        

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Mono 30ml+ Lancergold 15g + Cotton Special- 30ml (per 15 ltr pump).',

        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 25kg + 10:26:26 50kg + Magneshium Sulphate 25kg(for 1 acre area)',

        'subheading5': 'Pesticides Second Dose',
        'content5': '👉 Spray Confider-Super 10ml + Saffer 15g + Merger 10g + Krubhko NPK -30ml(per 15ltr pump).',
        
        'subheading6': 'Fertilizer Extra Dose If needed',
        'content6': '👉 SSP 50kg + Ammonium Sulphate 50kg(for 1 acre area)',
    })

def maize_dose(request):
    return render(request, 'cottong.html', {
         'main_heading': 'Maize CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 25kg + SSP 100kg + MOP 25kg (for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Laudis/ Rozzer 700ml(In 700ml 10pump).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Delegate 10ml+ Z-78 10g + Nano Urea 30ml (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 45kg + Zinc 10kg (for 1 acre area)',

        'subheading5': 'Pesticides Second Dose',
        'content5': '👉 Spray Profex-Super 10ml + Nano DAP 30ml + M-45 10g(per 15ltr pump).',
    })
    
def onion_dose(request):
    return render(request, 'cottong.html', {
         'main_heading': 'Onion CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 25kg + SSP 100kg + 8:21:21 40kg (for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Oxygold 15ml + Society 10ml + Zinc 10g(per 15ltr pump).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Canon 20ml + Sprint 10g + Onion Special 30ml + 19:19:19 15gm (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 20kg + 12:32:16 50kg + 9:24:24 40kg (for 1 acre area)',

        'subheading5': 'Herbicide Second Dose',
        'content5': '👉 Spray Oxygold 15ml + Society 10g + Zinc 10g(per 15ltr pump).',
        
        'subheading6': 'Pesticides Second Dose',
        'content6': '👉 Spray Karate 15ml + M-45 12g + Krubhco 30ml + 00:52:34 15gm(per 15ltr pump).',
        
        'subheading7': 'Fertilizer Third Dose',
        'content7': '👉 SSP 50kg + Amonium Sulphate 50kg(for 1 acre area)',
        
        'subheading8': 'Pesticides Third Dose',
        'content8': '👉 Spray Ulala 10ml + Matco 10g + Onion Special 30ml + 12:61:00 15gm (per 15ltr pump).',
    })
    
def wheat_dose(request):
    return render(request, 'cottong.html', {
         'main_heading': 'Wheat CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 45kg + DAP 50kg + SSP 50kg + MOP 20kg(for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Lucifer/Sandesh 15ml(In 700ml 10pump).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Regent 20ml+ Matco 10g + Nano Urea 30ml (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 45kg + Zinc 10kg (for 1 acre area)',  
    })
    
def bajara_dose(request):
    return render(request, 'cottong.html', {
         'main_heading': 'Bajara CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 25kg + SSP 50kg + MOP 15kg(for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Ultrazine 50%(In 500gm , 10pumps).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Mass Plus 20ml+ Polozap 15ml + Nano DAP 30ml (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 45kg + Zinc 10kg (for 1 acre area)',  
    })
    
def jawar_dose(request):
    return render(request, 'cottong.html', {
        'main_heading': 'Jawar CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 25kg + SSP 50kg + MOP 15kg(for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Ultrazine 50%(In 500gm , 10pumps).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Mass Plus 20ml+ Polozap 15ml + Nano DAP 30ml (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 45kg + Zinc 10kg (for 1 acre area)',  
    })
    
def toor_dose(request):
    return render(request, 'cottong.html', {
         'main_heading': 'Toor CropCare Guide',
        
        'subheading1': 'Fertilizer First Dose',
        'content1': '👉 Urea 10kg + SSP 50kg + MOP 15kg(for 1 acre area)',

        'subheading2': 'Herbicide Dose',
        'content2': '👉 Apply Imazipythor 10% sl (50ml per pump).',

        'subheading3': 'Pesticides First Dose',
        'content3': '👉 Spray Profex Super 15ml+ Avtar 10g + Nano DAP 30ml (per 15ltr pump).',
        
        'subheading4': 'Fertilizer Second Dose',
        'content4': '👉 Urea 15kg + Zinc 10kg +MOP 10kg(for 1 acre area)',  
        
        'subheading5': 'Pesticides Second Dose',
        'content5': '👉 Spray Simodis 15ml + merger 10g + profex Super 10ml + Krubhco 30ml(per 15ltr pump).',  
    })
    



def fertilizers_list(request):
    products = Fertilizer.objects.all()
    return render(request, "products.html", {"products": products, "category": "Fertilizers"})

def pesticides_list(request):
    products = Pesticide.objects.all()
    return render(request, "products.html", {"products": products, "category": "Pesticides"})

def water_soluable_list(request):
    products = Water_Soluable.objects.all()
    return render(request, "products.html", {"products": products, "category": "WaterSoluable"})

def supersaver_list(request):
    products = SuperSaver.objects.all()
    return render(request, "products.html", {"products": products, "category": "SuperSaver"})

def herbicides_list(request):
    products = Herbicides.objects.all()
    return render(request, "products.html", {"products": products, "category": "herbicides"})


def seeds_list(request):
    products =Seeds.objects.all()
    return render(request, "products.html", {"products": products, "category": "seeds"})
    
    
def premium_products(request):
    products = Premium_View.objects.filter(
        category__in=["premiumview"]
    )
    return render(
        request,
        "home.html",
        {
            "products": products,
            "category": "premium_product"
        }
    )
    

def notification_view(request):
    return render(request, "notification.html")


def my_orders(request):
    user_id = request.session.get('user_id')
    if not user_id:
        messages.error(request, "Please login to view your orders.")
        return redirect('login')
    
    orders = OrderHistory.objects.filter(farmer_id=user_id).order_by('-order_date')
    return render(request, "my_orders.html", {"orders": orders})

def confirm_order(request):
    if request.method == "POST":
        user_id = request.session.get('user_id')
        if not user_id:
            messages.error(request, "Please login to place an order.")
            return redirect('login')
        
        category = request.POST.get('category')
        product_id = request.POST.get('product_id')
        qty = int(request.POST.get('qty', 1))
        payment_method = request.POST.get('payment_method', 'Cash on Delivery')
        
        model_map = {
            'fertilizer': Fertilizer,
            'pesticide': Pesticide,
            'herbicides': Herbicides,
            'seeds': Seeds,
            'watersoluable': Water_Soluable,
            'supersaver': SuperSaver,
            'premiumview': Premium_View,
        }
        model = model_map.get(category.lower())
        if not model:
            messages.error(request, "Invalid category")
            return redirect('home')
            
        product = get_object_or_404(model, id=product_id)
        
        farmer = get_object_or_404(Farmer, id=user_id)
        invoice_number = InvoiceCounter.get_next_invoice_number()
        total_amount = product.discounted_price * qty
        
        OrderHistory.objects.create(
            farmer=farmer,
            product_type=category,
            product_id=product_id,
            product_name=product.name,
            quantity=qty,
            total_amount=total_amount,
            invoice_number=f"INV-{invoice_number}",
            payment_method=payment_method,
            status='Pending'
        )
        
        messages.success(request, f"Order for {product.name} placed successfully!")
        if payment_method == 'Cash on Delivery':
            return redirect('bill', category=category, product_id=product_id, qty=qty)
        return redirect('my_orders')
    return redirect('home1')

from django.db.models import Q

def search_results(request):
    query = request.GET.get('query', '').strip()
    results = []

    if query:
        models_map = {
            'fertilizer': Fertilizer,
            'pesticide': Pesticide,
            'herbicides': Herbicides,
            'seeds': Seeds,
            'watersoluable': Water_Soluable,
            'supersaver': SuperSaver,
            'premiumview': Premium_View
        }
        for category, model in models_map.items():
            # Basic fuzzy search: splitting the query and searching each word
            query_parts = query.split()
            q_objects = Q()
            for part in query_parts:
                q_objects |= Q(name__icontains=part)
            
            products = model.objects.filter(q_objects).distinct()
            for product in products:
                results.append({'product': product, 'category': category})

    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'search_results.html', context)




from datetime import datetime, timedelta
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseServerError
from .models import Fertilizer, Pesticide, Herbicides, Seeds, Water_Soluable, SuperSaver, Premium_View, InvoiceCounter , Farmer

def product_list(request):
    fertilizers = Fertilizer.objects.all()
    pesticides = Pesticide.objects.all()
    herbicides = Herbicides.objects.all()
    seeds = Seeds.objects.all()
    watersolubles = Water_Soluable.objects.all()
    supersavers = SuperSaver.objects.all()
    premiumviews = Premium_View.objects.all()

    products = list(fertilizers) + list(pesticides) + list(herbicides) + list(seeds) + list(watersolubles) + list(supersavers) + list(premiumviews)

    return render(request, 'products.html', {'page_title': 'Our Products', 'products': products})


from datetime import datetime, timedelta
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseServerError
from .models import Fertilizer, Pesticide, Herbicides, Seeds, Water_Soluable, SuperSaver, Premium_View, InvoiceCounter, Farmer

def bill_view(request, category, product_id, qty):
    print(f"bill_view called with product_id: {product_id}, qty: {qty}, category: {category}")
    
    model_map = {
        'fertilizer': Fertilizer,
        'pesticide': Pesticide,
        'herbicides': Herbicides,
        'seeds': Seeds,
        'watersoluable': Water_Soluable,
        'supersaver': SuperSaver,
        'premiumview': Premium_View,
    }

    model = model_map.get(category.lower())
    if not model:
        print(f"Invalid category: {category}")
        return render(request, 'error.html', {'message': f'Invalid category: {category}'}, status=404)

    try:
        product = get_object_or_404(model, id=product_id)
        print(f"Found product: {product.name}")
    except Exception as e:
        print(f"Error querying {model.__name__}: {e}")
        return render(request, 'error.html', {'message': 'Product not found'}, status=404)

    try:
        quantity = int(qty)
        if quantity <= 0:
            return render(request, 'error.html', {'message': 'Invalid quantity'}, status=400)
        total_amount = product.discounted_price * quantity
    except ValueError as e:
        return render(request, 'error.html', {'message': 'Invalid quantity format'}, status=400)

    # Try to find existing order to get the correct invoice number
    user_id = request.session.get('user_id')
    invoice_number = "N/A"
    if user_id:
        last_order = OrderHistory.objects.filter(
            farmer_id=user_id, 
            product_id=product_id, 
            product_type=category
        ).order_by('-order_date').first()
        if last_order:
            invoice_number = last_order.invoice_number
        else:
            # Fallback if no order found
            counter, _ = InvoiceCounter.objects.get_or_create(pk=1)
            invoice_number = f"INV-{counter.latest_invoice_number}"
    else:
        invoice_number = "GUEST-INV"

    # Fetch logged-in user if available
    farmer = None
    if user_id:
        try:
            farmer = Farmer.objects.get(id=user_id)
        except Farmer.DoesNotExist:
            pass

    farmer_data = {
        'full_name': 'Unknown Client',
        'mobile': 'Not provided',
        'address': 'Not provided',
        'city': 'Not provided',
        'pincode': 'Not provided',
        'state': 'Not provided',
    }

    if farmer:
        farmer_data = {
            'full_name': farmer.full_name,
            'mobile': farmer.mobile,
            'address': farmer.address,
            'city': farmer.city,
            'pincode': farmer.pincode,
            'state': farmer.state,
        }

    context = {
        'product': product,
        'quantity': quantity,
        'total_amount': total_amount,
        'current_date': datetime.now().strftime('%m/%d/%Y'),
        'due_date': (datetime.now() + timedelta(days=7)).strftime('%m/%d/%Y'),
        'invoice_number': invoice_number,
        'farmer': farmer_data,
        'category': category,
    }

    return render(request, 'bill.html', context)

def product_detail(request, category, product_id):
    model_map = {
        'fertilizer': Fertilizer,
        'pesticide': Pesticide,
        'herbicides': Herbicides,
        'seeds': Seeds,
        'watersoluable': Water_Soluable,
        'supersaver': SuperSaver,
        'premiumview': Premium_View  # Use premiumview
    }
    model = model_map.get(category.lower())
    if not model:
        print(f"Invalid category: {category}")
        return render(request, '404.html', {'message': f'Invalid category: {category}'}, status=404)
    product = get_object_or_404(model, id=product_id)
    return render(request, 'product_detail.html', {'product': product, 'page_title': product.name})

def pay_now(request, category, product_id, qty):
    model_map = {
        'fertilizer': Fertilizer,
        'pesticide': Pesticide,
        'herbicides': Herbicides,
        'seeds': Seeds,
        'watersoluable': Water_Soluable,
        'supersaver': SuperSaver,
        'premiumview': Premium_View  # Use premiumview
    }
    model = model_map.get(category.lower())
    if not model:
        print(f"Invalid category in pay_now: {category}")
        return render(request, '404.html', {'message': f'Invalid category: {category}'}, status=404)
    product = get_object_or_404(model, id=product_id)
    
    total = int(qty) * product.discounted_price

    context = {
        "product": product,
        "qty": qty,
        "total": total,
        "category": category,
        "product_id": product_id,
    }

    return render(request, "paynow.html", context)

def premiumview(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def fertilizer(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def pesticides(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def herbicides(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def seeds(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def supersaver(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

def watersoluable(request, pid, qty):
    context = {
        "pid": pid,
        "qty": qty,
    }
    return render(request, "my_orders.html", context)

from django.shortcuts import redirect, render
from django.contrib import messages
from .models import Fertilizer, Pesticide, Herbicides, Seeds, Water_Soluable, SuperSaver, Premium_View  # Sab import karo

MODEL_MAP = {
    'fertilizer': Fertilizer,
    'pesticide': Pesticide,
    'herbicides': Herbicides,
    'seeds': Seeds,
    'watersoluable': Water_Soluable,
    'supersaver': SuperSaver,
    'premiumview': Premium_View,
}

def add_to_cart(request, category, product_id, qty):
    user_id = request.session.get('user_id')
    if not user_id:
        # For AJAX, return JSON; for normal requests, redirect to login
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest' or 'fetch' in request.headers.get('Accept', ''):
            return JsonResponse({'success': False, 'redirect': '/login/'}, status=401)
        messages.warning(request, "Please login to add products to your cart.")
        return redirect('login')
    
    farmer = get_object_or_404(Farmer, id=user_id)
    category = category.lower()  # Force lowercase
    
    # Ensure qty is int
    try:
        qty = int(qty)
    except (ValueError, TypeError):
        qty = 1

    cart_item, created = Cart.objects.get_or_create(
        farmer=farmer,
        product_type=category,
        product_id=product_id,
        defaults={'quantity': qty}
    )
    
    if not created:
        cart_item.quantity += qty
        cart_item.save()
    
    # Calculate new total cart count
    cart_count = 0
    for item in Cart.objects.filter(farmer=farmer):
        cart_count += item.quantity
    
    # If called via fetch/AJAX, return JSON
    accept_header = request.headers.get('Accept', '')
    is_ajax = (request.headers.get('X-Requested-With') == 'XMLHttpRequest' or 
               'application/json' in accept_header)
    if is_ajax:
        return JsonResponse({'success': True, 'cart_count': cart_count})
    
    messages.success(request, 'Product added to cart!')
    return redirect('cart_view')

def cart_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        messages.warning(request, "Please login to view your cart.")
        return redirect('login')
    
    cart_items_db = Cart.objects.filter(farmer_id=user_id)
    cart_items = []
    
    for item in cart_items_db:
        category = item.product_type.lower()
        pid = item.product_id
        
        model = MODEL_MAP.get(category)
        if model:
            try:
                product = model.objects.get(id=pid)
                # Map 'quantity' from database to 'qty' for template compatibility if needed, 
                # or just pass the item object.
                cart_items.append({'product': product, 'item': item})
            except model.DoesNotExist:
                # If product no longer exists, remove it from cart
                item.delete()
        else:
            # Invalid category in database, remove it
            item.delete()
            
    context = {'cart_items': cart_items}
    return render(request, 'cart.html', context)

def remove_from_cart(request, category, product_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    Cart.objects.filter(
        farmer_id=user_id,
        product_type=category.lower(),
        product_id=product_id
    ).delete()
    
    messages.success(request, 'Product removed from cart.')
    return redirect('cart_view')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from .models import Farmer
from .forms import FarmerEditForm, ChangePasswordForm

def profile(request):
    farmer = get_object_or_404(Farmer, id=request.session.get("user_id"))  # session se le
    return render(request, "profile.html", {"user": farmer})


def edit_profile(request):
    farmer = get_object_or_404(Farmer, id=request.session.get("user_id"))
    if request.method == "POST":
        form = FarmerEditForm(request.POST, instance=farmer)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully ✅")
            return redirect("my_account")
    else:
        form = FarmerEditForm(instance=farmer)
    return render(request, "edit_profile.html", {"form": form, "user": farmer})


def change_password(request):
    farmer = get_object_or_404(Farmer, id=request.session.get("user_id"))
    if request.method == "POST":
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            old = form.cleaned_data["old_password"]
            new = form.cleaned_data["new_password"]
            confirm = form.cleaned_data["confirm_password"]

            if not check_password(old, farmer.password):
                messages.error(request, "❌ Old password is incorrect")
            elif new != confirm:
                messages.error(request, "❌ New passwords do not match")
            else:
                farmer.password = make_password(new)
                farmer.save()
                messages.success(request, "✅ Password changed successfully")
                return redirect("my_account")
    else:
        form = ChangePasswordForm()
    return render(request, "change_password.html", {"form": form})

def soil_testing(request):
    return render(request, "soil_testing.html")

def cart_count_processor(request):
    user_id = request.session.get('user_id')
    cart_count = 0
    if user_id:
        cart_items = Cart.objects.filter(farmer_id=user_id)
        for item in cart_items:
            cart_count += item.quantity
    return {'cart_count': cart_count}

def user_context_processor(request):
    user_id = request.session.get('user_id')
    if user_id:
        try:
            farmer = Farmer.objects.get(id=user_id)
            return {'farmer': farmer, 'user': farmer}
        except Farmer.DoesNotExist:
            pass
    return {}

def cart_count_api(request):
    """Returns current cart item count as JSON for live badge updates."""
    user_id = request.session.get('user_id')
    cart_count = 0
    if user_id:
        cart_items = Cart.objects.filter(farmer_id=user_id)
        for item in cart_items:
            cart_count += item.quantity
    return JsonResponse({'cart_count': cart_count})
