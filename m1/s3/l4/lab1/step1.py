# Each function now has ONE responsibility.
def clean(raw):              # only strips whitespace
    return raw.strip()

def to_number(text):         # only converts text to float
    return float(text)

def double(number):          # only doubles
    return number * 2

# Call them in sequence: each takes the previous result.
cleaned = clean("  21 ")     # "21"
number = to_number(cleaned)  # 21.0
result = double(number)      # 42.0
print(result)                # 42.0
# All three jobs fused back into one body, for contrast.
def prep(raw):        # runs correctly, and that is what hides the problem
    return float(raw.strip()) * 2

print(prep("  21 "))  # 42.0
# An honest name would be 'clean_and_convert_and_double'. Needing two 'and's to
# describe it is the design problem, the name is only the symptom that reports it.
