#2)STUDENT MARKS FILE PROCESSOR
print("STUDENT MARKS FILE PROCESSOR")
filename=input("enter file name:")
valid_count=0
invalid_count=0
total_count=0
try:
    with open(filename,"r") as file:
        lines =file.readlines()
        if not lines:
            raise Exception("file is empty!")
        for line in lines:
            try:
                name,marks=line.strip().spilt(",")
                marks=float(marks)
                print(f"student:{name},marks:{marks}")
                total_marks+=marks
                valid_count+=1
            except:
                 print("Ivalid record Skipped:",line.strip())
                 invalid_count+=1
        if valid_count>0:
            average=total_marks/valid_count
            print("\n Average marks:",average)
        print("valid records:",valid_count) 
        print("Invalid Records:",invalid_count)
except FileNotFoundError:
    print("file not found!")
except Exception as e:
    print("x",e)   
                 