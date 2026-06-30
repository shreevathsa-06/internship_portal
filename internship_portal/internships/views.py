
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Internship

@login_required(login_url='login')
def post_internship(request):
    # Admin users go to admin panel
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'company':
        return redirect('index')
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        stipend = request.POST['stipend']
        location = request.POST['location']
        deadline = request.POST['deadline']
        min_cgpa = request.POST.get('min_cgpa', 0)
        min_puc_diploma_percentage = request.POST.get('min_puc_diploma_percentage', 0)
        min_sslc_percentage = request.POST.get('min_sslc_percentage', 0)
        Internship.objects.create(
            company=request.user,
            title=title,
            description=description,
            stipend=stipend,
            location=location,
            deadline=deadline,
            min_cgpa=min_cgpa,
            min_puc_diploma_percentage=min_puc_diploma_percentage,
            min_sslc_percentage=min_sslc_percentage
        )
        return redirect('company_dashboard')
    return render(request, 'post_internship.html')

@login_required(login_url='login')
def edit_internship(request, id):
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'company':
        return redirect('index')
        
    internship = Internship.objects.get(id=id)
    if internship.company != request.user:
        return redirect('company_dashboard')
        
    if request.method == 'POST':
        internship.title = request.POST['title']
        internship.description = request.POST['description']
        internship.stipend = request.POST['stipend']
        internship.location = request.POST['location']
        internship.deadline = request.POST['deadline']
        internship.min_cgpa = request.POST.get('min_cgpa', 0)
        internship.min_puc_diploma_percentage = request.POST.get('min_puc_diploma_percentage', 0)
        internship.min_sslc_percentage = request.POST.get('min_sslc_percentage', 0)
        internship.save()
        from django.contrib import messages
        messages.success(request, 'Internship updated successfully!')
        return redirect('company_dashboard')
        
    return render(request, 'edit_internship.html', {'internship': internship})

def internship_list(request):
    internships = Internship.objects.all()
    return render(request, 'internship_list.html', {'internships': internships})
