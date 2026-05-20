from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CheckoutForm, NewsletterForm, RegisterForm
from .models import Cart, CartItem, Category, Order, OrderItem, Product


def _get_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        if request.session.session_key:
            guest_cart = Cart.objects.filter(session_key=request.session.session_key, user__isnull=True).first()
            if guest_cart and guest_cart != cart:
                for item in guest_cart.items.all():
                    existing = cart.items.filter(product=item.product).first()
                    if existing:
                        existing.quantity += item.quantity
                        existing.save()
                    else:
                        item.cart = cart
                        item.save()
                guest_cart.delete()
        return cart

    if not request.session.session_key:
        request.session.create()
    cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key, user=None)
    return cart


def home(request):
    products = Product.objects.filter(available=True).select_related("category")[:4]
    newsletter_form = NewsletterForm()
    return render(request, "home.html", {"products": products, "newsletter_form": newsletter_form})


def products(request, category_slug=None):
    products_qs = Product.objects.filter(available=True).select_related("category")
    active_category = None
    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug)
        products_qs = products_qs.filter(category=active_category)
    query = request.GET.get("q", "").strip()
    if query:
        products_qs = products_qs.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(benefits__icontains=query)
            | Q(ingredients__icontains=query)
        )
    return render(
        request,
        "products.html",
        {"products": products_qs, "active_category": active_category, "query": query},
    )


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    related_products = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:3]
    return render(request, "product_detail.html", {"product": product, "related_products": related_products})


def search_results(request):
    query = request.GET.get("q", "").strip()
    results = Product.objects.none()
    if query:
        results = Product.objects.filter(available=True).filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
        )
    return render(request, "search_results.html", {"query": query, "results": results})


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart = _get_cart(request)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
    item.save()
    messages.success(request, f"{product.name} added to your cart.")
    return redirect(request.POST.get("next") or "cart")


def cart(request):
    cart_obj = _get_cart(request)
    return render(request, "cart.html", {"cart": cart_obj, "items": cart_obj.items.select_related("product")})


@require_POST
def update_cart(request, item_id):
    cart_obj = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart_obj)
    quantity = max(1, int(request.POST.get("quantity", 1)))
    if quantity > item.product.stock:
        quantity = item.product.stock
        messages.warning(request, "Quantity adjusted to available stock.")
    item.quantity = quantity
    item.save()
    messages.success(request, "Cart updated.")
    return redirect("cart")


@require_POST
def remove_from_cart(request, item_id):
    cart_obj = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart_obj)
    item.delete()
    messages.info(request, "Item removed from cart.")
    return redirect("cart")


def checkout(request):
    cart_obj = _get_cart(request)
    items = list(cart_obj.items.select_related("product"))
    if not items:
        messages.warning(request, "Your cart is empty.")
        return redirect("products")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user if request.user.is_authenticated else None
            order.total_amount = cart_obj.subtotal
            order.save()
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    price=item.product.price,
                    quantity=item.quantity,
                )
            cart_obj.items.all().delete()
            messages.success(request, "Your order has been placed successfully.")
            return redirect("order_success", order_id=order.id)
    else:
        form = CheckoutForm()
    return render(request, "checkout.html", {"form": form, "cart": cart_obj, "items": items})


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "order_success.html", {"order": order})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data["email"]
            user.save()
            login(request, user)
            _get_cart(request)
            messages.success(request, "Welcome to Peedhambaram.")
            return redirect("profile")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                _get_cart(request)
                messages.success(request, "You are now logged in.")
                return redirect("profile")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


@login_required
def profile(request):
    orders = request.user.orders.prefetch_related("items").all()
    return render(request, "profile.html", {"orders": orders})


@require_POST
def subscribe_newsletter(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thank you for joining the Peedhambaram circle.")
    else:
        messages.info(request, "This email is already subscribed or invalid.")
    return redirect(request.POST.get("next") or "home")
