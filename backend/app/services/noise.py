import random

#Turns clean names into messy ones, like "Netflix" into "NETF*SUBSCRIPTION" on purpose
_TRANSFORMS = [
    lambda name: name.upper().replace(" ", "").replace(",", "") + ".COM",
    lambda name: name.split()[0][:4].upper() + "*SUBSCRIPTION",
    lambda name: name.upper() + " INC",
    lambda name: name.split()[0].upper(),
]

#Injects noise into a merchant name by randomly applying one of the transformations defined in _TRANSFORMS. This is useful for testing the robustness of merchant matching algorithms against variations in merchant names.
def inject_noise(merchant_name: str, rng: random.Random | None = None) -> str:
    rng = rng or random
    transform = rng.choice(_TRANSFORMS)
    return transform(merchant_name)
