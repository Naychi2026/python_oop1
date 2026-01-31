class Student():
    def __init__(self,id=0,name='none',address='none'):
        self.id=id
        self.name=name
        self.address=address
    def display(self):
        print(f'Student [id={self.id},name={self.name},address={self.address}]')
    def set_id(self,id):
            self.id=id
    def gc_id (self):
        return self.id
    def set_name(self,name):
        self.name=name
    def get_name(self):
        return self.name
    def set_address(self,address):
        self.address=address
    def get_address(self):
        return self.address