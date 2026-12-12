from django.shortcuts import render, redirect
from .forms import ReportForm
from django.contrib import messages
from .models import Report

def home(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'reports': reports})

def report_problem(request):
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your report has been submitted successfully!')
            return redirect('home')
    else:
        form = ReportForm()

    return render(request, 'report_form.html', {'form': form})