"""latest_start.py - the last month work can begin."""
def start_by(renewal_month, assess, test, migrate, buffer=2):
    return renewal_month - (assess + test + migrate + buffer)

if __name__ == "__main__":
    print(start_by(renewal_month=18, assess=2, test=3, migrate=9))
