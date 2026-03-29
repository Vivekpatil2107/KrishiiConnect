from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from account.models import UserProfile
from farmer.models import Product
from consumer.models import Order, OrderItem, ProductReview
from django.utils import timezone
from datetime import timedelta
import decimal

class Command(BaseCommand):
    help = 'Seeds the database with sample e-commerce data for demonstration'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('🌾 Starting to seed sample data...'))

        # Get or create consumer user
        consumer_user, created = User.objects.get_or_create(
            username='demo_consumer',
            defaults={
                'email': 'consumer@krishi.com',
                'first_name': 'Raj',
                'last_name': 'Kumar',
                'is_staff': False,
            }
        )
        if created:
            consumer_user.set_password('demo123')
            consumer_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Created demo consumer user'))
        
        # Create/update consumer profile
        consumer_profile, _ = UserProfile.objects.get_or_create(
            user=consumer_user,
            defaults={
                'user_type': 'consumer',
                'phone': '9876543210',
                'address': '123 Market Street, Vegetable Garden Complex, Pune',
                'city': 'Pune (पुणे)',
            }
        )
        self.stdout.write(self.style.SUCCESS('✓ Created consumer profile'))

        # Create sample farmers with products
        sample_data = [
            {
                'username': 'farmer_rahul',
                'first_name': 'Rahul',
                'last_name': 'Sharma',
                'phone': '9123456789',
                'address': 'Village Deolali, Nashik District',
                'city': 'Nashik (नाशिक)',
                'products': [
                    {
                        'name': 'Fresh Tomatoes - Farm Fresh',
                        'category': 'vegetables',
                        'price': decimal.Decimal('45.00'),
                        'stock': 150,
                        'description': 'Juicy red tomatoes picked fresh from the farm this morning. Rich in vitamin C and antioxidants. Perfect for salads, curries and cooking. Grown without harmful pesticides using organic farming methods.'
                    },
                    {
                        'name': 'Organic Green Chillies',
                        'category': 'spices',
                        'price': decimal.Decimal('60.00'),
                        'stock': 80,
                        'description': 'Fresh green chillies from our organic farm. Perfect spice level for Indian cuisine. Hand-picked quality guaranteed. Rich flavor and perfect moisture content.'
                    },
                    {
                        'name': 'Carrots - Premium Quality',
                        'category': 'vegetables',
                        'price': decimal.Decimal('35.00'),
                        'stock': 200,
                        'description': 'Sweet and crunchy orange carrots. Excellent source of beta-carotene. Perfect for salads, soups, and stir-fries. Farm fresh and naturally grown.'
                    },
                ]
            },
            {
                'username': 'farmer_priya',
                'first_name': 'Priya',
                'last_name': 'Patel',
                'phone': '9234567890',
                'address': 'Orchard Farm, Satara District',
                'city': 'Satara (सातारा)',
                'products': [
                    {
                        'name': 'Sweet Mangoes - King Size',
                        'category': 'fruits',
                        'price': decimal.Decimal('120.00'),
                        'stock': 100,
                        'description': 'Delicious sweet mangoes handpicked at peak ripeness. Perfect for eating fresh or making juices and smoothies. Golden color and aromatic. Limited seasonal availability.'
                    },
                    {
                        'name': 'Fresh Bananas - Bunch',
                        'category': 'fruits',
                        'price': decimal.Decimal('50.00'),
                        'stock': 250,
                        'description': 'Creamy yellow bananas rich in potassium and natural sugars. Perfect for breakfast or as a healthy snack. Farm fresh and ripened naturally.'
                    },
                    {
                        'name': 'Organic Apples',
                        'category': 'fruits',
                        'price': decimal.Decimal('90.00'),
                        'stock': 120,
                        'description': 'Crispy and juicy organic red apples. No artificial chemicals or pesticides. Great for salads, desserts, or fresh juice. A healthier choice for your family.'
                    },
                ]
            },
            {
                'username': 'farmer_vikram',
                'first_name': 'Vikram',
                'last_name': 'Singh',
                'phone': '9345678901',
                'address': 'Grain fields, Aurangabad',
                'city': 'Chhatrapati Sambhajinagar (छत्रपती संभाजीनगर )',
                'products': [
                    {
                        'name': 'Basmati Rice - Premium Grade',
                        'category': 'grains',
                        'price': decimal.Decimal('150.00'),
                        'stock': 400,
                        'description': 'Long-grain basmati rice with authentic aroma. Perfect for biryani, pulao, and daily cooking. Tested for purity and quality. Sourced directly from farms.'
                    },
                    {
                        'name': 'Wheat Flour - Organic',
                        'category': 'grains',
                        'price': decimal.Decimal('55.00'),
                        'stock': 300,
                        'description': 'Fresh organic wheat flour milled from premium wheat grains. Rich in fiber and nutrients. Perfect for roti, bread, and pastries. No additives or preservatives.'
                    },
                    {
                        'name': 'Moong Dal - Split Green Gram',
                        'category': 'pulses',
                        'price': decimal.Decimal('110.00'),
                        'stock': 180,
                        'description': 'High-protein moong dal perfect for dal curry and healthy meals. Easy to digest and nutritious. Sorted and cleaned for best quality.'
                    },
                ]
            },
            {
                'username': 'farmer_sneha',
                'first_name': 'Sneha',
                'last_name': 'Desai',
                'phone': '9456789012',
                'address': 'Spice plantation, Kolhapur',
                'city': 'Kolhapur (कोल्हापूर)',
                'products': [
                    {
                        'name': 'Turmeric Powder - Pure',
                        'category': 'spices',
                        'price': decimal.Decimal('200.00'),
                        'stock': 50,
                        'description': 'Pure organic turmeric powder with high curcumin content. Therapeutic and medicinal benefits. Perfect for cooking and health drinks. No fillers or additives.'
                    },
                    {
                        'name': 'Black Pepper - Whole',
                        'category': 'spices',
                        'price': decimal.Decimal('280.00'),
                        'stock': 60,
                        'description': 'Premium quality black peppercorns. Fresh ground for authentic flavor. Essential spice for any kitchen. Naturally dried and sorted.'
                    },
                    {
                        'name': 'Cumin Seeds - Fresh',
                        'category': 'spices',
                        'price': decimal.Decimal('180.00'),
                        'stock': 70,
                        'description': 'Aromatic cumin seeds perfect for Indian cooking. High in antioxidants and great for digestion. Fresh and flavorful. Perfect for tempering and curries.'
                    },
                ]
            }
        ]

        # Create farmers and products
        farmers = {}
        for farmer_data in sample_data:
            farmer_user, created = User.objects.get_or_create(
                username=farmer_data['username'],
                defaults={
                    'email': f"{farmer_data['username']}@krishi.com",
                    'first_name': farmer_data['first_name'],
                    'last_name': farmer_data['last_name'],
                    'is_staff': False,
                }
            )
            if created:
                farmer_user.set_password('demo123')
                farmer_user.save()
                self.stdout.write(self.style.SUCCESS(f"✓ Created farmer: {farmer_data['first_name']}"))

            # Create farmer profile
            farmer_profile, _ = UserProfile.objects.get_or_create(
                user=farmer_user,
                defaults={
                    'user_type': 'farmer',
                    'phone': farmer_data['phone'],
                    'address': farmer_data['address'],
                    'city': farmer_data['city'],
                }
            )

            farmers[farmer_data['username']] = farmer_user

            # Create products
            for product_data in farmer_data['products']:
                product, created = Product.objects.get_or_create(
                    farmer=farmer_user,
                    name=product_data['name'],
                    defaults={
                        'category': product_data['category'],
                        'price': product_data['price'],
                        'stock': product_data['stock'],
                        'description': product_data['description'],
                    }
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f"  → Created product: {product_data['name']}"))

                # Create sample reviews
                for i in range(1, 4):
                    ProductReview.objects.get_or_create(
                        product=product,
                        user=consumer_user,
                        defaults={
                            'rating': 5 - i,
                            'review': f"Great quality product! Fresh and delivered on time. Very satisfied." if i == 1 else 
                                     f"Good product, reasonable price." if i == 2 else
                                     "Excellent! Will order again.",
                        }
                    )

        # Create sample orders
        base_date = timezone.now() - timedelta(days=30)
        
        sample_orders = [
            {
                'farmer_product': ('farmer_rahul', 'Fresh Tomatoes - Farm Fresh', 5, decimal.Decimal('45.00')),
                'status': 'Delivered',
                'days_ago': 28,
                'payment_method': 'COD',
            },
            {
                'items': [
                    ('farmer_priya', 'Sweet Mangoes - King Size', 2, decimal.Decimal('120.00')),
                    ('farmer_priya', 'Fresh Bananas - Bunch', 3, decimal.Decimal('50.00')),
                ],
                'status': 'Delivered',
                'days_ago': 21,
                'payment_method': 'Online',
            },
            {
                'items': [
                    ('farmer_vikram', 'Basmati Rice - Premium Grade', 2, decimal.Decimal('150.00')),
                    ('farmer_vikram', 'Moong Dal - Split Green Gram', 1, decimal.Decimal('110.00')),
                ],
                'status': 'Delivered',
                'days_ago': 14,
                'payment_method': 'COD',
            },
            {
                'items': [
                    ('farmer_rahul', 'Organic Green Chillies', 2, decimal.Decimal('60.00')),
                    ('farmer_sneha', 'Turmeric Powder - Pure', 1, decimal.Decimal('200.00')),
                ],
                'status': 'Shipped',
                'days_ago': 5,
                'payment_method': 'Online',
                'delivery_otp': '123456',
            },
            {
                'items': [
                    ('farmer_patel', 'Organic Apples', 2, decimal.Decimal('90.00')),
                ],
                'status': 'Processing',
                'days_ago': 2,
                'payment_method': 'COD',
            },
        ]

        for order_data in sample_orders:
            items = []
            total_amount = decimal.Decimal('0.00')

            if 'farmer_product' in order_data:
                farmer_username, product_name, quantity, price = order_data['farmer_product']
                items = [(farmers.get(farmer_username), product_name, quantity, price)]
            else:
                for farmer_username, product_name, quantity, price in order_data['items']:
                    items.append((farmers.get(farmer_username), product_name, quantity, price))

            for farmer, product_name, quantity, price in items:
                if farmer is None:
                    continue
                total_amount += price * quantity

            # Create order
            order = Order.objects.create(
                user=consumer_user,
                total_amount=total_amount,
                payment_method=order_data['payment_method'],
                shipping_address='123 Market Street, Vegetable Garden Complex, Pune',
                status=order_data['status'],
                delivery_otp=order_data.get('delivery_otp', ''),
                created_at=base_date + timedelta(days=30 - order_data['days_ago']),
            )

            # Create order items
            for farmer, product_name, quantity, price in items:
                if farmer is None:
                    continue
                
                try:
                    product = Product.objects.get(farmer=farmer, name=product_name)
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=quantity,
                        price=price,
                    )
                except Product.DoesNotExist:
                    pass

            self.stdout.write(self.style.SUCCESS(f"✓ Created order #{order.id} - Status: {order.status}"))

        self.stdout.write(self.style.SUCCESS('\n✅ Sample data seeded successfully!\n'))
        self.stdout.write(self.style.WARNING('Demo Credentials:'))
        self.stdout.write(f'  Consumer: demo_consumer / demo123')
        self.stdout.write(f'  Farmer: farmer_rahul / demo123 (and other farmers)')
        self.stdout.write(self.style.SUCCESS('\nYour dashboard should now look much more beautiful with sample products and orders! 🎉'))
