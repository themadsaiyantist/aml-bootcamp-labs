# PURE: depends only on its inputs, changes nothing outside.
def discount(price, percent):          # pure calculation
    # states the contract
    """Return 'price' reduced by 'percent' percent. Pure, no side effects."""
    return price - price * (percent / 100)

# IMPURE: its job includes a side effect, and the docstring says so.
def discount_report(price, percent):   # impure wrapper
    # warns the caller
    """Print the discounted price. SIDE EFFECT: writes to the screen, returns None."""
    result = discount(price, percent)  # reuse the pure part
    print("final price:", result)      # SIDE EFFECT lives here, alone

print(discount(200, 10))               # 180.0
discount_report(200, 10)               # final price: 180.0
# 'discount' is pure. 'discount_report' satisfies the first condition of purity,
# its output depends only on its inputs, and fails the second, it has a side effect.
