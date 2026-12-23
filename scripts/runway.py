"""runway.py - months of work against months available."""
def runway(months_to_renewal, assess, test, waves, per_wave, buffer=0.25):
    need = (assess + test + waves * per_wave) * (1 + buffer)
    return round(months_to_renewal - need, 1)

if __name__ == "__main__":
    print(runway(14, assess=2, test=2, waves=8, per_wave=0.75))
    print(runway(9, assess=2, test=2, waves=8, per_wave=0.75))
