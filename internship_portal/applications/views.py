from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from internships.models import Internship
from .models import Application

@login_required(login_url='login')
def apply_internship(request, id):
    # Admin users go to admin panel
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'student':
        return redirect('index')
    internship = Internship.objects.get(id=id)
    # Check if student has already accepted an offer
    if Application.objects.filter(student=request.user, status='accepted').exists():
        from django.contrib import messages
        messages.error(request, "You have already accepted an internship and cannot apply to others.")
        return redirect('student_dashboard')
        
    internship = Internship.objects.get(id=id)
    
    # Check deadline
    import datetime
    if datetime.date.today() > internship.deadline:
        from django.contrib import messages
        messages.error(request, "The deadline for this internship has passed.")
        return redirect('student_dashboard')

    # Check if already applied
    if Application.objects.filter(student=request.user, internship=internship).exists():
        return redirect('student_dashboard')
    if request.method == 'POST':
        gmail_account = request.POST.get('gmail_account')
        phone_number = request.POST.get('phone_number')
        college = request.POST.get('college')
        try:
            degree_cgpa = float(request.POST.get('degree_cgpa', 0))
            puc_diploma_percentage = float(request.POST.get('puc_diploma_percentage', 0))
            sslc_percentage = float(request.POST.get('sslc_percentage', 0))
        except ValueError:
            degree_cgpa = puc_diploma_percentage = sslc_percentage = 0.0
            
        error_msg = None
        if internship.min_cgpa > 0 and degree_cgpa < internship.min_cgpa:
            error_msg = f"To apply for this internship your Degree CGPA should be min {internship.min_cgpa}."
        elif internship.min_puc_diploma_percentage > 0 and puc_diploma_percentage < internship.min_puc_diploma_percentage:
            error_msg = f"To apply for this internship your PUC/Diploma percentage should be min {internship.min_puc_diploma_percentage}."
        elif internship.min_sslc_percentage > 0 and sslc_percentage < internship.min_sslc_percentage:
            error_msg = f"To apply for this internship your SSLC percentage should be min {internship.min_sslc_percentage}."
            
        if error_msg:
            from django.contrib import messages
            messages.error(request, error_msg)
            return render(request, 'apply_internship.html', {'internship': internship, 'error': error_msg})
            
        Application.objects.create(
            student=request.user,
            internship=internship,
            gmail_account=gmail_account,
            phone_number=phone_number,
            college=college,
            degree_cgpa=degree_cgpa,
            puc_diploma_percentage=puc_diploma_percentage,
            sslc_percentage=sslc_percentage
        )
        
        try:
            from django.core.mail import EmailMessage
            from django.conf import settings
            msg = EmailMessage(
                subject=f"Application Received: {internship.title}",
                body=f"Dear {request.user.first_name or request.user.username},\n\nYou have successfully applied for the {internship.title} internship at {internship.company.username}. The company will contact you at {gmail_account} about the next meetings or interviews.\n\nBest,\nInternship Portal Team",
                from_email=f"Internship Portal <{getattr(settings, 'EMAIL_HOST_USER', 'noreply@internshipportal.com')}>",
                to=[gmail_account],
                reply_to=[internship.company.email] if internship.company.email else []
            )
            msg.send(fail_silently=True)
        except Exception as e:
            pass
            
        from django.contrib import messages
        messages.success(request, "Successfully applied for the internship!")
        return redirect("student_dashboard")
        
    return render(request, 'apply_internship.html', {'internship': internship})

@login_required(login_url='login')
def update_status(request, id, status):
    # Admin users go to admin panel
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'company':
        return redirect('index')
    application = Application.objects.get(id=id)
    if application.internship.company != request.user:
        return redirect('company_dashboard')
        
    if application.status == status:
        from django.contrib import messages
        messages.warning(request, f"Application is already {status}.")
        return redirect('company_dashboard')
        
    if application.status in ['accepted', 'rejected', 'withdrawn']:
        from django.contrib import messages
        messages.warning(request, f"Cannot modify application. It is already {application.status}.")
        return redirect('company_dashboard')
        
    if application.status == 'selected' and status == 'shortlisted':
        from django.contrib import messages
        messages.warning(request, "Application is already selected. You cannot downgrade it to shortlisted.")
        return redirect('company_dashboard')
        
    if status in ['shortlisted', 'selected', 'rejected']:
        if request.method == 'POST':
            custom_message = request.POST.get('custom_message', '')
            if status == 'rejected':
                application.rejection_reason = custom_message
                
            if status == 'selected':
                offer_deadline_str = request.POST.get('offer_deadline')
                if offer_deadline_str:
                    from django.utils.dateparse import parse_datetime
                    application.offer_deadline = parse_datetime(offer_deadline_str)
                    
            application.status = status
            application.save()
            try:
                from django.core.mail import EmailMessage
                from django.conf import settings
                email_target = application.gmail_account or application.student.email
                company = application.internship.company
                
                if status == 'rejected':
                    subject = f"Update on your application for {application.internship.title}"
                    body = f"Dear {application.student.first_name or application.student.username},\n\nWe regret to inform you that your application for {application.internship.title} at {company.username} has been rejected.\n\nReason for Rejection:\n{custom_message}\n\nThank you for your interest.\n\nBest,\nInternship Portal Team"
                else:
                    subject = f"Good news! Update on your application for {application.internship.title}"
                    body = f"Dear {application.student.first_name or application.student.username},\n\nYour application for {application.internship.title} at {company.username} has been {status}!\n\nMessage from the company:\n{custom_message}\n"
                    if status == 'selected' and application.offer_deadline:
                        from django.utils.timezone import localtime
                        deadline_str = localtime(application.offer_deadline).strftime('%B %d, %Y at %I:%M %p')
                        body += f"\nIMPORTANT: You must accept this offer by {deadline_str}, otherwise it will automatically expire.\n"
                    body += "\nBest,\nInternship Portal Team"
                    
                msg = EmailMessage(
                    subject=subject,
                    body=body,
                    from_email=f"{company.username} via Internship Portal <{getattr(settings, 'EMAIL_HOST_USER', 'noreply@internshipportal.com')}>",
                    to=[email_target],
                    reply_to=[company.email] if company.email else []
                )
                msg.send(fail_silently=False)
            except Exception as e:
                print(f"Error sending email: {e}")
                
            from django.contrib import messages
            messages.success(request, f"Application {status} and email sent to {application.student.username}")
            return redirect('company_dashboard')
        else:
            return render(request, 'send_status_email.html', {'application': application, 'status': status})
            
    application.status = status
    application.save()
    return redirect('company_dashboard')

# Create your views here.

@login_required(login_url='login')
def accept_offer(request, application_id):
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin:index')
    if not hasattr(request.user, 'role') or request.user.role != 'student':
        return redirect('index')
        
    application = Application.objects.get(id=application_id)
    
    # Ensure it belongs to the student and is offered ('selected')
    if application.student != request.user or application.status != 'selected':
        return redirect('student_dashboard')

    # Validate they haven't accepted another already
    if Application.objects.filter(student=request.user, status='accepted').exists():
        from django.contrib import messages
        messages.error(request, "You have already accepted an internship offer.")
        return redirect('student_dashboard')

    # 1. Accept this offer
    application.status = 'accepted'
    application.save()

    # 2. Auto-withdraw other active applications
    other_applications = Application.objects.filter(student=request.user).exclude(id=application.id)
    for other_app in other_applications:
        if other_app.status in ['applied', 'shortlisted', 'selected']:
            other_app.status = 'withdrawn'
            other_app.save()
            
            # Send notification email to the company
            try:
                from django.core.mail import EmailMessage
                from django.conf import settings
                company = other_app.internship.company
                student_name = request.user.first_name or request.user.username
                msg = EmailMessage(
                    subject=f"Application Withdrawn: {other_app.internship.title}",
                    body=f"Dear {company.username},\n\nThe student {student_name} has withdrawn their application for the {other_app.internship.title} internship as they have accepted an offer elsewhere.\n\nBest,\nInternship Portal Team",
                    from_email=f"Internship Portal <{getattr(settings, 'EMAIL_HOST_USER', 'noreply@internshipportal.com')}>",
                    to=[company.email],
                    reply_to=[application.student.email] if application.student.email else []
                )
                msg.send(fail_silently=True)
            except Exception as e:
                print(f"Error sending withdrawal email: {e}")

    from django.contrib import messages
    messages.success(request, f"You have successfully accepted the offer for {application.internship.title}! Your other applications have been withdrawn.")
    return redirect('student_dashboard')
