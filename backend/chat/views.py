from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import ChatService

@api_view(['POST'])
def chat_message(request):
    message = request.data.get('message', '')
    cart_items = request.data.get('cart_items', [])
    
    chat_service = ChatService()
    response = chat_service.process_message(message, cart_items)
    
    return Response({
        'response': response,
        'message': message
    })