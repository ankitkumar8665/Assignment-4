count=0
try:     
        with open('sample.txt','rt') as fh:
                while True:
                        line=fh.readline()
                        count+=1
                        if line=='':
                                print('Done! all lines of file are readed')
                                break
                        else:        
                                print(f"line {count}: {line}")
except FileNotFoundError:
        print("Error : file you want to open does not exist!!")            