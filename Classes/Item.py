class Item:
   def __init__(self,name,HP,AD,AP,AS,AR,MR,Cri,lethal,LifeSteal,OmniVamp,Skill_haste):
        self.name=name
        self.HP=HP
        self.AD=AD
        self.AP=AP
        self.AS=AS
        self.AR=AR
        self.MR=MR
        self.Cri=Cri
        self.lethal=lethal
        self.LifeSteal=LifeSteal
        self.OmniVamp=OmniVamp
        self.Skill_haste=Skill_haste

Long_Sword=Item("Long Sword",0,10,0,0,0,0,0,0,0,0,0)
Ruby_Cristal=Item("Ruby Cristal",100,0,0,0,0,0,0,0,0,0,0)
Doran_Sword=Item("Doran Sword",100,15,0,0,0,0,0,0,0,0,0)
NONE=Item("None",0,0,0,0,0,0,0,0,0,0,0)