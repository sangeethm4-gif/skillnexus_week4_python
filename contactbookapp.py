contacts={}

while True:
    print('\n--------CONTACT BOOK--------')
    print('1. ADD CONTACT')
    print('2. VIEW CONTACTS')
    print('3. SEARCH CONTACT')
    print('4. DELETE CONTACT')
    print('5. EXIT')

    choice=int(input('Enter your choice: '))

    if choice==1:
        name=input('Enter name: ')
        phone=input('Enter number: ')

        if phone.isdigit() and len(phone)==10:
            contacts[name]=phone
            print('Contact added successfully')
        else:
            print('Invalid phone number!.Enter exactly 10 digits')

    elif choice==2:
        if len(contacts)==0:
            print('No contacts available')
        else:
            for name,phone in contacts.items():
                print(name , ":" , phone)

    elif choice==3:
        name=input('Enter name to search: ')

        if name in contacts:
            print('Phone number: ', contacts[name])
        else:
            print('Contact not found')

    elif choice==4:
        name=input('Enter name to delete: ')

        if name in contacts:
            del contacts[name]
            print('Contact deleted')
        else:
            print('Contact not found')

    elif choice==5:
        print('Thank you')
        break
    else:
        print('Invalid choice!')


        





