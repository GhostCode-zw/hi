from django.contrib import admin
from .models import SSBLoanCalculation

@admin.register(SSBLoanCalculation)
class SSBLoanCalculationAdmin(admin.ModelAdmin):
    list_display = ['amount', 'tenure', 'interest_rate', 'monthly_installment', 'created_at']
    list_filter = ['tenure', 'created_at']
    readonly_fields = ['interest_rate', 'monthly_installment', 'created_at']
