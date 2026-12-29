from torch import optim
from ladder import build, run

model = build(warm=True)
for name, p in model.named_parameters():
    p.requires_grad_(not name.startswith(("conv1", "bn1", "layer1")))
rates = [("layer2", 1e-5), ("layer3", 3e-5), ("layer4", 1e-4), ("fc", 1e-3)]
groups = [{"params": [p for n, p in model.named_parameters() if n.startswith(prefix)], "lr": lr} for prefix, lr in rates]
optimizer = optim.Adam(groups)
print([(len(g["params"]), g["lr"]) for g in optimizer.param_groups])
run(model, optimizer, epochs=1)
# 0.9211 after one epoch against the three groups' 0.9215, with conv1
# and layer1 at exactly 0.0, frozen, and layer4 moved 6.39 percent.
