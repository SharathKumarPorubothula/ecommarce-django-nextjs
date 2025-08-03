#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'server.settings')
django.setup()

from server.models import Product

def add_sample_products():
    # Sample products data
    sample_products = [
        {
            'name': 'iPhone 15 Pro',
            'description': 'Latest iPhone with advanced camera system and A17 Pro chip',
            'price': 99999.00,
            'category': 'Smartphones',
            'image': 'https://via.placeholder.com/300x300?text=iPhone+15+Pro',
            'in_stock': True
        },
        {
            'name': 'MacBook Pro 14"',
            'description': 'Powerful laptop with M3 Pro chip for professionals',
            'price': 199999.00,
            'category': 'Laptops',
            'image': 'https://via.placeholder.com/300x300?text=MacBook+Pro',
            'in_stock': True
        },
        {
            'name': 'AirPods Pro',
            'description': 'Wireless earbuds with active noise cancellation',
            'price': 24999.00,
            'category': 'Headphones',
            'image': 'https://via.placeholder.com/300x300?text=AirPods+Pro',
            'in_stock': True
        },
        {
            'name': 'Apple Watch Series 9',
            'description': 'Advanced smartwatch with health monitoring features',
            'price': 39999.00,
            'category': 'Smart Watches',
            'image': 'https://via.placeholder.com/300x300?text=Apple+Watch',
            'in_stock': True
        },
        {
            'name': 'Sony A7 IV',
            'description': 'Professional mirrorless camera with 33MP sensor',
            'price': 189999.00,
            'category': 'Cameras',
            'image': 'https://via.placeholder.com/300x300?text=Sony+A7+IV',
            'in_stock': True
        },
        {
            'name': 'iPad Pro 12.9"',
            'description': 'Premium tablet with M2 chip and Liquid Retina display',
            'price': 109999.00,
            'category': 'Tablets',
            'image': 'https://via.placeholder.com/300x300?text=iPad+Pro',
            'in_stock': True
        },
        {
            'name': 'PlayStation 5',
            'description': 'Next-generation gaming console with 4K graphics',
            'price': 49999.00,
            'category': 'Gaming Consoles',
            'image': 'https://via.placeholder.com/300x300?text=PlayStation+5',
            'in_stock': True
        },
        {
            'name': 'JBL Flip 6',
            'description': 'Portable Bluetooth speaker with waterproof design',
            'price': 8999.00,
            'category': 'Bluetooth Speakers',
            'image': 'https://via.placeholder.com/300x300?text=JBL+Flip+6',
            'in_stock': True
        }
    ]
    
    # Check if products already exist
    existing_count = Product.objects.count()
    if existing_count > 0:
        print(f"Database already has {existing_count} products. Skipping sample data creation.")
        return
    
    # Add sample products
    for product_data in sample_products:
        Product.objects.create(**product_data)
        print(f"Added: {product_data['name']}")
    
    print(f"Successfully added {len(sample_products)} sample products to the database.")

if __name__ == '__main__':
    add_sample_products() 