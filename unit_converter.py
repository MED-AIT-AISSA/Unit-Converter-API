class UnitConverter:

    def __init__(self):
        self.conversions = {
            ("mi", "km"): self.miles_to_km,
            ("km", "mi"): self.km_to_miles,
            ("c", "f"): self.c_to_f,
            ("f", "c"): self.f_to_c
        }

    def convert(self, value, from_unit, to_unit):
        from_unit = from_unit.lower()
        to_unit = to_unit.lower()

        key = (from_unit, to_unit)
        if key not in self.conversions:
            raise ValueError(f"Unsupported conversion: {from_unit} → {to_unit}")

        return self.conversions[key](value)

    # --- Conversion functions ---
    def miles_to_km(self, value):
        return value * 1.60934

    def km_to_miles(self, value):
        return value / 1.60934

    def c_to_f(self, value):
        return (value * 9/5) + 32

    def f_to_c(self, value):
        return (value - 32) * 5/9
