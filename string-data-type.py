print("-" * 30) #------------------------------------------------------------------------------------------------

print("\n")

myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the data type " + str(type(myString))) 

print("\n")

print("-" * 30) #------------------------------------------------------------------------------------------------

print("\n")

firstString = "water"
secondString = "fall"
thirdString = firstString + secondString
print(thirdString)

print("\n")

myString = thirdString
print(myString)
print(type(myString))
print(myString + " is of the data type concat + " + str(type(myString))) 

print("\n")

print("-" * 30) #------------------------------------------------------------------------------------------------

print("\n")

name = input("Qual é seu nome? ")

resposta = input("Seu nome é " + name + ", certo? Y/N ").lower()

if resposta == 'y':
    print()
else:
   name = input("Qual é seu nome então? ")
    
print("Muito prazer, " + name + "!")

print("\n")

print("-" * 30) #------------------------------------------------------------------------------------------------

print("\n")

color = input("E qual é sua cor favorita?  ")
animal = input("E seu animal favorito?  ")

resposta = input("{}, então você gosta de {} {}, certo? Y/N ".format(name,animal,color))  
if resposta == 'y':
    print("Que maneiro {} {} {}! ksksksks".format(name,animal,color))  
else:
   print("Não ligo {} {} {} ksksksks".format(name,animal,color))  

