from cryptography.fernet import Fernet

'''
def writeKey():
  key = Fernet.generate_key()
  with open('Key.key', 'wb') as key_file:
    key_file.write(key)

writeKey()
'''

def loadKey():
  with open('key.key', 'rb') as key_file:
    key = key_file.read()
  return key

master_pwd = input('Enter Your Master Password: ')
# encode() will take the string and will convert it to bytes.
key = loadKey() + master_pwd.encode()

# Initializning the encryption module:
fern = Fernet(key)

def viewPassword():
  with open('password.txt', 'r') as f:
    for line in f.readlines():
      data = line.rstrip()
      username, pwd = data.split('|')
      print(f'Username: {username} || Password: {fern.decrypt(pwd.encode()).decode()}')

def addPassword():
  username = input('Enter Your User Name: ')
  pwd = input('Enter Your Password: ')
  with open('password.txt', 'a') as f:
    f.write(username + "|" + (fern.encrypt(pwd.encode()).decode()) + "\n")

while True:
  choice = int(input('What Operation You Want To Perform: \n\t1. Add Password \n\t2. View Password \n\t3.Exit \nEnter Your Choice: '))
  if(choice == 1):
    addPassword()
  elif(choice == 2):
    viewPassword()
  elif(choice == 3):
    break
  else:
    print('Enter A Valid Choice!')
    continue