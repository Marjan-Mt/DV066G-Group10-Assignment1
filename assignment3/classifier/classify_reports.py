import os
import csv
from LLMcalls import chat_ollama, add_to_csv

reports_dir = "reports"
summary_file = "summary.csv"

# Check if reports directory exists
if not os.path.exists(reports_dir):
    print(f"Reports directory {reports_dir} does not exist.")
    exit()

# List all .txt files in reports
report_files = [f for f in os.listdir(reports_dir) if f.endswith('.txt')]

# Initialize summary CSV
with open(summary_file, 'w', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['Report Name', 'Category', 'Confidence'])

for report_file in report_files:
    report_path = os.path.join(reports_dir, report_file)
    with open(report_path, 'r') as report:
        report_content = report.read()

    # Generate classification prompt
    prompt = "\nClassify the following report into one of the following categories: bugs, questions, or petitions for new features.\n\nReport:\n" + report_content + "\n\nYour response should be a JSON object with the following fields:\n- category: one of "bugs", "questions", "petitions"\n- confidence: a number between 0 and 1 (e.g., 0.85)\n"
    # Call Ollama with gemma3:1b model
    result, elapsed = chat_ollama('gemma3:1b', prompt, verbose=False)

    # Parse the result
    try:
        response = eval(result)
        category = response['category']
        confidence = response['confidence']
    except:
        category = "unknown"
        confidence = 0.0

    # Add to CSV
    add_to_csv(summary_file, [report_file, category, confidence], new=False)
