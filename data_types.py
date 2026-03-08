hospital_name='santa maria'
location='lisboa,portugal'
established='sep 12,1905'
classification='private general hospital'
total_staff='320'
rooms='120'
total_beds='200'
department='emergency'
equipment='life support'

print(hospital_name)
print(location)
print(established)
print(classification)
print(total_staff)
print(rooms)
print(total_beds)
print(department)
print(equipment)

upper=hospital_name.upper()
print(upper)
location.count('o')
print(location.count('o'))
count=location.count('l')
print(count)
total_beds.replace('old','250')
print(total_beds.replace('200','250'))
location.split('2')
print(location.split('2'))
equipment.find("s")
print(equipment.find("s"))
location.startswith('l')
print(location.startswith('l'))
total_beds.isalnum()
print(total_beds.isalnum())

number='300'
name='john'

print(number.replace('300','700'))

word='cup'
word=word.replace('cup','book')
print(word)
print(word.replace('cup','key'))
name=name.replace('john','lola')
print(name)
print(name.replace('john','lola'))