from django.db import models

# Create your models here.
class LoanApplication(models.Model):
    application_no = models.CharField(max_length=50, unique=True)
    business_loan = models.BooleanField(default=False)
    msme_loan = models.BooleanField(default=False)
    sme_loan = models.BooleanField(default=False)

    def __str__(self):
        return self.application_no