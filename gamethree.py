import re

def extract_emails(input_file, output_file):
    try:
        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()

        # Regex pattern to match email addresses
        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        emails = re.findall(email_pattern, text)

        # Remove duplicates while preserving order
        unique_emails = list(dict.fromkeys(emails))

        with open(output_file, "w", encoding="utf-8") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print(f"Found {len(unique_emails)} unique email(s). Saved to '{output_file}'.")
        for email in unique_emails:
            print(f"  - {email}")

    except FileNotFoundError:
        print(f"Error: '{input_file}' not found. Please make sure the file exists.")

if __name__ == "__main__":
    extract_emails("sample_input.txt", "extracted_emails.txt")