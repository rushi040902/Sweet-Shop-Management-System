from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Sweet, Order, Payment
from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.response import Response
from django.db.models import Q
from .serializers import SweetSerializer
import requests
import uuid
import json

class SweetViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing sweets.
    - List/Retrieve: All authenticated users
    - Create/Update/Delete: Admin only
    """
    queryset = Sweet.objects.all()
    serializer_class = SweetSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        """Admin only for create, update, delete"""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [IsAuthenticated()]

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def search(self, request):
        """Search sweets by name, category, or price range"""
        query = request.query_params.get('q', '')
        category = request.query_params.get('category', '')
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')

        queryset = self.get_queryset()

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) | Q(category__icontains=query)
            )

        if category:
            queryset = queryset.filter(category__icontains=category)

        if min_price:
            try:
                queryset = queryset.filter(price__gte=float(min_price))
            except ValueError:
                pass

        if max_price:
            try:
                queryset = queryset.filter(price__lte=float(max_price))
            except ValueError:
                pass

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def purchase(self, request, pk=None):
        """Purchase a sweet, decreasing quantity"""
        sweet = self.get_object()
        quantity = request.data.get('quantity', 1)

        try:
            quantity = int(quantity)
            if quantity <= 0:
                return Response(
                    {'error': 'Quantity must be positive'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except (ValueError, TypeError):
            return Response(
                {'error': 'Invalid quantity'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if sweet.quantity < quantity:
            return Response(
                {'error': f'Only {sweet.quantity} items available'},
                status=status.HTTP_400_BAD_REQUEST
            )

        sweet.quantity -= quantity
        sweet.save()

        serializer = self.get_serializer(sweet)
        return Response({
            'message': f'Successfully purchased {quantity} {sweet.name}(s)',
            'sweet': serializer.data
        })

    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def restock(self, request, pk=None):
        """Restock a sweet, increasing quantity (Admin only)"""
        sweet = self.get_object()
        quantity = request.data.get('quantity', 0)

        try:
            quantity = int(quantity)
            if quantity <= 0:
                return Response(
                    {'error': 'Quantity must be positive'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except (ValueError, TypeError):
            return Response(
                {'error': 'Invalid quantity'},
                status=status.HTTP_400_BAD_REQUEST
            )

        sweet.quantity += quantity
        sweet.save()

        serializer = self.get_serializer(sweet)
        return Response({
            'message': f'Successfully restocked {quantity} {sweet.name}(s)',
            'sweet': serializer.data
                })

def sweets_page(request):
    sweets = Sweet.objects.all()
    cart = request.session.get('cart', {})
    cart_count = sum(cart.values())
    
    # Calculate total amount
    total_amount = 0
    for sweet_id, qty in cart.items():
        try:
            sweet = Sweet.objects.get(id=sweet_id)
            total_amount += sweet.price * qty
        except Sweet.DoesNotExist:
            pass
    
    return render(request, 'sweets.html', {
        'sweets': sweets,
        'cart_count': cart_count,
        'cart_total': total_amount,
    })


def add_to_cart(request, sweet_id):
    sweet = get_object_or_404(Sweet, id=sweet_id)

    if request.method == 'POST':
        cart = request.session.get('cart', {})
        key = str(sweet_id)
        cart[key] = cart.get(key, 0) + 1
        request.session['cart'] = cart
        
        # Calculate updated cart info
        cart_count = sum(cart.values())
        total_amount = 0
        for sid, qty in cart.items():
            try:
                s = Sweet.objects.get(id=sid)
                total_amount += s.price * qty
            except Sweet.DoesNotExist:
                pass
        
        # Return JSON for AJAX requests
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'cart_count': cart_count,
                'cart_total': float(total_amount),
                'message': f'{sweet.name} added to cart!'
            })
        
        return redirect('cart')

    return redirect('sweets')


def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for sweet_id, qty in cart.items():
        try:
            sweet = Sweet.objects.get(id=sweet_id)
            line_total = sweet.price * qty
            total += line_total
            items.append({
                'sweet': sweet,
                'qty': qty,
                'line_total': line_total,
            })
        except Sweet.DoesNotExist:
            continue

    return render(request, 'cart.html', {
        'items': items,
        'total': total,
    })


    from django.views.decorators.http import require_POST


def update_cart_item(request, sweet_id):
    action = request.POST.get('action')  # 'inc', 'dec', 'remove'
    cart = request.session.get('cart', {})
    key = str(sweet_id)

    if key in cart:
        qty = cart[key]

        if action == 'inc':
            qty += 1
        elif action == 'dec':
            qty -= 1
        elif action == 'remove':
            qty = 0

        if qty <= 0:
            cart.pop(key, None)
        else:
            cart[key] = qty

        request.session['cart'] = cart

    return redirect('cart')





def process_cod_payment(amount, order_id):
    """
    Simulate Cash on Delivery payment processing
    COD doesn't require immediate payment, just order confirmation
    """
    # Generate transaction ID
    transaction_id = f"COD_{uuid.uuid4().hex[:16].upper()}"

    # Simulate COD processing
    payment_data = {
        'transactionId': transaction_id,
        'amount': float(amount),
        'status': 'PENDING',
        'paymentMethod': 'COD',
        'message': 'Payment will be collected on delivery'
    }

    return transaction_id, payment_data


def process_upi_demo_payment(amount, order_id):
    """
    Simulate UPI Demo payment processing
    This is a demo/fake UPI payment for testing
    """
    # Generate transaction ID
    transaction_id = f"UPI_DEMO_{uuid.uuid4().hex[:16].upper()}"

    # Simulate UPI demo payment
    payment_data = {
        'transactionId': transaction_id,
        'amount': float(amount),
        'status': 'SUCCESS',
        'paymentMethod': 'UPI_DEMO',
        'upiId': 'demo@upi',
        'gatewayTransactionId': f"GATEWAY_{uuid.uuid4().hex[:12]}"
    }

    return transaction_id, payment_data


def process_card_demo_payment(amount, order_id):
    """
    Simulate Card Demo payment processing
    This is a demo/fake card payment for testing
    """
    # Generate transaction ID
    transaction_id = f"CARD_DEMO_{uuid.uuid4().hex[:16].upper()}"

    # Simulate card demo payment
    payment_data = {
        'transactionId': transaction_id,
        'amount': float(amount),
        'status': 'SUCCESS',
        'paymentMethod': 'CARD_DEMO',
        'cardType': 'Demo Card',
        'lastFourDigits': '1234',
        'gatewayTransactionId': f"GATEWAY_{uuid.uuid4().hex[:12]}"
    }

    return transaction_id, payment_data


def payment_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for sweet_id, qty in cart.items():
        try:
            sweet = Sweet.objects.get(id=sweet_id)
            line_total = sweet.price * qty
            total += line_total
            items.append({
                'sweet': sweet,
                'qty': qty,
                'line_total': line_total,
            })
        except Sweet.DoesNotExist:
            continue

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')

        if not payment_method:
            # Handle error - no payment method selected
            return render(request, 'payment.html', {
                'items': items,
                'total': total,
                'error': 'Please select a payment method.'
            })

        if not cart:
            # Handle error - empty cart
            return redirect('sweets')

        try:
            # Create order
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                items=cart,
                total_amount=total,
                payment_method=payment_method,
                status='pending'
            )

            # Process payment based on method
            if payment_method == 'cod':
                transaction_id, payment_data = process_cod_payment(total, order.id)
                order_status = 'pending'  # COD doesn't require immediate payment
                payment_status = 'pending'
            elif payment_method == 'upi_demo':
                transaction_id, payment_data = process_upi_demo_payment(total, order.id)
                order_status = 'paid'
                payment_status = 'completed'
            elif payment_method == 'card_demo':
                transaction_id, payment_data = process_card_demo_payment(total, order.id)
                order_status = 'paid'
                payment_status = 'completed'
            elif payment_method == 'razorpay':
                transaction_id, payment_data = process_razorpay_payment(total, order.id)
                order_status = 'paid'
                payment_status = 'completed'
            else:
                # Handle unsupported payment method
                order.status = 'failed'
                order.save()
                return render(request, 'payment.html', {
                    'items': items,
                    'total': total,
                    'error': 'Unsupported payment method.'
                })

            # Update order with transaction details
            order.transaction_id = transaction_id
            order.status = order_status
            order.save()

            # Create payment record
            Payment.objects.create(
                order=order,
                payment_method=payment_method,
                transaction_id=transaction_id,
                amount=total,
                status=payment_status,
                payment_data=payment_data
            )

            # Clear cart
            request.session['cart'] = {}

            # Redirect to success page
            return redirect('payment_success', order_id=order.id)

        except Exception as e:
            # Handle payment processing error
            return render(request, 'payment.html', {
                'items': items,
                'total': total,
                'error': f'Payment processing failed: {str(e)}'
            })

    return render(request, 'payment.html', {
        'items': items,
        'total': total,
    })


def payment_success_view(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
        payment = Payment.objects.get(order=order)
        return render(request, 'payment_success.html', {
            'order': order,
            'transaction_id': payment.transaction_id
        })
    except (Order.DoesNotExist, Payment.DoesNotExist):
        return redirect('sweets')
