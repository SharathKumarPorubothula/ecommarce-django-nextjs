from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from django.db import transaction
import json
from .models import User, Product, Cart, Order, OrderItem
from decimal import Decimal

@csrf_exempt
def products(request):
    if request.method == 'GET':
        products = Product.objects.all()
        data = []
        for product in products:
            data.append({
                'id': product.id,
                'name': product.name,
                'price': float(product.price),
                'category': product.category,
                'image': product.image,
                'description': product.description,
                'stock': product.stock
            })
        return JsonResponse(data, safe=False)

@csrf_exempt
def register(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        
        if User.objects.filter(email=email).exists():
            return JsonResponse({'error': 'Email already exists'}, status=400)
        
        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=name,
            password=password
        )
        
        return JsonResponse({'message': 'User registered successfully'})

@csrf_exempt
def login(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email = data.get('email')
        password = data.get('password')
        
        try:
            user = User.objects.get(email=email)
            if user.check_password(password):
                return JsonResponse({'message': 'login'})
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=401)
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

# Cart Management
@csrf_exempt
def cart_add(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email = data.get('email')
        product_id = data.get('product_id')
        quantity = data.get('quantity', 1)
        
        try:
            user = User.objects.get(email=email)
            product = Product.objects.get(id=product_id)
            
            cart_item, created = Cart.objects.get_or_create(
                user=user,
                product=product,
                defaults={'quantity': quantity}
            )
            
            if not created:
                cart_item.quantity += quantity
                cart_item.save()
            
            return JsonResponse({
                'message': 'Item added to cart',
                'cart_item_id': cart_item.id
            })
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Product.DoesNotExist:
            return JsonResponse({'error': 'Product not found'}, status=404)

@csrf_exempt
def cart_view(request):
    if request.method == 'GET':
        email = request.GET.get('email')
        
        try:
            user = User.objects.get(email=email)
            cart_items = Cart.objects.filter(user=user).select_related('product')
            
            data = []
            total = Decimal('0.00')
            
            for item in cart_items:
                item_total = item.product.price * item.quantity
                total += item_total
                
                data.append({
                    'id': item.id,
                    'product_id': item.product.id,
                    'name': item.product.name,
                    'price': float(item.product.price),
                    'category': item.product.category,
                    'image': item.product.image,
                    'quantity': item.quantity,
                    'total': float(item_total)
                })
            
            return JsonResponse({
                'items': data,
                'total': float(total)
            })
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

@csrf_exempt
def cart_update(request):
    if request.method == 'PUT':
        data = json.loads(request.body)
        email = data.get('email')
        cart_item_id = data.get('cart_item_id')
        quantity = data.get('quantity')
        
        try:
            user = User.objects.get(email=email)
            cart_item = Cart.objects.get(id=cart_item_id, user=user)
            
            if quantity <= 0:
                cart_item.delete()
                return JsonResponse({'message': 'Item removed from cart'})
            else:
                cart_item.quantity = quantity
                cart_item.save()
                return JsonResponse({'message': 'Cart updated'})
                
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Cart.DoesNotExist:
            return JsonResponse({'error': 'Cart item not found'}, status=404)

@csrf_exempt
def cart_remove(request):
    if request.method == 'DELETE':
        data = json.loads(request.body)
        email = data.get('email')
        cart_item_id = data.get('cart_item_id')
        
        try:
            user = User.objects.get(email=email)
            cart_item = Cart.objects.get(id=cart_item_id, user=user)
            cart_item.delete()
            
            return JsonResponse({'message': 'Item removed from cart'})
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Cart.DoesNotExist:
            return JsonResponse({'error': 'Cart item not found'}, status=404)

@csrf_exempt
def cart_clear(request):
    if request.method == 'DELETE':
        data = json.loads(request.body)
        email = data.get('email')
        
        try:
            user = User.objects.get(email=email)
            Cart.objects.filter(user=user).delete()
            
            return JsonResponse({'message': 'Cart cleared'})
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

# Order Management
@csrf_exempt
def create_order(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email = data.get('email')
        items = data.get('items', [])
        shipping_address = data.get('shipping_address')
        billing_address = data.get('billing_address')
        phone_number = data.get('phone_number')
        payment_method = data.get('payment_method', 'card')
        
        try:
            user = User.objects.get(email=email)
            
            with transaction.atomic():
                # Calculate totals
                subtotal = Decimal('0.00')
                for item in items:
                    product = Product.objects.get(id=item['product_id'])
                    subtotal += product.price * item['quantity']
                
                tax_amount = subtotal * Decimal('0.18')  # 18% GST
                shipping_cost = Decimal('0.00')  # Free shipping
                total_amount = subtotal + tax_amount + shipping_cost
                
                # Create order
                order = Order.objects.create(
                    user=user,
                    shipping_address=shipping_address,
                    billing_address=billing_address,
                    phone_number=phone_number,
                    payment_method=payment_method,
                    subtotal=subtotal,
                    tax_amount=tax_amount,
                    shipping_cost=shipping_cost,
                    total_amount=total_amount
                )
                
                # Create order items
                for item in items:
                    product = Product.objects.get(id=item['product_id'])
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=product.name,
                        product_price=product.price,
                        quantity=item['quantity']
                    )
                
                # Clear user's cart
                Cart.objects.filter(user=user).delete()
                
                return JsonResponse({
                    'message': 'Order created successfully',
                    'order_number': order.order_number,
                    'order_id': order.id,
                    'total_amount': float(total_amount)
                })
                
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Product.DoesNotExist:
            return JsonResponse({'error': 'Product not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def order_history(request):
    if request.method == 'GET':
        email = request.GET.get('email')
        
        try:
            user = User.objects.get(email=email)
            orders = Order.objects.filter(user=user).order_by('-created_at')
            
            data = []
            for order in orders:
                order_data = {
                    'id': order.id,
                    'order_number': order.order_number,
                    'status': order.status,
                    'payment_status': order.payment_status,
                    'total_amount': float(order.total_amount),
                    'created_at': order.created_at.isoformat(),
                    'items': []
                }
                
                for item in order.items.all():
                    order_data['items'].append({
                        'product_name': item.product_name,
                        'product_price': float(item.product_price),
                        'quantity': item.quantity,
                        'total_price': float(item.total_price)
                    })
                
                data.append(order_data)
            
            return JsonResponse({'orders': data})
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

@csrf_exempt
def order_detail(request, order_id):
    if request.method == 'GET':
        email = request.GET.get('email')
        
        try:
            user = User.objects.get(email=email)
            order = Order.objects.get(id=order_id, user=user)
            
            data = {
                'id': order.id,
                'order_number': order.order_number,
                'status': order.status,
                'payment_status': order.payment_status,
                'payment_method': order.payment_method,
                'shipping_address': order.shipping_address,
                'billing_address': order.billing_address,
                'phone_number': order.phone_number,
                'subtotal': float(order.subtotal),
                'tax_amount': float(order.tax_amount),
                'shipping_cost': float(order.shipping_cost),
                'total_amount': float(order.total_amount),
                'created_at': order.created_at.isoformat(),
                'updated_at': order.updated_at.isoformat(),
                'items': []
            }
            
            for item in order.items.all():
                data['items'].append({
                    'product_name': item.product_name,
                    'product_price': float(item.product_price),
                    'quantity': item.quantity,
                    'total_price': float(item.total_price)
                })
            
            return JsonResponse(data)
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Order.DoesNotExist:
            return JsonResponse({'error': 'Order not found'}, status=404)
    

