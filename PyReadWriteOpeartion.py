

# fileIndianCities.close() # It will Close the file
#print(fileIndianCities.closed) # It will tell us status whether the file is open or closed


fileIndianCities = open('indian_states_cities.txt')
fileContent = fileIndianCities.read()
print(fileContent)

#print(fileIndianCities.closed) #open
#fileIndianCities.close()    #
print(fileIndianCities.closed)  #closed


