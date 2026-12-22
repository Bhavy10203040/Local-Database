for i in range(1000):
    print("1. Write to file")
    print("2. Read from file")  
    print("3. Append to file")
    print("4. Exit")
    print("5. Search")
    
    choice=int(input("Enter choice: "))

    match choice:
       
     case 1:
        filename=input("Enter filename: ")
        with open(filename,"w") as fp:
           fp.write(input("Enter data to write: "))
     case 2:
        filename=input("Enter filename: ")
        with open(filename,"r") as fp:
            print(fp.read())
     case 3:
        filename=input("Enter filename: ")
        with open(filename,"a") as fp:
            fp.write(input("Enter data to append: "))
     case 4:
        exit()
     case 5:
       filename=input("enter filename: ")
       with open(filename,"r") as fp:
        flag=0
        val=input("Enter the value to search for: ")
        for line in fp:
           if val in line:
             print("found",line)
             flag = 1
        if flag == 0:
           print(val,"not found")
    
     case _:
        print("Invalid choice")
        
    
