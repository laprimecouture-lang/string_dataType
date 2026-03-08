club_name="real madrid"
print(club_name)
last_3=club_name[-3:]
print(last_3)
first_3=club_name[:3]
print(first_3)
combine_both=last_3+first_3
print(combine_both)
upper_case=combine_both.upper()
print(upper_case)
reversed_word=upper_case[::-1]
print(reversed_word)
without_last_word=reversed_word[0:-1]
print(without_last_word)
without_last_word2=reversed_word[::-1]
print(without_last_word2)

text='algorithm'
print(text[3:7])

#x=12
#y='3'
#print(x+y)


x='i love python'
print(x.title())

a='gOOd moRning'
print(a.title())

word='Hello World'
ans=word.replace("Hello World","helloworld")
print(ans)
print(len(word))

file_name='01.presentation.pdf'
outcome=file_name.replace("01.presentation.pdf","01.presentation")
print(outcome)
print(len(outcome))

"""
filename='01.presentation.pdf'
filename=filename[:-4]
print(filename)
print(len(filename))

file_nam='01.presentation.pdf'
file_nam=file_nam.split(".")
print(file_nam)



work_name='01.presentation.pdf'
name_without_ext=work_name.replace('.pdf','')
part1, part2=name_without_ext.split(".",1)
print(name_without_ext)
print(part1)
print(part2)


word='01.presentation.pdf'
print('checking:',word[:-4])

a,b='01','presentation'
print(a)
print(b)

file_name='01.presentation.pdf'
"""

"""
print(w)
print('type:',type(w))


a,b=('......number of index......')
print(a)

print('........main content........')
print(b)
"""

file_name='01.presentation.pdf'
edited_name=file_name[:-4]
print(edited_name)

name=edited_name.split('.')
print(name)

first,last=name
print(first)
print(last)

