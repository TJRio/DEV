import os
import openpyxl
from django.test import SimpleTestCase
from .extractor import extract_data_from_excel

class DataExtractionTest(SimpleTestCase):
    def setUp(self):
        """Set up a mock Excel file for testing."""
        self.workbook = openpyxl.Workbook()
        self.sheet = self.workbook.active
        self.sheet.title = 'COMPTE DE RESULTAT'

        # Add some headers and empty rows to simulate a real document
        self.sheet.cell(row=1, column=1).value = 'COMPTE DE RESULTAT'
        self.sheet.cell(row=5, column=1).value = 'REF'
        self.sheet.cell(row=5, column=2).value = 'LIBELLES'
        self.sheet.cell(row=5, column=3).value = 'NOTE'
        self.sheet.cell(row=5, column=4).value = 'EXERCICE AU 31/12/N'
        self.sheet.cell(row=5, column=5).value = 'EXERCICE AU 31/12/N-1'

        # Add mock data rows based on the '1.png' image
        mock_data = [
            ('TA', 'Vente de marchandises', '21', 1000.50, 950.25),
            ('RA', 'Achat de marchandises', '22', -500.00, -450.75),
            ('XB', 'CHIFFRE D\'AFFAIRES (A+B+C+D)', '', 1500.50, 1400.00), # Example of a summary row
            ('TC', 'Travaux, services vendus', '21', 200.00, 180.00),
        ]

        # Start writing data from row 6
        for row_idx, data_row in enumerate(mock_data, start=6):
            for col_idx, cell_value in enumerate(data_row, start=1):
                self.sheet.cell(row=row_idx, column=col_idx).value = cell_value

        # Save the mock workbook to a temporary file
        self.temp_file_path = 'test_compte_de_resultat.xlsx'
        self.workbook.save(self.temp_file_path)

    def tearDown(self):
        """Clean up the temporary file."""
        if os.path.exists(self.temp_file_path):
            os.remove(self.temp_file_path)

    def test_data_extraction(self):
        """Test the extract_data_from_excel function."""
        extracted_data = extract_data_from_excel(self.temp_file_path)

        # We expect 3 data points to be extracted (TA, RA, TC).
        # The summary row (XB) should be ignored by the current logic.
        self.assertEqual(len(extracted_data), 3)

        # Check the first data point (TA)
        first_point = extracted_data[0]
        self.assertEqual(first_point['reference_code'], 'TA')
        self.assertEqual(first_point['label_fr'], 'Vente de marchandises')
        self.assertEqual(first_point['note'], '21')
        self.assertEqual(first_point['net_value_current_year'], 1000.50)
        self.assertEqual(first_point['net_value_previous_year'], 950.25)

        # Check the second data point (RA)
        second_point = extracted_data[1]
        self.assertEqual(second_point['reference_code'], 'RA')
        self.assertEqual(second_point['net_value_current_year'], -500.00)

        # Check the third data point (TC)
        third_point = extracted_data[2]
        self.assertEqual(third_point['reference_code'], 'TC')
        self.assertEqual(third_point['label_fr'], 'Travaux, services vendus')
