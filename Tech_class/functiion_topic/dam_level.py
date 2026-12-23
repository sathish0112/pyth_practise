#If the dam’s water level exceeds 80% of capacity, open gates and print "Release Water".
#Otherwise, print "Safe Level".
def dam_level(x):
    if x>80 :
        return "release water"
    else:
        return "Safe level"
print(dam_level(78))
print(dam_level(98))