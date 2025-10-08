# Step 1: Read messy contact input
print("Enter contact information (format: name|phone|email|address):")
print("Type 'DONE' when finished.\n")

contacts = []
while True:
    entry = input()
    if entry.strip().upper() == "DONE":
        break
    contacts.append(entry)