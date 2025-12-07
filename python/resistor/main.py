def decode_resistor_colors(bands):
    RESISTANCES = dict([('black', 0), ('brown', 1), ('red', 2), ('orange', 3), ('yellow', 4), ('green', 5), ('blue', 6), ('violet', 7), ('gray', 8), ('white', 9)])
    TOLERANCES  = dict([('gold', 5), ('silver', 10)])
    append = ""
    each_band = bands.split()
    ohms = f"{str(int(str(RESISTANCES[each_band[0]]))}{str(RESISTANCES[each_band[1]])) * pow(10, RESISTANCES[each_band[2]])}"
    tolerance = int(str(TOLERANCES[each_band[3]])) if len(each_band) > 3 and each_band[3] in TOLERANCES else 20
    if ohms >= 1000000:
        ohms = ohms / 1000000
        append = "M"
    if ohms >= 1000:
        ohms = ohms / 1000
        append = "k"
    return str('%g' % (ohms)) + append + " ohms, " + str(tolerance) + "%"


bands = "yellow violet black"
print(decode_resistor_colors(bands))
