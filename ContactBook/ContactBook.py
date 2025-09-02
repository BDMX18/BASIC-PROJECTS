# At first, we'll be having an empty dictionary wherein we'll store all the contacts.

contacts = {}

while True:
  print('\nCONTACT BOOK APP')
  print('\t1. Create Contact')
  print('\t2. View Contact')
  print('\t3. Update Contact')
  print('\t4. Delete Contact')
  print('\t5. Search Contact')
  print('\t6. Count Contact')
  print('\t7. Exit')
  print('-------------------------------------------')
  choice = int(input('Enter Your Choice: '))
  if(choice > 7 or choice < 1):
    print('ENTER VALID CHOICE!')
  else:
    if(choice == 1):
      print('To Create A Contact: ')
      name = input('Enter Contact Name: ').strip()
      if name in contacts:
        print(f'Contact Already Exists! \n\t{contacts[name]}')
      else:
        age = int(input(f'Enter {name}\' Age: '))
        phoneNo = int(input(f'Enter {name}\'s Phone Number: '))
        mail = input(f'Enter {name}\'s E-Mail ID: ')
        contacts[name] = {'age':age, 'mail': mail, 'phoneNo': phoneNo}
        print(f'{name}\'s Contact Created Successfully!')
    elif(choice == 2):
      print('To View A Contact: ')
      viewName = input('Enter Contact\'s Name: ')
      if viewName in contacts:
        viewContact = contacts[viewName]
        print(f'\t -> Name: {viewName}, \n\t -> Age: {viewContact['age']}, \n\t -> Phone Number: {viewContact['phoneNo']}, \n\t -> E-Mail: {viewContact['mail']}')
      else:
        print('Contact Not Found!')
    elif(choice == 3):
      print('To Update A Contact: ')
      updateName = input('Enter Contact\'s Name: ')
      if updateName in contacts:
        age = int(input(f'Enter {updateName}\' Age to Update: '))
        phoneNo = int(input(f'Enter {updateName}\'s Phone Number to Update: '))
        mail = input(f'Enter {updateName}\'s E-Mail ID to Update: ')
        contacts[updateName] = {'age':age, 'mail': mail, 'phoneNo': phoneNo}
      else:
        print('Contact Not Found!')
    elif(choice == 4):
      print('To Delete A Contact: ')
      deleteName = input('Enter Contact\'s Name: ')
      if deleteName in contacts:
        contacts.pop(deleteName)
        print(f'Contact Name: {deleteName} Has Been Deleted!')
      else:
        print('Contact Not Found!')
    elif(choice == 5):
      print('To Search A Contact: ')
      searchName = input('Enter Contact\'s Name: ')
      found = False
      for name in contacts.items():
        if(searchName.lower() in name.lower()):
          print('Contact Found!')
          print(f'Name: {name}, Age:{age}, E-Mail: {mail}, Phone Number: {phoneNo}')
          found = True
      if not found:
        print('Contact Not Found!')
    elif(choice == 6):
      print('Total Number Of Contacts: ', len(contacts))
    elif(choice == 7):
      print('Thank You!')
      break
      