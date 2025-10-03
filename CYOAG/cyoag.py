# Choose Your Own Adventure Game

username = input('Enter Your Name: ')
print(f'Welcome {username} To Choose Your Own Adventure Game!')

ch1 = input('You\'re on a dirt road which has come to an end. You can go left or right. Enter Your Choice: ').lower()

if(ch1 == 'left'):
  ch2 = input('You cam ')
elif(ch1 == 'right'):
  pass
else:
  print('Invalid Choice, Game Over!')