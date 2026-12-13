
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Product
from .forms import RegisterForm

def home(request):

    products = Product.objects.all().order_by('-created_at')

    category = request.GET.get('category')
    search = request.GET.get('search')

    if category:
        products = products.filter(category=category)

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(description__icontains=search)
        )

    return render(request, 'market/home.html', {
        'products': products,
        'selected_category': category,
        'search': search
    })

def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'market/register.html', {
        'form': form
    })


def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
    else:
        form = AuthenticationForm()

    form.fields['username'].label = "Колдонуучунун аты"
    form.fields['password'].label = "Сырсөз"

    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('home')

    return render(request, 'market/login.html', {
        'form': form
    })


def logout_view(request):

    logout(request)
    return redirect('home')


@login_required
def add_product(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        image = request.FILES.get('image')
        price = request.POST.get('price')
        category = request.POST.get('category')
        phone = request.POST.get('phone')
        description = request.POST.get('description')

        if name and image and price and category and phone:

            Product.objects.create(
                seller=request.user,
                name=name,
                image=image,
                price=price,
                category=category,
                phone=phone,
                description=description
            )

            return redirect('home')

    return render(request, 'market/add_product.html')


@login_required
def profile_view(request):

    products = Product.objects.filter(
        seller=request.user
    ).order_by('-created_at')

    product_count = products.count()
    sold_count = products.filter(is_sold=True).count()
    available_count = products.filter(is_sold=False).count()

    return render(request, 'market/profile.html', {
        'products': products,
        'product_count': product_count,
        'sold_count': sold_count,
        'available_count': available_count
    })


@login_required
def edit_product(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id,
        seller=request.user
    )

    if request.method == 'POST':

        name = request.POST.get('name')
        image = request.FILES.get('image')
        price = request.POST.get('price')
        category = request.POST.get('category')
        phone = request.POST.get('phone')
        description = request.POST.get('description')

        if name and price and category and phone:

            product.name = name
            product.price = price
            product.category = category
            product.phone = phone
            product.description = description

            if image:
                product.image = image

            product.save()

            return redirect('profile')

    return render(request, 'market/edit_product.html', {
        'product': product
    })

@login_required
def delete_product(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id,
        seller=request.user
    )

    if request.method == 'POST':
        product.delete()

    return redirect('profile')

@login_required
def mark_sold(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id,
        seller=request.user
    )

    if request.method == 'POST':
        product.is_sold = not product.is_sold
        product.save()

    return redirect('profile')
