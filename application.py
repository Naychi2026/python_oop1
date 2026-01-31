from student import Student
#create new student using constructor
s1=Student(100,'mg mg','Insein')
s1.display()
#create new student using setters & getters
s2=Student()
s2.set_id(200)
s2.set_name('Su Su')
s2.set_address('Hlaing')
s2.display()
#display student data using getters
print(f'id={s2.id}')
print(f'name={s2.name}')
print(f'address={s2.address}')

