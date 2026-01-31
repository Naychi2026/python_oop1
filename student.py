
class Student():
    def __init__(self,id=0,name='none',address='none'):
        self.id=id
        self.name=name
        self.address=address
    def display(self):
        print(f'Student [id={self.id},name={self.name},address={self.address}]')
