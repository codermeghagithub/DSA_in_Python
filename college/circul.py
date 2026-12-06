

class CQ:
  def __init__(self,si):
    self.si=si
    self.q=[None]*si
    self.f=-1
    self.r=-1
  def isEmpty(self) :
    return self.f==-1
  def isfull(self):
    return (self.r+1)%self.si==self.f
  

  def enqueue(self,data):  
    if self.isEmpty():
      

