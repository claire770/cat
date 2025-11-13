soil_ph=float(input("enter soil_ph (between 0 and 14);"))
if 0<=soil_ph<=14:
    print("invalid ph value")
    if soil_ph<5.5:
        soil_type="acidic"
        advice="add agricultural lime;suitable for crops like potatoes and pineapples"
    if 5.6<soil_ph<7.5:
        soil_type="neutral"
        advice="ideal for most crops such as maize,beans, and vegetables"
    if soil_ph> 7.5:
        soil_type="alkaline"
        advice="add organic matter or sulphur suitable for barley and cabbage"
print("soil_ph:",soil_ph)
print("soil_type;",soil_type)
print("advice:",advice)

