# ==========================================
# CYBERSHIELD AI
# URL FEATURE EXTRACTION
# ==========================================

from urllib.parse import urlparse
import re


# ==========================================
# STEP 1: EXTRACT BASIC URL FEATURES
# ==========================================

def extract_url_features(url):

    # Make sure the URL has a scheme
    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    parsed = urlparse(url)

    domain = parsed.netloc
    path = parsed.path
    query = parsed.query

    # Remove port number if present
    domain_without_port = domain.split(":")[0]

    # --------------------------------------
    # URL FEATURES
    # --------------------------------------

    url_length = len(url)

    domain_length = len(domain_without_port)

    is_domain_ip = 1 if re.match(
        r"^\d{1,3}(\.\d{1,3}){3}$",
        domain_without_port
    ) else 0

    no_of_subdomain = max(
        len(domain_without_port.split(".")) - 2,
        0
    )

    has_obfuscation = 1 if "%" in url else 0

    no_of_obfuscated_char = len(
        re.findall(r"%[0-9A-Fa-f]{2}", url)
    )

    obfuscation_ratio = (
        no_of_obfuscated_char / url_length
        if url_length > 0 else 0
    )

    no_of_letters = sum(
        character.isalpha()
        for character in url
    )

    letter_ratio = (
        no_of_letters / url_length
        if url_length > 0 else 0
    )

    no_of_digits = sum(
        character.isdigit()
        for character in url
    )

    digit_ratio = (
        no_of_digits / url_length
        if url_length > 0 else 0
    )

    no_of_equals = url.count("=")

    no_of_question_marks = url.count("?")

    no_of_ampersand = url.count("&")

    special_characters = re.findall(
        r"[^a-zA-Z0-9]",
        url
    )

    no_of_other_special_chars = len(
        special_characters
    )

    special_char_ratio = (
        no_of_other_special_chars / url_length
        if url_length > 0 else 0
    )

    is_https = 1 if parsed.scheme == "https" else 0

    # --------------------------------------
    # DISPLAY EXTRACTED FEATURES
    # --------------------------------------

    features = {
        "URLLength": url_length,
        "DomainLength": domain_length,
        "IsDomainIP": is_domain_ip,
        "NoOfSubDomain": no_of_subdomain,
        "HasObfuscation": has_obfuscation,
        "NoOfObfuscatedChar": no_of_obfuscated_char,
        "ObfuscationRatio": obfuscation_ratio,
        "NoOfLettersInURL": no_of_letters,
        "LetterRatioInURL": letter_ratio,
        "NoOfDegitsInURL": no_of_digits,
        "DegitRatioInURL": digit_ratio,
        "NoOfEqualsInURL": no_of_equals,
        "NoOfQMarkInURL": no_of_question_marks,
        "NoOfAmpersandInURL": no_of_ampersand,
        "NoOfOtherSpecialCharsInURL": no_of_other_special_chars,
        "SpacialCharRatioInURL": special_char_ratio,
        "IsHTTPS": is_https
    }

    return features


# ==========================================
# STEP 2: TEST THE FEATURE EXTRACTOR
# ==========================================

if __name__ == "__main__":

    test_url = "https://example.com/login"

    print("=" * 50)
    print("CYBERSHIELD AI - FEATURE EXTRACTION")
    print("=" * 50)

    print("\nTesting URL:")
    print(test_url)

    extracted_features = extract_url_features(test_url)

    print("\nExtracted Features:")

    for feature, value in extracted_features.items():
        print(f"{feature}: {value}")

    print("\n" + "=" * 50)
    print("FEATURE EXTRACTION COMPLETE!")
    print("=" * 50)