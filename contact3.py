lstt = []

def display_menu() :
    print('MENU')
    print('----')
    print('1.Add contact')
    print('2.View all contacts')
    print('3.Exit') 
    c = int(input('Enter your choice : '))
    if c==1 :
        add_new_contact()
    elif c==2 :
        view_all_contacts() 
    elif c==3:
        print("Finishing.....")
        print('Done!')
        quit()
    else:
        print("Invalid Input")
        display_menu()

def add_new_contact():
    print('Enter a space when you are done adding contacts')
    name = 'a'
    no = '0'
    email = 'a'
    
    dicti={}
    while(dicti.get('number')!=' '):
        no = input("Enter the contact number: ")
        if no!=' ':
            try:
                no = int(no)
            except:
                print("Invalid input. Please enter a valid phone number.")
                continue
        name = input("Enter the contact name : ")
        email = input("Enter the email address : ")
        dicti = {'name':name, 'number':no, 'email':email}
        lstt.append(dicti)
    lstt.pop(len(lstt)-1)
    print("Saved!!")    
    display_menu()

def view_all_contacts():
    print("Contact Book List")
    print('-----------------')
    for i in range(len(lstt)):
        print('Name :',lstt[i]['name'])
        print('Number :',lstt[i]['number'])
        print('Email :',lstt[i]['email'])
        print('')
    display_menu()
       
display_menu()

        

    