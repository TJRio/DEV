from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255)
    registration_number = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class FinancialDocument(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    document_type = models.CharField(max_length=100)
    year = models.IntegerField()
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.document_type} for {self.company.name} ({self.year})"

class FinancialDataPoint(models.Model):
    document = models.ForeignKey(FinancialDocument, on_delete=models.CASCADE)
    reference_code = models.CharField(max_length=10)
    label_fr = models.CharField(max_length=255)
    label_en = models.CharField(max_length=255, blank=True, null=True)
    note = models.CharField(max_length=50, blank=True, null=True)
    net_value_current_year = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    net_value_previous_year = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.reference_code} - {self.label_fr}"
