from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

from .models import Product, Order, OrderItem
from .forms import CheckoutForm


def home(request):
    return render(request, "store/home.html")


def register(request):
    """
    User registration view using Django's built-in UserCreationForm.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Account created successfully. You can now log in."
            )
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "store/register.html", {"form": form})


def product_list(request):
    """
    Show all active products so user can add them to cart.
    """
    products = Product.objects.filter(is_active=True)
    context = {
        "products": products,
    }
    return render(request, "store/product_list.html", context)


def _get_cart(request):
    """
    Helper to get cart from session.
    Cart structure: {"product_id": "quantity_as_string", ...}
    """
    cart = request.session.get("cart", {})
    return cart


def add_to_cart(request, product_id):
    """
    Add a product to the cart (session-based) with quantity support.
    """
    if request.method != "POST":
        return redirect("product_list")

    product = get_object_or_404(Product, id=product_id, is_active=True)

    quantity_str = request.POST.get("quantity", "1")
    try:
        quantity = Decimal(quantity_str)
    except Exception:
        quantity = Decimal("1")

    # basic safety: don't allow zero or negative
    if quantity <= 0:
        quantity = Decimal("1")

    cart = _get_cart(request)
    key = str(product_id)

    existing_qty = Decimal(cart.get(key, "0"))
    new_qty = existing_qty + quantity

    cart[key] = str(new_qty)
    request.session["cart"] = cart

    messages.success(request, f"{product.name} added to cart.")
    return redirect("cart")


def cart_view(request):
    """
    Display cart items and total amount.
    """
    cart = _get_cart(request)
    product_ids = cart.keys()

    products = Product.objects.filter(id__in=product_ids)

    items = []
    total = Decimal("0.00")

    for product in products:
        quantity = Decimal(cart.get(str(product.id), "0"))
        if quantity <= 0:
            continue
        subtotal = product.price * quantity
        total += subtotal
        items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )

    context = {
        "items": items,
        "total": total,
    }
    return render(request, "store/cart.html", context)


def remove_from_cart(request, product_id):
    """
    Remove a product from the cart completely.
    """
    if request.method != "POST":
        return redirect("cart")

    cart = _get_cart(request)
    key = str(product_id)
    if key in cart:
        cart.pop(key)
        request.session["cart"] = cart
        messages.info(request, "Item removed from cart.")

    return redirect("cart")


def checkout(request):
    """
    Checkout page:
    - Shows cart summary
    - Captures address + payment method
    - Creates Order + OrderItems
    - Supports COD or UPI (manual confirmation)
    """
    cart = _get_cart(request)
    if not cart:
        messages.info(request, "Your cart is empty. Please add items before checkout.")
        return redirect("product_list")

    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)

    items = []
    total = Decimal("0.00")

    for product in products:
        quantity = Decimal(cart.get(str(product.id), "0"))
        if quantity <= 0:
            continue
        subtotal = product.price * quantity
        total += subtotal
        items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )

    if not items:
        messages.info(request, "Your cart is empty. Please add items before checkout.")
        return redirect("product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            order = Order.objects.create(
                customer=request.user if request.user.is_authenticated else None,
                full_name=data["full_name"],
                phone=data["phone"],
                address=data["address"],
                city=data["city"],
                pincode=data["pincode"],
                payment_method=data["payment_method"],
                upi_reference=data["upi_reference"],
                total_amount=total,
                # payment_status defaults to "pending"
            )

            # Create OrderItem for each item in cart
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    quantity=item["quantity"],
                    price=item["product"].price,
                )

            # Clear cart
            request.session["cart"] = {}

            messages.success(
                request,
                "Your order has been placed successfully. We will confirm it shortly.",
            )
            return redirect("order_success", order_id=order.id)
    else:
        form = CheckoutForm()

    context = {
        "form": form,
        "items": items,
        "total": total,
    }
    return render(request, "store/checkout.html", context)


def order_success(request, order_id):
    """
    Simple order success / thank-you page.
    """
    order = get_object_or_404(Order, id=order_id)

    return render(request, "store/order_success.html", {"order": order})
