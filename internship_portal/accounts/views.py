from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import User
from internships.models import Internship
from applications.models import Application

def index(request):
    if request.user.is_authenticated:
        # Admin users go to admin panel
        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin:index')
        # Regular users based on role
        if hasattr(request.user, 'role') and request.user.role:
            if request.user.role == 'student':
                return redirect('student_dashboard')
            else:
                return redirect('company_dashboard')
    # unauthenticated users see a public landing page
    return render(request, 'home.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if user.role == 'student':
                return redirect('student_dashboard')
            else:
                return redirect('company_dashboard')
        else:
            return render(request, "login.html", {'error': 'Invalid credentials'})
    return render(request, "login.html")

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']
        email = request.POST.get('email', '')
        try:
            user = User.objects.create_user(username=username, password=password, email=email, role=role)
            login(request, user)
            if role == 'student':
                return redirect('student_dashboard')
            else:
                return redirect('company_dashboard')
        except:
            return render(request, "register.html", {'error': 'Username already exists'})
    return render(request, "register.html")

def logout_view(request):
    logout(request)
    return redirect('index')

def check_expired_offers():
    from django.utils import timezone
    from applications.models import Application
    expired_apps = Application.objects.filter(status='selected', offer_deadline__lt=timezone.now())
    for app in expired_apps:
        app.status = 'rejected'
        app.rejection_reason = "Offer expired because the deadline was not met."
        app.save()
        try:
            from django.core.mail import EmailMessage
            from django.conf import settings
            msg = EmailMessage(
                subject=f"Offer Expired: {app.internship.title}",
                body=f"Dear {app.student.first_name or app.student.username},\n\nYour offer for {app.internship.title} at {app.internship.company.username} has automatically expired because the deadline to accept was not met.\n\nBest,\nInternship Portal Team",
                from_email=f"Internship Portal <{getattr(settings, 'EMAIL_HOST_USER', 'noreply@internshipportal.com')}>",
                to=[app.gmail_account or app.student.email]
            )
            msg.send(fail_silently=True)
        except Exception:
            pass

@login_required(login_url='login')
def student_dashboard(request):
    # Admin users go to admin panel
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'student':
        return redirect('index')
        
    check_expired_offers()
    
    internships = Internship.objects.all()
    applications = Application.objects.filter(student=request.user)
    already_applied = [app.internship for app in applications]
    total_applications = applications.count()
    shortlisted = applications.filter(status='shortlisted').count()
    selected = applications.filter(status='selected').count()
    import datetime
    today = datetime.date.today()
    has_accepted = applications.filter(status='accepted').exists()

    context = {
        'internships': internships,
        'applications': applications,
        'already_applied': already_applied,
        'total_applications': total_applications,
        'shortlisted': shortlisted,
        'selected': selected,
        'has_accepted': has_accepted,
        'today': today
    }
    return render(request, 'student_dashboard.html', context)

@login_required(login_url='login')
def company_dashboard(request):
    # Admin users go to admin panel
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'company':
        return redirect('index')
        
    check_expired_offers()
    
    internships = Internship.objects.filter(company=request.user)
    applications = Application.objects.filter(internship__company=request.user)
    total_internships = internships.count()
    total_applications = applications.count()
    total_selected = applications.filter(status='selected').count()
    pending_applications = applications.filter(status='applied').count()
    context = {
        'internships': internships,
        'applications': applications,
        'total_internships': total_internships,
        'total_applications': total_applications,
        'total_selected': total_selected,
        'pending_applications': pending_applications
    }
    return render(request, 'company_dashboard.html', context)

# Create your views here.
