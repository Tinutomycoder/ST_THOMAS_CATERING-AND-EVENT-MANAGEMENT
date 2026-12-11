
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from .models import MenuItem, Booking, EventType
from django.contrib.auth.decorators import login_required
from datetime import date

def home(request):
    if request.user.is_authenticated:
        return redirect('user_home')
    return render(request, 'bookings/home.html')

def menu_list(request):
    items = MenuItem.objects.all()
    return render(request, 'bookings/menu.html', {'items': items})

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Authenticate user using email as username
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('user_home')  # Redirect to user home page after successful login
        else:
            messages.error(request, 'Invalid email or password')
    
    return render(request,'registration/login.html')

def registration_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('firstName')
        last_name = request.POST.get('lastName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmPassword')
        
        # Validation
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'registration/registration.html')
        
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already exists!')
            return render(request, 'registration/registration.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return render(request, 'registration/registration.html')
        
        # Create user
        try:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            user.save()
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
            return render(request, 'registration/registration.html')
    
    return render(request,'registration/registration.html')

@login_required
def user_home(request):
    # Simple stats for the header card
    user_bookings = Booking.objects.filter(user=request.user).order_by('event_date')
    bookings_count = user_bookings.count()
    pending_count = user_bookings.filter(status='pending').count()
    approved_count = user_bookings.filter(status='approved').count()
    rejected_count = user_bookings.filter(status='rejected').count()
    next_event_date = None
    if user_bookings.exists():
        for b in user_bookings:
            if b.event_date:
                next_event_date = b.event_date
                break
    context = {
        'bookings_count': bookings_count,
        'pending_count': pending_count,
        'approved_count': approved_count,
        'rejected_count': rejected_count,
        'next_event_date': next_event_date,
    }
    return render(request, 'bookings/user_home.html', context)

@login_required
def booking_view(request):
    if request.method == 'POST':
        # Extract form data
        package = request.POST.get('package', 'standard')
        event_date_str = request.POST.get('event_date')
        num_guests = request.POST.get('num_guests')
        event_type_name = request.POST.get('event_type')
        contact_name = request.POST.get('contact_name')
        contact_email = request.POST.get('contact_email')
        contact_phone = request.POST.get('contact_phone')
        notes = request.POST.get('notes', '')
        
        # Validate required fields
        if not all([event_date_str, num_guests, event_type_name, contact_name, contact_email, contact_phone]):
            messages.error(request, 'Please fill in all required fields.')
            return redirect(f'/booking/?package={package}')
        
        try:
            # Parse event date
            event_date = date.fromisoformat(event_date_str)
            
            # Get or create event type
            event_type, created = EventType.objects.get_or_create(name=event_type_name)
            
            # Create booking with additional notes containing contact info and package
            booking_notes = f"Package: {package.title()}\n"
            booking_notes += f"Contact: {contact_name}\n"
            booking_notes += f"Email: {contact_email}\n"
            booking_notes += f"Phone: {contact_phone}\n"
            if notes:
                booking_notes += f"\nAdditional Notes:\n{notes}"
            
            booking = Booking.objects.create(
                user=request.user,
                event_type=event_type,
                num_guests=int(num_guests),
                event_date=event_date,
                notes=booking_notes,
                status='pending'  # Set initial status as pending
            )
            
            messages.success(request, f'Booking request #{booking.id} submitted successfully! Your request is pending admin approval. We will contact you at {contact_email} within 24 hours.')
            return redirect('user_home')
            
        except Exception as e:
            messages.error(request, f'Booking failed: {str(e)}')
            return redirect(f'/booking/?package={package}')
    
    # GET request - display form
    package = request.GET.get('package', 'standard')
    package_names = {
        'standard': 'Standard',
        'premium': 'Premium',
        'deluxe': 'Deluxe',
        'budget': 'Budget',
        'wedding': 'Wedding Special',
        'corporate': 'Corporate'
    }
    
    context = {
        'package': package,
        'package_name': package_names.get(package, 'Standard'),
        'user': request.user,
        'today': date.today().isoformat()
    }
    
    return render(request, 'bookings/booking_form.html', context)

@login_required
def profile_view(request):
    """Display user profile with personal details and booking history"""
    user = request.user
    bookings = Booking.objects.filter(user=user).order_by('-created_at')
    
    context = {
        'user': user,
        'bookings': bookings,
        'total_bookings': bookings.count(),
        'today': date.today(),
    }
    
    return render(request, 'bookings/profile.html', context)
