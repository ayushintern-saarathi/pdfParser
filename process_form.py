import csv
import json
import re
from bs4 import BeautifulSoup

def make_safe_name(text):
    # Convert to lowercase, replace spaces/symbols with underscores
    return re.sub(r'\W+', '_', text.strip().lower())

def process_html_file(file_path, output_html='modified_form.html', csv_log='field_log.csv'):
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')

    field_log = []
    json_output = {}

    for input_tag in soup.find_all('input'):
        field_name = input_tag.get('data-field-name')
        if field_name:
            safe_name = make_safe_name(field_name)

            # Set name attribute
            input_tag['name'] = safe_name

            # Add Django variable value
            input_tag['value'] = f"{{{{ {safe_name} }}}}"

            # Log
            field_log.append((field_name, safe_name))
            json_output[safe_name] = ""

    # Save updated HTML
    with open(output_html, 'w', encoding='utf-8') as f:
        f.write(str(soup))

    # Save CSV log
    with open(csv_log, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['data-field-name', 'name'])
        writer.writerows(field_log)

    # Return JSON dict
    return json_output

# Usage
if __name__ == "__main__":
    html_path = 'sample_form.html'  # your input file
    result = process_html_file(html_path)
    
    with open('fields.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)

    print("✅ Done! Check modified_form.html, field_log.csv, and fields.json.")
