class Adhar:
    def __init__(self,name,adhar_no,dob,fingerprint,retina):
         self.name=name
         self.adhar_no=adhar_no
         self.dob=dob
         self._fingerprint=fingerprint    #protected(self._)
         self.__retina=retina             #private(self.__)

    def getretina(self):
        return self.__retina

    def display_userData(self):
        print(f"Name:{self.name}\n"
              f"Adhar No:{self.adhar_no}\n"
              f"DOB:{self.dob}\n"
              f"Fingerprint:{self._fingerprint}\n"
              f"Retina:{self.__retina}\n"
              f"Retina2:{adhar.getretina()}")



adhar=Adhar("Lisa","1234567890","27-07-2003","Finger1","retina1")
adhar.display_userData()

print(adhar.getretina())