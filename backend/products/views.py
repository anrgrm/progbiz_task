from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Order, OrderItem
from .serializers import ProductSerializer, OrderSerializer

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

@api_view(['POST'])
def create_order(request):
    cart_items = request.data.get('cart_items', [])
    total_price = 0
    
    order = Order.objects.create(total_price=0)
    
    for item in cart_items:
        product = Product.objects.get(id=item['product_id'])
        quantity = item['quantity']
        item_price = product.price * quantity
        total_price += item_price
        
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price=item_price
        )
    
    order.total_price = total_price
    order.save()
    
    serializer = OrderSerializer(order)
    return Response(serializer.data)