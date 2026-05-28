import ollama

# Required cybersecurity sections based on NIST
required_sections = {
    "Risk Management": [
        "risk",
        "risk assessment",
        "risk management"
    ],

    "Vendor Risk Management": [
        "vendor",
        "third party",
        "supplier"
    ],

    "Access Control": [
        "access control",
        "authentication",
        "authorization"
    ],

    "Data Security": [
        "data security",
        "encryption",
        "data protection"
    ],

    "Monitoring": [
        "monitoring",
        "logging",
        "network monitoring"
    ],

    "Incident Response": [
        "incident response",
        "security incident",
        "response plan"
    ],

    "Recovery Plan": [
        "backup",
        "recovery",
        "disaster recovery"
    ]
}

# Read policy file
policy_path = input("Enter policy file name: ")

with open(f"policies/{policy_path}", "r") as file:
    policy = file.read()
print("\n================ POLICY CONTENT ================\n")
print(policy)

# Gap Detection
missing_sections = []

for section, keywords in required_sections.items():

    found = False

    for keyword in keywords:
        if keyword.lower() in policy.lower():
            found = True
            break

    if not found:
        missing_sections.append(section)

# Print Missing Sections
print("\n================ MISSING SECTIONS ================\n")

for section in missing_sections:
    print("-", section)

# Compliance Score
total = len(required_sections)
missing = len(missing_sections)

score = ((total - missing) / total) * 100

print(f"\nCOMPLIANCE SCORE: {score:.2f}%")

# Generate AI Suggestions
print("\n================ GENERATING AI SUGGESTIONS ================\n")

prompt = f"""
You are a cybersecurity compliance expert.

The following cybersecurity policy is incomplete.

Missing sections:
{missing_sections}

Policy:
{policy}

Generate professional recommendations and improvements.
"""

response = ollama.chat(
    model='phi3',
    messages=[
        {
            'role': 'user',
            'content': prompt
        }
    ]
)

print("\n================ AI SUGGESTIONS ================\n")

print(response['message']['content'])
# Save report to file

with open("outputs/compliance_report.txt", "w") as report:

    report.write("CYBERSECURITY POLICY ANALYSIS REPORT\n\n")

    report.write("POLICY CONTENT:\n")
    report.write(policy + "\n\n")

    report.write("MISSING SECTIONS:\n")

    for section in missing_sections:
        report.write(f"- {section}\n")

    report.write(f"\nCOMPLIANCE SCORE: {score:.2f}%\n\n")

    report.write("AI RECOMMENDATIONS:\n\n")

    report.write(response['message']['content'])

print("\nReport saved successfully in outputs folder!")
# Save report

with open("outputs/compliance_report.txt", "w") as report:

    report.write("CYBERSECURITY POLICY ANALYSIS REPORT\n\n")

    report.write("================ POLICY CONTENT ================\n\n")
    report.write(policy + "\n\n")

    report.write("================ MISSING SECTIONS ================\n\n")

    for section in missing_sections:
        report.write(f"- {section}\n")

    report.write(f"\nCOMPLIANCE SCORE: {score:.2f}%\n")

    if score >= 80:
        level = "HIGH COMPLIANCE"

    elif score >= 50:
        level = "MEDIUM COMPLIANCE"

    else:
        level = "LOW COMPLIANCE"

    report.write(f"COMPLIANCE LEVEL: {level}\n\n")

    report.write("================ AI RECOMMENDATIONS ================\n\n")

    report.write(response['message']['content'])

print("\nReport saved successfully!")