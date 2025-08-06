from django.shortcuts import render, redirect
from django.contrib import messages
from .models import PensionCalculation
from .forms import PensionCalculationForm

def pension_calculator(request):
    if request.method == 'POST':
        form = PensionCalculationForm(request.POST)
        if form.is_valid():
            calculation = form.save()
            return render(request, 'pensions/result.html', {'calculation': calculation})
    else:
        form = PensionCalculationForm()
    
    recent_calculations = PensionCalculation.objects.order_by('-created_at')[:5]
    return render(request, 'pensions/calculator.html', {
        'form': form,
        'recent_calculations': recent_calculations
    })

def pension_history(request):
    calculations = PensionCalculation.objects.order_by('-created_at')
    return render(request, 'pensions/history.html', {'calculations': calculations})
