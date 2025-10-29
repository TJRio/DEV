import openpyxl

def extract_data_from_excel(file_path):
    """
    Extracts financial data from a given Excel file path.
    Specifically designed for the 'COMPTE DE RESULTAT' document format.
    """
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active

    extracted_data = []

    # The data rows we are interested in are identified by the reference codes.
    # Based on the provided image '1.png', excluding summary codes (starting with 'X')
    ref_codes = [
        'TA', 'RA', 'RB', 'TB', 'TC', 'TD', 'TE', 'TF', 'TG',
        'TH', 'TI', 'RC', 'RD', 'RE', 'RF', 'RG', 'RH', 'RI', 'RJ',
        'XK', 'TJ', 'TK', 'TL', 'TM', 'RN', 'TN', 'TO', 'RO', 'RP',
        'RQ', 'RS'
    ]

    # Find the starting row. This is a simple approach assuming the format is consistent.
    start_row = 0
    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value == 'TA':
            start_row = row
            break

    if start_row == 0:
        # If we didn't find the start, we can't proceed.
        return []

    # Iterate through the rows and extract data
    for i, row in enumerate(sheet.iter_rows(min_row=start_row, values_only=True)):
        ref = row[0]
        if ref in ref_codes:
            label = row[1]
            note = row[2] if row[2] else '-'
            net_current = row[3] if row[3] else 0.0
            net_previous = row[4] if row[4] else 0.0

            extracted_data.append({
                'reference_code': ref,
                'label_fr': label,
                'note': note,
                'net_value_current_year': net_current,
                'net_value_previous_year': net_previous,
            })

    return extracted_data
