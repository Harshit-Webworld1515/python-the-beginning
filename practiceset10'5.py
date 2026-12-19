from random import randint
class train:
    def __init__(self, trainnum):
        self.trainnum=trainnum
    def book( self,fro,to):
        print(f"your train {self.trainnum} is booked from{fro}to{to}")
    def get_status(self):
        print(f"your tain {self.trainnum} is running on time")
    def fare(self,fro,to):
        print(f"your fair of train {self.trainnum} is {randint(200,500)}")
t=train(12241)
t.fare("ayodhya","delhi")
t.get_status()
t.book("meerut","hapur")
