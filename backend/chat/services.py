import google.generativeai as genai
from django.conf import settings
from products.models import Product
import json
import re

class ChatService:
    def __init__(self):
        self.use_ai = False
        try:
            if settings.GEMINI_API_KEY:
                genai.configure(api_key=settings.GEMINI_API_KEY)
                self.model = genai.GenerativeModel('gemini-pro')
                self.use_ai = True
        except:
            pass
        
    def get_products_context(self):
        products = Product.objects.all()
        return products
    
    def process_message(self, message, cart_items=None):
        if cart_items is None:
            cart_items = []
            
        message_lower = message.lower()
        
        # Handle common queries with rule-based responses
        if 'show products' in message_lower or 'list products' in message_lower:
            return self.list_products()
        elif 'price' in message_lower or 'cost' in message_lower or 'how much' in message_lower:
            return self.handle_price_query(message)
        elif 'under' in message_lower and '₹' in message:
            return self.filter_by_price(message)
        elif 'hello' in message_lower or 'hi' in message_lower:
            return "Hello! I'm your shopping assistant. I can help you browse products, check prices, and manage your cart. Type 'show products' to see what's available!"
        
        # Try AI if available, otherwise use fallback
        if self.use_ai:
            try:
                return self.get_ai_response(message, cart_items)
            except:
                pass
        
        return self.get_fallback_response(message)
    
    def list_products(self):
        products = self.get_products_context()
        if not products:
            return "No products available at the moment."
        
        response = "Here are our available products:\n\n"
        for product in products:
            response += f"• {product.name} - ₹{product.price}\n  {product.description} (Stock: {product.stock})\n\n"
        response += "You can ask about specific products or add them to your cart!"
        return response
    
    def handle_price_query(self, message):
        products = self.get_products_context()
        message_lower = message.lower()
        
        # Check for product keywords
        if 'backpack' in message_lower:
            product = products.filter(name__icontains='backpack').first()
        elif 'headphone' in message_lower:
            product = products.filter(name__icontains='headphone').first()
        elif 'case' in message_lower:
            product = products.filter(name__icontains='case').first()
        elif 'speaker' in message_lower:
            product = products.filter(name__icontains='speaker').first()
        elif 'cable' in message_lower or 'usb' in message_lower:
            product = products.filter(name__icontains='cable').first()
        else:
            # Try to find any product name in the message
            product = None
            for p in products:
                if any(word in message_lower for word in p.name.lower().split()):
                    product = p
                    break
        
        if product:
            return f"The {product.name} costs ₹{product.price}. We have {product.stock} in stock."
        return "I couldn't find that product. Type 'show products' to see all available items."
    
    def filter_by_price(self, message):
        try:
            price_match = re.search(r'₹(\d+)', message)
            if price_match:
                max_price = int(price_match.group(1))
                products = self.get_products_context().filter(price__lte=max_price)
                if products:
                    response = f"Products under ₹{max_price}:\n\n"
                    for product in products:
                        response += f"• {product.name} - ₹{product.price}\n"
                    return response
                else:
                    return f"Sorry, no products found under ₹{max_price}."
        except:
            pass
        return "Please specify a price like 'under ₹3000'."
    
    def get_ai_response(self, message, cart_items):
        products = self.get_products_context()
        products_text = "\n".join([f"- {p.name}: ₹{p.price}" for p in products])
        
        prompt = f"""You are a shopping assistant. Available products:\n{products_text}\n\nUser: {message}\n\nRespond helpfully and concisely."""
        
        response = self.model.generate_content(prompt)
        return response.text
    
    def get_fallback_response(self, message):
        return "I can help you with:\n• 'show products' - See all products\n• 'price of [product]' - Get product price\n• 'under ₹[amount]' - Filter by price\n• Add products to cart and checkout"