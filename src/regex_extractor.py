import re


def extract_email(text):
    """
    Extract email address from resume text.
    """

    pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    emails = re.findall(pattern, text)

    if emails:
        return emails[0]

    return None


def extract_phone_number(text):
    """
    Extract Indian or general phone number from resume text.
    """

    pattern = r"(\+91[\s-]?\d{10}|\+91[\s-]?\d{5}[\s-]?\d{5}|\d{10}|\d{5}[\s-]?\d{5})"

    phone_numbers = re.findall(pattern, text)

    if phone_numbers:
        return phone_numbers[0]

    return None


def extract_linkedin(text):
    """
    Extract LinkedIn profile URL from resume text.
    """

    pattern = r"(https?://)?(www\.)?linkedin\.com/in/[a-zA-Z0-9-_/]+"

    matches = re.findall(pattern, text)

    if matches:
        full_pattern = r"(https?://)?(www\.)?linkedin\.com/in/[a-zA-Z0-9-_/]+"
        urls = re.finditer(full_pattern, text)

        for url in urls:
            return url.group()

    return None


def extract_github(text):
    """
    Extract GitHub profile URL from resume text.
    """

    pattern = r"(https?://)?(www\.)?github\.com/[a-zA-Z0-9-_/]+"

    matches = re.findall(pattern, text)

    if matches:
        full_pattern = r"(https?://)?(www\.)?github\.com/[a-zA-Z0-9-_/]+"
        urls = re.finditer(full_pattern, text)

        for url in urls:
            return url.group()

    return None


def extract_experience(text):
    """
    Extract years of experience from resume text.
    Example:
    1.6 years of experience
    2 years experience
    3+ years
    """

    pattern = r"(\d+\.?\d*)\+?\s*(years|year|yrs|yr)\s*(of)?\s*(experience|exp)?"

    matches = re.findall(pattern, text.lower())

    if matches:
        return matches[0][0] + " years"

    return None


def extract_basic_details(text):
    """
    Extract all basic details using regex.
    """

    details = {
        "email": extract_email(text),
        "phone": extract_phone_number(text),
        "linkedin": extract_linkedin(text),
        "github": extract_github(text),
        "experience": extract_experience(text)
    }

    return details