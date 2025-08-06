from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SSBLoanCalculation
from .forms import SSBLoanCalculationForm

def ssb_calculator(request):
    if request.method == 'POST':
        form = SSBLoanCalculationForm(request.POST)
        if form.is_valid():
            calculation = form.save()
            return render(request, 'ssb_loans/result.html', {'calculation': calculation})
    else:
        form = SSBLoanCalculationForm()
    
    recent_calculations = SSBLoanCalculation.objects.order_by('-created_at')[:5]
    return render(request, 'ssb_loans/calculator.html', {
        'form': form,
        'recent_calculations': recent_calculations
    })

def ssb_history(request):
    calculations = SSBLoanCalculation.objects.order_by('-created_at')
    return render(request, 'ssb_loans/history.html', {'calculations': calculations})
