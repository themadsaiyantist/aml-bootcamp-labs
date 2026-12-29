# Descriptive names, and no type declaration is ever written.
learning_rate = 0.001
batch_size = 32
model_name = "transformer"

# Using a name retrieves the value it points at.
print(learning_rate)   # 0.001
print(batch_size)      # 32
print(model_name)      # transformer

# A name can be used inside an expression, 'batch_size' stands in for 32.
print(batch_size * 4)  # 128
# Legal: starts with a letter, only letters/digits/underscores follow.
n_epochs = 10
# Legal: lowercase, descriptive, underscores.
learning_rate = 0.01
# Legal: a name may start with an underscore.
_cache = None
# Legal: names are case-sensitive, so a capital 'A' is allowed.
Accuracy = 0.9

# ILLEGAL (do NOT run, each is an error):
# 2nd_model = 0   # cannot START with a digit
# model-name = 0  # the hyphen reads as subtraction, not as part of a name
# for = 0         # 'for' is a reserved keyword

# 'keyword' is standard-library, no install needed.
import keyword
# Is 'for' reserved, or just badly formed like the other two?
# 'for' is in the printed list, 'model' is not.
print(keyword.kwlist)
