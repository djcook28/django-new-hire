from django.shortcuts import render
from django.contrib import messages
from django.core.mail import EmailMessage
from .forms import ApplicationForm
from .models import Form

def index(request):
    if request.method == "POST":
        # instantiates the form to the index request data
        form = ApplicationForm(request.POST)

        if form.is_valid():
            # grab values from the application form
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            start_date = form.cleaned_data['start_date']
            current_occupation = form.cleaned_data['current_occupation']

            Form.objects.create(first_name=first_name, last_name=last_name, email=email,
                                start_date=start_date, current_occupation=current_occupation)

            messages.success(request, 'Your application has been submitted!')

            email_subject = "Application submitted successfully"
            email_body = f"""
            Dear {first_name} {last_name},
            
            Your email application was received and will be reviewed shortly.
            We will reach out regarding next steps.
            
            Thank you
            """

            email_message = EmailMessage(email_subject, email_body, to=[email])
            email_message.send()

    def about(request):
        return render(request, "about.html")

    return render(request,"index.html")