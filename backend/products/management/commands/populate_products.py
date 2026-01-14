from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    help = 'Populate database with sample products'

    def handle(self, *args, **options):
        products_data = [
            {
                'name': 'Laptop Backpack',
                'price': 2500.00,
                'description': 'Durable laptop backpack with multiple compartments',
                'stock': 15
            },
            {
                'name': 'Wireless Headphones',
                'price': 4500.00,
                'description': 'Noise-cancelling wireless headphones with 20hr battery',
                'stock': 8
            },
            {
                'name': 'Smartphone Case',
                'price': 800.00,
                'description': 'Protective case for smartphones with card slots',
                'stock': 25
            },
            {
                'name': 'Bluetooth Speaker',
                'price': 3200.00,
                'description': 'Portable Bluetooth speaker with excellent sound quality',
                'stock': 12
            },
            {
                'name': 'USB Cable',
                'price': 500.00,
                'description': 'High-speed USB-C charging cable 2 meters',
                'stock': 30
            }
        ]
        
        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')
            else:
                self.stdout.write(f'Product already exists: {product.name}')
        
        self.stdout.write(self.style.SUCCESS('Successfully populated products'))