#Q7.Use map()to convert a list of strings to uppercase
NAMES=["vishal","shreyash","manthan","raiyan","verma"]
upper_str=lambda str:str.upper()
upper_case=list(map(upper_str,NAMES))
print(f"list:{NAMES}")
print(f"in uppercase:{upper_case}")