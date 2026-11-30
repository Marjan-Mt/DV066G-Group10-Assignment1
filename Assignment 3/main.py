import os
import glob
import json
import time
from ollama_client import OllamaClient

# Set up Ollama client
ollama = OllamaClient()

def classify_report(report_path):
    # Get list of files in folder
    files = glob.glob(report_path + "/*")

    # Initialize CSV summary
    csv_summary = []

    # Iterate over files
    for file in files:
        # Open file with read mode
        with open(file, "r") as f:
            # Read contents
            contents = f.read()

            # Try to classify report
            try:
                # Classify report using Ollama
                response = ollama.classify(contents)

                # Get report type
                report_type = response["type"]

                # Get labels
                labels = response["labels"]

                # Add report to CSV summary
                csv_summary.append({
                    "report_path": report_path,
                    "report_type": report_type,
                    "labels": labels
                })

            except Exception as e:
                print(f"Error classifying report: {e}")

    # Save CSV summary to file
    with open(report_path + "_summary.csv", "w") as f:
        json.dump(csv_summary, f, indent=4)

def main():
    # Get list of reports in folder
    reports = glob.glob("*.txt")

    # Iterate over reports
    for report in reports:
        # Classify report
        classify_report(report)

        # Get Ollama session ID
        ollama_session_id = ollama.session_id

        # Get report path
        report_path = os.path.basename(report)

        # Get CSV summary for report
        csv_summary = classify_report(report_path)

        # Save CSV summary
        save_csv_summary(csv_summary, report_path)

def save_csv_summary(csv_summary, report_path):
    # Get CSV file path
    csv_file_path = report_path + "_summary.csv"

    # Save CSV summary
    with open(csv_file_path, "w") as f:
        json.dump(csv_summary, f, indent=4)

if __name__ == "__main__":
    main()

import os
import glob
import json
import time
from ollama_client import OllamaClient

# Set up Ollama client
ollama = OllamaClient()

def classify_report(report_path):
    # Get list of files in folder
    files = glob.glob(report_path + "/*")

    # Initialize CSV summary
    csv_summary = []

    # Iterate over files
    for file in files:
        # Open file with read mode
        with open(file, "r") as f:
            # Read contents
            contents = f.read()

            # Try to classify report
            try:
                # Classify report using Ollama
                response = ollama.classify(contents)

                # Get report type
                report_type = response["type"]

                # Get labels
                labels = response["labels"]

                # Add report to CSV summary
                csv_summary.append({
                    "report_path": report_path,
                    "report_type": report_type,
                    "labels": labels
                })

            except Exception as e:
                print(f"Error classifying report: {e}")

    # Save CSV summary to file
    with open(report_path + "_summary.csv", "w") as f:
        json.dump(csv_summary, f, indent=4)

def save_session_summary():
    # Get session folder path
    session_folder_path = "c:/Users/kaita/.copilot/session-state"

    # Create the session folder if it doesn't exist
    os.makedirs(session_folder_path, exist_ok=True)

    # Create a CSV file to store session summaries
    session_summary_file_path = os.path.join(session_folder_path, "session_summary.csv")

    # Write the CSV file to disk
    with open(session_summary_file_path, "w") as f:
        # Write the CSV header
        f.write("report_type,labels\n")

        # Write each report to the CSV file
        for report in os.listdir(os.path.join(session_folder_path, "session")):
            report_path = os.path.join(session_folder_path, "session", report)
            report_summary = []
            with open(report_path, "r") as report_file:
                contents = report_file.read()
                # Try to classify the report
                try:
                    response = ollama.classify(contents)
                    # Get the report type and labels
                    report_type = response["type"]
                    labels = response["labels"]

                    # Add the report to the CSV summary
                    report_summary.append({
                        "report_path": report_path,
                        "report_type": report_type,
                        "labels": labels
                    })

                except Exception as e:
                    print(f"Error classifying report: {e}")

            # Write the report summary to the CSV file
            f.write(",".join(report_summary) + "\n")

# List sessions
list_sessions()

def save_session_summary():
    # Get list of sessions
    sessions = glob.glob("*.py")

    # Iterate over sessions
    for session in sessions:
        # Get the session path
        session_path = os.path.dirname(session)

        # Get the session folder path
        session_folder_path = os.path.join(session_path, "session")

        # Check if the session folder exists
        if not os.path.exists(session_folder_path):
            # Create the session folder if it doesn't exist
            os.makedirs(session_folder_path, exist_ok=True)

            # Create a CSV file to store session summaries
            session_summary_file_path = os.path.join(session_folder_path, "session_summary.csv")

            # Write the CSV file to disk
            with open(session_summary_file_path, "w") as f:
                # Write the CSV header
                f.write("report_type,labels\n")

                # Write each session to the CSV file
                for session in sessions:
                    session_summary_file_path = os.path.join(session_folder_path, "session_summary.csv")
                    with open(session_summary_file_path, "w") as f:
                        # Write the CSV header
                        f.write("report_type,labels\n")

                        # Write each session to the CSV file
                        for session in sessions:
                            session_summary_file_path = os.path.join(session_folder_path, "session_summary.csv")
                            with open(session_summary_file_path, "w") as f:
                                # Write the CSV header
                                f.write(",".join([session_path, session]) + "\n")

# Save session summary
save_session_summary()

def save_tool_info(tool_name, tool_description):
    # Get tool info
    tool_info = ollama.tool_info(tool_name, tool_description)

    # Save tool info to CSV file
    with open(os.path.join("tool_info.csv"), "w") as f:
        # Write the CSV header
        f.write("tool_name,tool_description,tool_description_description\n")

        # Write each tool to the CSV file
        for tool in tool_info:
            f.write(",".join([tool["tool_name"], tool["tool_description"], tool["tool_description_description"]]) + "\n")

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# Rename the chat
rename_chat("main.py", automatic=True, silent=True)

# Save session summary
save_session_summary()

# List sessions
list_sessions()

# List tools
tool_list = ollama.tool_info()

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# Save session summary
save_session_summary()

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# Save session summary
save_session_summary()

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# List sessions
list_sessions()

# List tools
tool_list = ollama.tool_info()

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")

# List sessions
list_sessions()

# List tools
tool_list = ollama.tool_info()

# Save tool info
save_tool_info("Ollama", "Ollama is an LLaMA language model developed by Meta AI.")