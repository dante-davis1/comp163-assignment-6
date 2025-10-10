# dantedavis_assignment_6.py
# Student: D’ante Davis
# Assignment 6: Contact Information Formatter
# Demonstrates mastery of string methods for data cleaning and formatting
# Program to clean and format inconsistent contact data into a professional directory


# contact_directory_final.py
# Cleans and formats inconsistent contact data using string methods (Zybooks-safe)

print("Enter contact information (format: name|phone|email|address):")


contacts = []

# === Read and Clean Each Contact ===
while True:
    try:
        contact_line = input()
    except EOFError:
        break

    if not contact_line.strip():
        break

    parts = contact_line.split('|')
    if len(parts) != 4:
        continue

    name_raw, phone_raw, email_raw, address_raw = parts

    # --- Clean Name ---
    name = name_raw.strip().title()

    # --- Clean Phone ---
    digits_only = ""
    for char in phone_raw:
        if char.isdigit():
            digits_only += char
    if len(digits_only) == 10:
        phone = f"({digits_only[0:3]}) {digits_only[3:6]}-{digits_only[6:]}"
    else:
        phone = "Invalid"

    # --- Clean Email ---
    email = email_raw.strip().lower().replace(" ", "")

    # --- Clean Address ---
    address_parts = address_raw.strip().split()
    cleaned_parts = []
    for part in address_parts:
        if len(part) == 2 and part.isalpha():  # State abbreviation
            cleaned_parts.append(part.upper())
        else:
            cleaned_parts.append(part.title())
    address = " ".join(cleaned_parts)

    # --- Store Cleaned Contact ---
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)

# === OUTPUT SECTION ===

print("\n=== CONTACT DIRECTORY ===\n")

# --- Detailed Contact Output ---
for i, c in enumerate(contacts, start=1):
    print(f"CONTACT {i}:")
    print(f"Name:     {c['name']}")
    print(f"Phone:    {c['phone']}")
    print(f"Email:    {c['email']}")
    print(f"Address:  {c['address']}\n")

# --- Directory Summary ---
print("=== DIRECTORY SUMMARY ===")
print(f"Total contacts processed: {len(contacts)}\n")

# --- Compact Print Format ---
print("=== FORMATTED FOR PRINTING ===")
for c in contacts:
    parts = c["name"].split()
    if len(parts) >= 2:
        formatted_name = f"{parts[-1]}, {' '.join(parts[:-1])}"
    else:
        formatted_name = c["name"]
    print(f"{formatted_name:<28}{c['phone']:<20}{c['email']}")