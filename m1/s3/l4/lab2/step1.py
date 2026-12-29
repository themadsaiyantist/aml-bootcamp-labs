def add_ten(x):              # one job
    return x + 10

def halve(x):                # one job
    return x / 2

nested = halve(add_ten(30))  # 'add_ten' is the INNER call, so it runs first
added = add_ten(30)          # the same step, given a name
stepwise = halve(added)      # and fed forward explicitly

print(nested)                # 20.0
print(stepwise)              # 20.0
# Identical results. The step form is not slower or different, it is only visible.
# Four single-purpose functions.
def clean(raw):                 # strips
    return raw.strip()

def parse(text):                # text -> number
    return float(text)

def normalize(number):          # center and scale
    return (number - 50) / 10

def label(value):               # number -> category
    if value >= 0:
        return "high"
    return "low"

# Orchestrator: its one job is to run the steps in order.
def pipeline(raw):              # composes the four
    cleaned = clean(raw)        # step 1
    number = parse(cleaned)     # step 2
    scaled = normalize(number)  # step 3
    return label(scaled)        # step 4

print(pipeline("  73 "))        # high
print(pipeline("  40 "))        # low
