"""tco.py - five year cost of staying and moving."""
def tco(years, licence, support=0, hardware=0, migration=0, training=0, overlap=0):
    return years * (licence + support) + hardware + migration + training + overlap

if __name__ == "__main__":
    stay = tco(5, licence=96000)
    move = tco(5, licence=18000, support=9000, hardware=60000, migration=85000,
               training=15000, overlap=48000)
    print(stay, move, stay - move)
