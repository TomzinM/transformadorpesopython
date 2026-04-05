def try_parse_float(item):
    resultant = None
    try:
        float(item)
    except:
        pass
    else:
        resultant = float(item)
    return resultant

weightCalculation = True
weightTyping = True
weightAmounting = True
weightAmount = 0
weightType2 = "Nothing"

while weightCalculation:
    weightType = input("What unit of measurement do you wish to use? (LB, KG, G, OZ): ").upper()
    if weightType != "LB" and weightType != "KG" and weightType != "G" and weightType != "OZ":
        print(f"Weight Type invalid: {weightType}.")
        continue
    elif weightType is None:
        continue
    while weightTyping:
        weightType2 = input("What unit of measurement do you wish to transform the previous into? (LB, KG, G, OZ): ").upper()
        if weightType2 != "LB" and weightType2 != "KG" and weightType2 != "G" and weightType2 != "OZ":
            print(f"Weight Type invalid: {weightType2}.")
            continue
        else:
            weightTyping = False

    while weightAmounting:
        weightAmount = input("What is the amount of the weight you wish to use?: ")
        if try_parse_float(weightAmount) is None:
            print(f"Weight Amount invalid: {weightAmount}.")
            continue
        else:
            weightAmount = float(weightAmount)
            weightAmounting = False


    if weightType == "KG" and weightType2 == "KG":
        weightFormula = 1
    elif weightType == "KG" and weightType2 == "LB":
        weightFormula = 2.204
    elif weightType == "KG" and weightType2 == "OZ":
        weightFormula = 35.27
    elif weightType == "KG" and weightType2 == "G":
        weightFormula = 1000
    elif weightType == "LB" and weightType2 == "LB":
        weightFormula = 1
    elif weightType == "LB" and weightType2 == "KG":
        weightFormula = 0.453
    elif weightType == "LB" and weightType2 == "OZ":
        weightFormula = 16
    elif weightType == "LB" and weightType2 == "G":
        weightFormula = 453.59
    elif weightType == "OZ" and weightType2 == "OZ":
        weightFormula = 1
    elif weightType == "OZ" and weightType2 == "KG":
        weightFormula = 0.028
    elif weightType == "OZ" and weightType2 == "LB":
        weightFormula = 0.0625
    elif weightType == "OZ" and weightType2 == "G":
        weightFormula = 28.34
    elif weightType == "G" and weightType2 == "G":
        weightFormula = 1
    elif weightType == "G" and weightType2 == "LB":
        weightFormula = 0.0022
    elif weightType == "G" and weightType2 == "KG":
        weightFormula = 0.001
    elif weightType == "G" and weightType2 == "OZ":
        weightFormula = 0.035
    else: continue


    weightResult = weightAmount * weightFormula
    print(f"Translating {weightType} to {weightType2}, the final amount is {weightResult} {weightType2}s.")

    weightCalculation = False