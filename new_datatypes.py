import email

full_name='nuel edward'
print('-'.join(full_name))
name='-'.join(full_name)
print(name)
print(len(full_name))
print(full_name.rjust(20,'-'))
print(full_name.ljust(20,'*'))

print(full_name.partition(' '))
print(full_name.partition(','))
print(full_name.partition(' , '))
print(full_name.split(' '))
print(full_name.split(','))
print(full_name.partition(' '))

first_name='mICHAEL'
print(first_name.swapcase())

text='''hello nuel how are you today
will like to come for visit today
tell me the time convinient for you
hope to see you later'''
print(text)
text_1="""hello nuel how are you today
will like to come for visit today
tell me the time convinient for you
hope to see you later"""
print(text_1)

word='today is a good day to learning python. i hope you learn and understand well'
word_1='today is a good day.\n to learning python\n i hope you learn and understand well'
print(word)
print(word_1)

username='ayi'
password='george'

f"my username {username} and my password is {password}"
print(f'my username{username}and my password is{password}')
print(f'my username {username} and my password is {password}')
user_info=f"my username {password} and my password is {password}"
print(user_info)
user_details='my name is {b} and i am a software {a} and ai {c}'.format(a='ayi george',b='engineer',c='prossional')
print(user_details)

greeting='hello world'
print(len(greeting))
greeting[0]
#[start:end:step]
first=greeting[0]
print(first)
print(greeting[0:])
print(greeting[:])
print(greeting[0:7])
print(greeting[1:7])
word_split=(greeting[0:8:2])
print(word_split)

word_split=(greeting[0:9:2])
print(word_split)

print(greeting[::2])
print(greeting[::-1]) 
print(greeting[1::-1])

email,phone_number='laprimecouture@gmail.com','08034694026'
print(email)
print(phone_number)

smile='ha'
print(smile * 5)

number='7'
print(number.zfill(7))

