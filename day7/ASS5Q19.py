#Q19.
#From a list of strings, use 
#filter()
 #to select strings longer than 3 characters, then use 
#map()
# to convert
#them to uppercase
NAMES=["vishal","shreyash","manthan","rai","ver"]
greater=lambda x:len(x)>3
length= list(filter(greater,NAMES))
print(f"list:{NAMES}")
print(f"length > 3 of each string in a list of names:{length}")

upper_str=lambda str:str.upper()
upper_case=list(map(upper_str,length))
print(f"list:{length}")
print(f"in uppercase:{upper_case}")