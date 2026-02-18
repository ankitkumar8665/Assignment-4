text=input('enter data you want to write in output.txt : ')
with open('output.txt','tw') as fh:
    fh.write(text +"\n" )
    print(f"\nThe data is written successfully in output.txt")
text1=input('\nEnter the additional text you want to append in output.txt : ')
with open('output.txt','ta') as fh:
        fh.write(text1 + "\n")
        print(f"\nAdditional data is also appended successfully in output.txt")
with open('output.txt','tr') as fh:
    content=fh.read()
    print(f"""\nThe final content of the output.txt is : 
{content}""")
