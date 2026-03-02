import math
from PIL import Image
import Skill as sk
import Player as pl
import Item as it
#last update 2025/5/6
class Ezreal(pl.Player):

    def __init__(self):
        super().__init__("Ezreal",0,0,1,[],600,60,0,0.625,24,30,0,550,102,2.75,0,0.025,0.625,4.7,1.3,0,
                         0,0,0,4,65,sk.Ezreal_Q,sk.Ezreal_W,sk.Ezreal_E,sk.Ezreal_R,"None",0,0) #playerクラスの変数を記入


    def Q(self,opponent):
            damage=0
            if opponent.W_Stack==True:
                opponent.W_Stack=False
                damage_Q=self.Q_skill.base_damage[self.Q_skill.level-1]+self.AD*self.Q_skill.AD_ratio[self.Q_skill.level-1]+self.AP*self.Q_skill.AP_ratio[self.Q_skill.level-1]
                damage_Q=damage_Q*(100/(100+opponent.AR))
                damage_W=self.W_skill.base_damage[self.W_skill.level-1]+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]+self.AP*self.W_skill.AP_ratio[self.W_skill.level-1]
                damage_W=damage_W*(100/(100+opponent.MR))
                damage=damage_Q+damage_W
            else:
                damage_Q=self.Q_skill.base_damage[self.Q_skill.level-1]+self.AD*self.Q_skill.AD_ratio[self.Q_skill.level-1]+self.AP*self.Q_skill.AP_ratio[self.Q_skill.level-1]
                damage_Q=damage_Q*(100/(100+opponent.AR))
                damage=damage_Q
            self.Q_skill.available=False
            return damage
            

    def W(self,opponent):
        opponent.W_Stack=True
            
        
        
    def E(self,opponent):
            damage=0
            if opponent.W_Stack==True:
                opponent.W_Stack=False
                damage_E=self.E_skill.base_damage[self.E_skill.level-1]+self.Bonus_AD*self.E_skill.AD_ratio[self.E_skill.level-1]+self.AP*self.E_skill.AP_ratio[self.E_skill.level-1]
                damage_E=damage_E*(100/(100+opponent.MR))
                damage_W=self.W_skill.base_damage[self.W_skill.level-1]+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]+self.AP*self.W_skill.AP_ratio[self.W_skill.level-1]
                damage_W=damage_W*(100/(100+opponent.MR))
                damage=damage_E+damage_W
            else:
                damage_E=self.E_skill.base_damage[self.E_skill.level-1]+self.Bonus_AD*self.E_skill.AD_ratio[self.E_skill.level-1]+self.AP*self.E_skill.AP_ratio[self.E_skill.level-1]
                damage_E=damage_E*(100/(100+opponent.MR))
                damage=damage_E
            return damage
        
        

    def R(self,opponent):
            damage=0
            if opponent.W_Stack==True:
                damage_R=self.R_skill.base_damage[self.R_skill.level-1]+self.Bonus_AD*self.R_skill.AD_ratio[self.E_skill.level-1]+self.AP*self.R_skill.AP_ratio[self.R_skill.level-1]
                damage_E=damage_E*(100/(100+opponent.MR))
                damage_W=self.W_skill.base_damage[self.W_skill.level-1]+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]+self.AP*self.W_skill.AP_ratio[self.W_skill.level-1]
                damage_W=damage_W*(100/(100+opponent.MR))
                damage=damage_R+damage_W
            else:
                damage_R=self.R_skill.base_damage[self.R_skill.level-1]+self.Bonus_AD*self.R_skill.AD_ratio[self.E_skill.level-1]+self.AP*self.R_skill.AP_ratio[self.R_skill.level-1]
                damage_R=damage_R*(100/(100+opponent.MR))
                
                damage=damage_R
            return damage
            
        

    def AA(self,opponent):
        damage=0
        if opponent.W_Stack==True:
            opponent.W_Stack=False
            damage_AA=self.AD*(100/(100+opponent.AR))
            damage_W=self.W_skill.base_damage[self.W_skill.level-1]+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]+self.AP*self.W_skill.AP_ratio[self.W_skill.level-1]
            damage_W=damage_W*(100/(100+opponent.MR))
            damage=damage_AA+damage_W
        else:
            damage_AA=self.AD*(100/(100+opponent.AR))
            damage=damage_AA
            
        return damage
        
        

    def Passive_stack(self):
        self.Bonus_AS+=0.1
        


    
    def simulate_damage_trade(self,p2,p1_combo,damage_p1,d,t1):
        action_p1=p1_combo.popleft()
        damage_single = 0
        if action_p1=="Q":
            if d <= self.Q_skill.attack_range:
                damage_single=self.Q(p2)
                damage_p1+=self.Q(p2)
                self.Passive_stack()
                self.update_status()
            else:
                pass  
            t1+=self.Q_skill.cast_time
            return damage_p1,t1,damage_single,action_p1

        elif action_p1=="W":
            if d <= self.W_skill.attack_range:
                self.W(p2)
                self.Passive_stack()
                self.update_status()
            else:
                pass
            t1+=self.W_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
                
        elif action_p1=="E":
            if d <= self.E_skill.attack_range:
                damage_single=self.E(p2)
                damage_p1+=self.E(p2)
                self.Passive_stack()
                self.update_status()
            else:
                pass 
            t1+=self.E_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
            
        elif action_p1=="R":
            if d <= self.R_skill.attack_range:
                damage_single=self.R(p2)
                damage_p1+=self.R(p2)
                self.Passive_stack()
                self.update_status()
            else:
                pass  
            t1+=self.R_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
        
        elif action_p1=="AA":
            if d <= self.Attack_range:
                damage_single=self.AA(p2)
                damage_p1+=self.AA(p2)
                t1+=1/(self.AS)
            else:
                t1+=1/(self.AS)
            return damage_p1,t1,damage_single,action_p1
        else:
            return damage_p1,t1,damage_single,action_p1

                       
    def give_variable(self,opponent):
        setattr(opponent,"W_Stack",False)
    
    def status_reset(self,opponent):
      self.HP=self.HP_normal
      self.AD=self.AD_normal
      self.AP=self.AP_normal
      self.AS=self.AS_normal
      self.AR=self.AR_normal
      self.MR=self.MR_normal
      self.Bonus_HP=self.Bonus_HP_normal
      self.Bonus_AD=self.Bonus_AD_normal
      self.Bonus_AP=self.Bonus_AP_normal
      self.Bonus_AS=self.Bonus_AS_normal
      self.Bonus_AR=self.Bonus_AR_normal
      self.Bonus_MR=self.Bonus_MR_normal
      self.Cri=self.Bonus_Cri
      opponent.W_Stack=False
                        


Ezreal_p1=Ezreal()
Ezreal_p2=Ezreal()
