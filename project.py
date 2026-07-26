import csv
import phonenumbers
import re
import sys
from phonenumbers import NumberParseException


def main():
    """Read incoming user data file and sort them to clean and bad data for business database.

    Read:
        incoming_data.csv

    Write to:
        clean_data.csv
        bad_data.csv

    If file is not found, it must be flagged as an error.
    """
    try:
        with open("incoming_data.csv", "r") as incoming, open("clean_data.csv", "w") as clean, open("bad_data.csv", "w") as bad:
            # Read user input data from incoming_data.csv
            reader = csv.DictReader(incoming)

            # Create clean, bad DictWriter object and write headers to clean_data.csv, bad_data.csv respectively
            clean_writer = csv.DictWriter(clean, fieldnames=["Name", "Email", "Phone_Number"])
            clean_writer.writeheader()
            bad_writer = csv.DictWriter(
                bad, fieldnames=["Error_Reason", "Submitted_Name", "Submitted_Email", "Submitted_Phone"])
            bad_writer.writeheader()

            process_file(reader, clean_writer, bad_writer)
    except FileNotFoundError:
        sys.exit("Program terminated. Reason: File doesn't exist.")


def process_file(reader, clean_writer, bad_writer):
    """Process by iterating over each user data line, sort and write into clean and bad data files.

    "row_errors" list:
        Accumulate all error reasons in list type into list.

    If "row_errors":
        contains no error, goes to clean_writer object,
        otherwise, goes to bad_writer object.
    """
    # Loop through each line and work with "name", "email" and "phone" values
    for line in reader:
        # Get user's name, email and phone number by unpacking
        name, raw_name, name_reason = validate_name(line["name"])
        email, raw_email, email_reason = validate_email(line["email"])
        phone, raw_phone, phone_reason = validate_phone(line["phone"])

        row_errors = []
        # Add all error reasons to "row_errors" (empty list returns no element)
        row_errors.extend(name_reason + email_reason + phone_reason)

        # Check if "row_errors" list contains error reasons
        if not row_errors:  # Contains no error reasons (empty string) -> Passed
            clean_writer.writerow(
                {"Name": name, "Email": email, "Phone_Number": phone})
        else:               # Contains error reasons -> Failed
            bad_writer.writerow(
                {"Error_Reason": "/".join(row_errors), "Submitted_Name": raw_name, "Submitted_Email": raw_email, "Submitted_Phone": raw_phone})


def validate_name(name):
    """Standardize human names for business correspondence.

    Clean up whitespaces at both ends of the text.
    Convert the names into standard title casing (where the first letter of each word is capitalized).
    If a name is completely empty or contains numeric digits or not only alphabetic characters, it must be flagged as an error.
    """
    reasons = []
    # Reason variables
    name_missing = "NAME_MISSING"
    name_not_all_chars = "NAME_NOT_ALL_CHARS"

    raw_name = name
    name = name.strip().lower().title()

    # Name is empty or contains whitespaces only
    if not name or name.isspace():
        reasons.append(name_missing)
    # Name doesn't contain only alphabetic characters
    elif not all(word.isalpha() for word in name.split(" ")):
        reasons.append(name_not_all_chars)

    return (name, raw_name, reasons)


def validate_email(email):
    """Verify that an email address follows correct internet syntax rules before a business attempts to send a message.

    Use pattern-matching rules to ensure:
        the text contains a username,
        an @ symbol,
        a domain name,
        a valid three- or two-letter top-level domain suffix.

    Accidental uppercase letters should be completely lowered.
    If the structure is broken, it must be flagged as an error.
    """
    reasons = []
    # Reason variables
    invalid_email_format = "INVALID_EMAIL_FORMAT"

    raw_email = email

    pattern = r"^[A-Za-z0-9\._+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-])*\.[A-Za-z]{2,}$"
    # Check if email address matches the pattern format
    if not re.search(pattern, email):
        # Return email in lowercase for accidental uppercase letters in email address
        reasons.append(invalid_email_format)

    return (email.lower(), raw_email, reasons)


def validate_phone(phone):
    """Convert messy international phone numbers into a pure string of digits and filter out obvious fakes.

    Use Google's "phonenumbers" library to:
        Parse phone numbers
        Check if phone numbers have valid length according to their country code
        Check if phone numbers exist

    Return phone numbers formatted in E.164.
    If phone number is invalid, it must be flagged as an error.
    """
    reasons = []
    # Reason variables
    invalid_phone_number = "INVALID_PHONE_NUMBER"

    raw_phone = phone

    try:
        # Parsing user phone number
        parsed_number = phonenumbers.parse(phone, None)
        # Check if phone number has valid length and exists
        if phonenumbers.is_possible_number(parsed_number) and phonenumbers.is_valid_number(parsed_number):
            # Return phone number formatted in E.164
            phone = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
            return (phone, raw_phone, [])
        else:
            reasons.append(invalid_phone_number)
            return (phone, raw_phone, reasons)
    except NumberParseException:
        reasons.append(invalid_phone_number)
        return (phone, raw_phone, reasons)


if __name__ == "__main__":
    main()
