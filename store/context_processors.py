from .models import Cart, Category


def cart_summary(request):
    count = 0
    cart = None
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
    elif request.session.session_key:
        cart = Cart.objects.filter(session_key=request.session.session_key).first()
    if cart:
        count = cart.total_items
    return {"cart_item_count": count}


def category_links(request):
    return {"nav_categories": Category.objects.all()}
