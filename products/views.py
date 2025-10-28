from datetime import datetime
from django.shortcuts import render, redirect, reverse
from django.http import Http404
from django.views.decorators.http import require_POST
from django.contrib import messages
import random
# from django.http import HttpResponse

# Create your views here.

all_products = [
    {
        'id': 1,
        'name': 'Gaming Laptop',
        'price': 1299.99,
        'category': 'Electronics',
        'description': 'High-performance gaming laptop with RTX 4060 graphics card, 16GB RAM, and 512GB SSD. Perfect for gaming and content creation.',
        'in_stock': True,
        'stock_quantity': 15,
        'features': ['RTX 4060 GPU', '16GB RAM', '512GB SSD', '15.6" Display'],
        'rating': 4.5
    },
    {
        'id': 2,
        'name': 'Wireless Mouse',
        'price': 29.99,
        'category': 'Electronics',
        'description': 'Ergonomic wireless mouse with precision tracking and long battery life.',
        'in_stock': True,
        'stock_quantity': 50,
        'features': ['Wireless', 'Ergonomic Design', '6-month battery'],
        'rating': 4.2
    },
    {
        'id': 3,
        'name': 'Python Programming Book',
        'price': 49.99,
        'category': 'Books',
        'description': 'Comprehensive guide to Python programming from beginner to advanced.',
        'in_stock': True,
        'stock_quantity': 30,
        'features': ['500+ pages', 'Code examples', 'Practice exercises'],
        'rating': 4.8
    },
    {
        'id': 4,
        'name': 'Cotton T-Shirt',
        'price': 19.99,
        'category': 'Clothing',
        'description': '100% cotton comfortable t-shirt, available in multiple colors.',
        'in_stock': False,
        'stock_quantity': 0,
        'features': ['100% Cotton', 'Machine Washable', 'Multiple Colors'],
        'rating': 4.0
    },
    {
        'id': 5,
        'name': 'Mechanical Keyboard',
        'price': 149.99,
        'category': 'Electronics',
        'description': 'RGB mechanical keyboard with customizable backlighting.',
        'in_stock': True,
        'stock_quantity': 20,
        'features': ['RGB Lighting', 'Mechanical Switches', 'Programmable Keys'],
        'rating': 4.6
    },
    {
        'id': 6,
        'name': 'Bluetooth Headphones',
        'price': 79.99,
        'category': 'Electronics',
        'description': 'Noise-cancelling wireless headphones with premium sound quality and 30-hour battery life.',
        'in_stock': True,
        'stock_quantity': 35,
        'features': ['Noise Cancelling', '30hr Battery', 'Bluetooth 5.0', 'Foldable'],
        'rating': 4.7
    },
    {
        'id': 7,
        'name': 'Running Shoes',
        'price': 89.99,
        'category': 'Clothing',
        'description': 'Lightweight running shoes with breathable mesh and cushioned sole for maximum comfort.',
        'in_stock': True,
        'stock_quantity': 25,
        'features': ['Breathable Mesh', 'Cushioned Sole', 'Lightweight', 'Multiple Sizes'],
        'rating': 4.4
    },
    {
        'id': 8,
        'name': 'Web Development Course',
        'price': 99.99,
        'category': 'Books',
        'description': 'Complete web development guide covering HTML, CSS, JavaScript, and modern frameworks.',
        'in_stock': True,
        'stock_quantity': 100,
        'features': ['Video Tutorials', 'Project Files', 'Certificate', 'Lifetime Access'],
        'rating': 4.9
    },
    {
        'id': 9,
        'name': 'Smartwatch Pro X',
        'price': 199.99,
        'category': 'Electronics',
        'description': 'Feature-packed smartwatch with heart rate monitor, GPS, and water resistance.',
        'in_stock': True,
        'stock_quantity': 40,
        'features': ['Heart Rate Monitor', 'GPS', 'Water Resistant', 'Notifications'],
        'rating': 4.6
    },
    {
        'id': 10,
        'name': 'Portable SSD 1TB',
        'price': 129.99,
        'category': 'Electronics',
        'description': 'Ultra-fast portable SSD with 1TB capacity and USB 3.2 support for rapid transfers.',
        'in_stock': True,
        'stock_quantity': 60,
        'features': ['1TB Storage', 'USB 3.2', 'Compact Design', 'Shock Resistant'],
        'rating': 4.8
    },
    {
        'id': 11,
        'name': 'Noise Cancelling Earbuds',
        'price': 59.99,
        'category': 'Electronics',
        'description': 'Wireless earbuds with active noise cancellation and touch controls.',
        'in_stock': True,
        'stock_quantity': 80,
        'features': ['ANC', 'Touch Control', 'Bluetooth 5.2', 'Fast Charging'],
        'rating': 4.5
    },
    {
        'id': 12,
        'name': 'Men’s Denim Jacket',
        'price': 69.99,
        'category': 'Clothing',
        'description': 'Classic blue denim jacket with slim fit and durable stitching.',
        'in_stock': True,
        'stock_quantity': 25,
        'features': ['100% Denim', 'Slim Fit', 'Durable Stitching', 'Stylish Look'],
        'rating': 4.3
    },
    {
        'id': 13,
        'name': 'Women’s Handbag',
        'price': 89.99,
        'category': 'Clothing',
        'description': 'Elegant leather handbag suitable for both casual and formal wear.',
        'in_stock': True,
        'stock_quantity': 45,
        'features': ['Genuine Leather', 'Adjustable Strap', 'Spacious Interior'],
        'rating': 4.7
    },
    {
        'id': 14,
        'name': 'AI and Machine Learning Book',
        'price': 59.99,
        'category': 'Books',
        'description': 'Step-by-step guide to building machine learning models using Python and TensorFlow.',
        'in_stock': True,
        'stock_quantity': 35,
        'features': ['Hands-on Projects', 'TensorFlow Examples', 'Free Online Resources'],
        'rating': 4.9
    },
    {
        'id': 15,
        'name': 'USB-C Charging Cable (3-Pack)',
        'price': 14.99,
        'category': 'Electronics',
        'description': 'Durable nylon braided USB-C cables with fast charging support.',
        'in_stock': True,
        'stock_quantity': 150,
        'features': ['Fast Charging', 'Nylon Braided', '1.5m Length', '3-Pack'],
        'rating': 4.4
    },
    {
        'id': 16,
        'name': 'Fitness Tracker Band',
        'price': 49.99,
        'category': 'Electronics',
        'description': 'Track your daily steps, calories, and sleep patterns with this fitness band.',
        'in_stock': True,
        'stock_quantity': 70,
        'features': ['Step Counter', 'Sleep Tracking', 'Calorie Monitor', 'OLED Display'],
        'rating': 4.2
    },
    {
        'id': 17,
        'name': 'Data Structures & Algorithms Book',
        'price': 39.99,
        'category': 'Books',
        'description': 'Essential DSA concepts with examples in Python, Java, and C++.',
        'in_stock': True,
        'stock_quantity': 50,
        'features': ['300+ Examples', 'Multi-language', 'Interview Questions'],
        'rating': 4.8
    },
    {
        'id': 18,
        'name': 'Winter Hoodie',
        'price': 59.99,
        'category': 'Clothing',
        'description': 'Warm and cozy hoodie made from soft fleece material, perfect for winter.',
        'in_stock': True,
        'stock_quantity': 40,
        'features': ['Soft Fleece', 'Adjustable Hood', 'Front Pocket', 'Multiple Colors'],
        'rating': 4.6
    }
]


def home(request):
    """
    Home page view - simplest possible view
    Takes a request, returns HTML response
    
    In e-commerce, this will show featured products,
    deals, and welcome message.
    """
    new_products = random.sample(all_products, 4)
    context = {
        'store_name': 'ShopZone',
        'tagline': 'Your Premier Online Shopping Destination',
        'total_products': len(all_products),
        'categories_count': len(set(p['category'] for p in all_products)),
        'current_year': datetime.now().year,
        'featured_categories': [
            'Electronics',
            'Fashion & Apparel',
            'Home & Garden',
            'Sports & Outdoors',
            'Books & Media'
        ],
        'benefits': [
            {'icon': '🚚', 'title': 'Fast Shipping', 'description': 'Free shipping on orders over $50'},
            {'icon': '🔒', 'title': 'Secure Payments', 'description': 'Your data is always protected'},
            {'icon': '↩️', 'title': 'Easy Returns', 'description': '30-day money-back guarantee'},
            {'icon': '💬', 'title': '24/7 Support', 'description': 'We\'re here to help anytime'},
        ],
        'is_sale_active': True,
        'sale_discount': 20,
        'current_year': datetime.now().year,
        'new_arrivals': new_products,
    }
    return render(request, 'products/home.html', context)

def about(request):
    """About page view - company information"""
    context = {
        'company_name': 'ShopZone Inc.',
        'founded_year': 2020,
        'mission': 'Providing quality products at affordable prices',
        'team_size': 50,
        'values': ['Quality', 'Customer Service', 'Innovation', 'Trust'],
    }
    return render(request, 'products/about.html', context)

def contact(request):
    """Contact page view - customer support information"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if not all([name, email, subject, message]):
            messages.error(request, 'All fields are required.')
        elif '@' not in email:
            messages.error(request, 'Please enter a valid email address.')
        else:
            print(f"Contact form submission:")
            print(f"Name: {name}")
            print(f"Email: {email}")
            print(f"Subject: {subject}")
            print(f"Message: {message}")
            
            # Success message
            messages.success(request, f'Thank you {name}! We received your message and will respond soon.')
            
            # Redirect to avoid form resubmission
            return redirect('products:contact')
            
    context = {
        'email': 'support@shopzone.com',
        'phone': '+1-800-SHOPZONE',
        'address': '123 Commerce Street, Tech City, TC 12345',
        'business_hours': 'Monday - Friday: 9AM - 6PM',
        'departments': [
            {'name': 'Sales', 'email': 'sales@shopzone.com'},
            {'name': 'Support', 'email': 'support@shopzone.com'},
            {'name': 'Returns', 'email': 'returns@shopzone.com'},
        ],
        'social_media': [
            {'platform': 'Facebook', 'link': 'facebook.com/shopzone'},
            {'platform': 'Twitter', 'link': 'twitter.com/shopzone'},
            {'platform': 'Instagram', 'link': 'instagram.com/shopzone'},
        ]
    }
    return render(request, 'products/contact.html', context)

def shop(request):
    """Shop page view - display all products"""
    
    context = {
        'page_title': 'Our Products',
        'products': all_products,
        'total_products': len(all_products),
    }
    return render(request, 'products/shop.html', context)

def product_detail(request, product_id):
    """
    Display a single product's details
    
    Parameters:
        request: Django's HttpRequest object
        product_id: Captured from URL (integer thanks to path converter)
    
    In a real app, we would:
        product = Product.objects.get(id=product_id)
    But we don't have database yet, so we'll use sample data.
    """
    #find product by id
    product = None
    
    for p in all_products:
        if p['id'] == product_id:
            product = p
            break
        
    
    # If product not found, we could return 404 page
    if product is None:
        raise Http404(f"Product with id {product_id} not found")
    
    
    #return redirect if stock_quantity is 0
    if not product['in_stock']:
        return redirect('products:shop')
    
    
    # Prepare context for template
    context = {
        'product': product
    }
    
    return render(request, 'products/product_detail.html', context)


def quick_view(request, product_id):
    """
    Quick view - redirects to full product detail page
    
    This simulates a "Quick View" button that actually
    takes you to the full product page.
    
    Example: User clicks "Quick View" on product 5
    → Goes to /quick-view/5/
    → This view redirects to /product/5/
    """
    
    # Find product to make sure it exists
    product = next((p for p in all_products if p['id'] == product_id), None)
    
    if product is None:
        # Product doesn't exist, redirect to shop
        return redirect('products:shop')
    
    # ✅ Redirect to product detail page with the product_id argument
    return redirect('products:product_detail', product_id=product_id)
    #               ↑                         ↑
    #               URL name                  Argument passed to URL
    
    # This generates: /product/5/ (if product_id=5)
    

@require_POST
def add_to_cart(request, product_id):
    """
    Add product to shopping cart
    Only accepts POST requests (security best practice)
    
    Decorator @require_POST ensures only POST requests reach this function
    GET, PUT, DELETE → 405 Method Not Allowed
    """
    
    # In a real app, we would:
    # 1. Get or create cart from session
    # 2. Add product to cart
    # 3. Update cart total
    # 4. Save to session/database
    
    print(f"Adding product { product_id } to cart")
    
    return redirect('products:product_detail', product_id=product_id)
    

def category_products(request, category_name):
    
    if category_name != category_name.lower():
        return redirect('products:category_products', category_name=category_name.lower())

    filtered_products = [ product for product in all_products if product['category'].lower() == category_name ]
    print(filtered_products)
    
    
    context = {
        'category_name': category_name.title(),
        'products': filtered_products,
        'total_products': len(filtered_products),
    }
    
    return render(request, 'products/category_products.html', context)
    
    
    
def search_products(request):
        
    query = request.GET.get('q', '')

    # Search products if query exists
    if not query:
        # If no query, return all products
        search_results = all_products
    else:
        search_results = [
            product for product in all_products
            if query.lower() in product['name'].lower() or
            query.lower() in product['description'].lower()
        ]
        
    context = {
        'query': query,
        'products': search_results,
        'total_results': len(search_results),
    }

    return render(request, 'products/search_results.html', context)
