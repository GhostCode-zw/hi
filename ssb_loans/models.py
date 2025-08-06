from django.db import models

class SSBLoanCalculation(models.Model):
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    tenure = models.IntegerField()  # in months
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    monthly_installment = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        # Calculate interest rate based on tenure
        if self.tenure == 1:
            self.interest_rate = 25.0
        elif 2 <= self.tenure <= 6:
            self.interest_rate = 15.0
        elif 7 <= self.tenure <= 12:
            self.interest_rate = 13.0
        else:
            self.interest_rate = 13.0  # default for > 12 months
        
        # Calculate monthly installment using the formula
        # installments = ((1 + (interest + tenure)) * amount) / tenure
        interest_decimal = self.interest_rate / 100
        installment = ((1 + (interest_decimal * self.tenure)) * float(self.amount)) / self.tenure
        
        # Don't round up for SSB loans - keep exact decimal
        self.monthly_installment = round(installment, 2)
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"SSB Loan: ${self.amount} for {self.tenure} months"
