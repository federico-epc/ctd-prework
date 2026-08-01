# Temperature unit converter
# The following code calculates the values in any of the temperature units for a specified temperature value and unit given.

unit = str(input("Please enter the initial of the unit of temperature that you want to convert (C = Celsius, F = Fahrenheit, K = Kelvin) : ")).capitalize() 


if unit == "C" or unit == "F" or unit == "K":                      

    temp = float(input("Enter the temperature you want to convert as a number:")) 
    if unit == "C":                                             
        far = round(temp*9/5 + 32,2)                                    
        kel = round(temp +273.15,2)                                      
        print("\n",temp,"°",unit,"is equivalent to = ",far, "°F or ",kel, "°K" )        

    elif unit == "F":                                           
        cel = round(5*(temp - 32)/9,2)                                  
        kel = round(5*(temp - 32)/9 + 273.15,2)                          
        print("\n",temp,"°",unit,"is equivalent to = ",cel, "°C or ",kel, "°K" )      

    elif unit == "K":                                           
        far = round((temp - 273.15) * 9 / 5 + 32, 2)                  
        cel = round(temp - 273.15,2)                                     
        print("\n",temp,"°",unit,"is equivalent to: ",far, "°F or ",cel, "°C")      
else:
    print("Please enter only the initial of one of the specified units (C,F, or K)")
