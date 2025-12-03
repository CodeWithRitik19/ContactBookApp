#empty dictionary
contacts = {}
while True:
    print("\nContact Book App")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exit")

    choice = input("Enter your choice = ")

    if choice == '1': #create contact
        name = input("Enter your name = ")
        if name in contacts:
            print(f'contact name {name} is already exists!')
        else:
            age = int(input("Enter your Age = "))
            email = input("Enter your email = ")
            mobile= int(input("Enter your mobile number = "))
            contacts[name] ={"age" : (age),'email':email,'mobile': mobile}
            print(f"Contact name {name} has been created successfully")

    elif choice == '2': #view contact
        name = input("Enter contact name to view = ")
        if name in contacts : 
            contact = contacts[name]
            print(f'Name : {name}, Age : {age},  Mobile Number:{mobile},Email : {email}')
        else:
            print("Contact not found!")
    
    elif choice =='3': #update contact
        name = input("Enter name to update contact = ")
        if name in contacts:
            age = int(input("Enter updated age = "))
            email= input("Enter updated email = ")
            mobile  = int(input("Enter updated mobile number = "))
            contacts[name] = { "age" : (age),'email':(email),'mobile': mobile, }
            print(f"contact update successfully")

    elif choice == '4': #delete contact
        name = input("Enter name to delete contact = ")
        if name in contacts:
            del contacts[name]
            print(f' Contact name {name} has been deleted successfully!')
        else:
            print('Contact not found')
    
    elif choice == '5': # search contact
        Search_name = input("Enter the contact name  to search ")
        found = False
        for name, contact in contacts.items():
            if Search_name.lower() in name.lower():
                print(f' found - Name : {name}, Age : {age},  Mobile Number:{mobile}, Email :{email} ')
                found = True
        if not found: 
            print('no contact found with that name ')

    elif choice == '6': #total contacts
        print(f'Total contacts in your book : {len(Contacts)}')
    
    elif choice == '7':
        print('Good bye  having the nice day \n now the program is closing ......')
        break 

    else:
        print("invalid input...")


            
            

