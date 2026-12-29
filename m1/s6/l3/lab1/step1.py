def percent(part, whole):
    # Guards run before any arithmetic, so the body can trust what they checked.
    if not isinstance(part, (int, float)) or not isinstance(whole, (int, float)):
        raise TypeError(f"percent() needs numbers, got {type(part).__name__} and {type(whole).__name__}")
    if whole == 0:
        raise ValueError("percent() requires a non-zero 'whole', got 0")
    return part / whole * 100

print(percent(3, 4))  # 75.0

for part, whole in ((1, 0), ("a", 4)):
    try:
        percent(part, whole)
    except (ValueError, TypeError) as err:
        print(type(err).__name__, "|", err)
def merge_halves(a, b):
    merged = a + b
    assert len(merged) == len(a) + len(b), "merge lost or duplicated items"
    return merged

def buggy_merge(a, b):
    merged = a + b[1:]               # the deliberate bug
    assert len(merged) == len(a) + len(b), "merge lost or duplicated items"
    return merged

print(merge_halves([1, 2], [3, 4]))  # [1, 2, 3, 4]

try:
    buggy_merge([1, 2], [3, 4])
except AssertionError as err:
    print("AssertionError |", err)
# An assertion is right here because the claim is about OUR OWN code being
# correct, not about the caller's data. Both lists were perfectly valid, so
# there is nothing for the caller to fix and nothing to raise a ValueError about.
def start_run(config):
    if "epochs" not in config:
        raise ValueError("config missing 'epochs'")
    if config["epochs"] <= 0:
        raise ValueError(f"epochs must be positive, got {config['epochs']}")
    if "lr" not in config:
        raise ValueError("config missing 'lr'")
    if not (0.0 < config["lr"] < 1.0):
        raise ValueError(f"lr must be between 0 and 1, got {config['lr']}")
    print("run started")

start_run({"epochs": 10, "lr": 0.01})  # run started

for bad in ({"epochs": 0, "lr": 0.01}, {"epochs": 10, "lr": 1.5}):
    try:
        start_run(bad)
    except ValueError as err:
        print("ValueError |", err)
