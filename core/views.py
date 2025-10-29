from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db import transaction
from .forms import UploadFileForm
from .models import Company, FinancialDocument, FinancialDataPoint
from .extractor import extract_data_from_excel

@transaction.atomic
def upload_file(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']

            # For this phase, we'll create/get a dummy company.
            # In the future, this would be selected by the admin.
            company, _ = Company.objects.get_or_create(
                name="Dummy Company",
                defaults={'registration_number': 'DUMMY-12345'}
            )

            # We'll also assume a document type and year for now.
            financial_doc = FinancialDocument.objects.create(
                company=company,
                document_type="COMPTE DE RESULTAT",
                year=2023, # This should be extracted from the doc in the future
                file=uploaded_file
            )

            # Now, extract the data from the saved file
            extracted_data = extract_data_from_excel(financial_doc.file.path)

            # Save the extracted data points to the database
            for data_point in extracted_data:
                FinancialDataPoint.objects.create(
                    document=financial_doc,
                    reference_code=data_point['reference_code'],
                    label_fr=data_point['label_fr'],
                    note=data_point['note'],
                    net_value_current_year=data_point['net_value_current_year'],
                    net_value_previous_year=data_point['net_value_previous_year'],
                )

            return HttpResponseRedirect(reverse('upload_success'))
    else:
        form = UploadFileForm()
    return render(request, 'upload.html', {'form': form})

def upload_success(request):
    return render(request, 'upload_success.html')
