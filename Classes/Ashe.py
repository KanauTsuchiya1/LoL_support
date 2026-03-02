import math
from PIL import Image
import Skill as sk
import Player as pl
import Item as it
#last update 2025/5/6
class Ashe(pl.Player):
    def __init__(self):
        super().__init__("Ashe",0,0,1,[],610,59,0,0.658,26,30,0,600,101,2.95,0,0,0.658,4.6,1.3,0,
                         0,0,0,3.5,65,sk.Ashe_Q,sk.Ashe_W,sk.Ashe_E,sk.Ashe_R,"None",0,0) #playerクラスの変数を記入
        self.Q_stack=0
        self.using_Q=False
        self.Q_start=0
        self.Q_time=6

    def Q(self):
        if 4<=self.Q_stack:
            self.using_Q=True
            self.Q_stack=0
            self.Bonus_AS+=self.Q_skill.AS_gain[self.Q_skill.level-1]
            self.update_status()
            
    def W(self,opponent):
        opponent.CC="Slow"
        damage=0
        damage_W=self.W_skill.base_damage[self.W_skill.level-1]+self.AD*self.W_skill.AD_ratio[self.W_skill.level-1]
        damage_W=damage_W*(100/(100+opponent.AR))
        damage=damage_W
        return damage
        
    
    def E(self):
        pass
        

    def R(self,opponent):
        opponent.CC="Stun"
        damage=0
        damage_R=self.R_skill.base_damage[self.R_skill.level-1]+self.AP*self.R_skill.AP_ratio[self.R_skill.level-1]
        damage_R=damage_R*(100/(100+opponent.MR))
        damage=damage_R
        return damage
    
    def AA(self,opponent):
        Q_AD_gain=[1.05,1.1,1.15,1.2,1.25]
        if opponent.CC=="Slow":
            self.Q_stack+=1
            damage=(self.AD)*(1+(0.15+((self.Cri)*(0.75+0))))
        else:
            opponent.CC="Slow"
            self.Q_stack+=1
            damage=self.AD
        if self.using_Q==True:
            damage+=self.AD*Q_AD_gain[self.Q_skill.level-1]
        damage=damage*(100/(100+opponent.AR))
        return damage

    
    def simulate_damage_trade(self,p2,p1_combo,damage_p1,d,t1):
        action_p1=p1_combo.popleft()
        damage_single = 0
        if self.Q_time<=t1-self.Q_start:
            self.using_Q=False
            self.AS=self.AS_normal
            self.Q_start=0
            
        if action_p1=="Q":
            if self.using_Q==True:
                pass
            else:
                self.Q()
                self.t_start=t1
            t1+=self.Q_skill.cast_time
            return damage_p1,t1,damage_single,action_p1

        elif action_p1=="W":
            if d <= self.W_skill.attack_range:
                damage_single=self.W(p2)
                damage_p1+=self.W(p2)
            else:
                pass
            t1+=self.W_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
                
        elif action_p1=="E":
            t1+=self.E_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
            
        elif action_p1=="R":
            if d <= self.R_skill.attack_range:
                damage_single=self.R(p2)
                damage_p1+=self.R(p2)
            else:
                pass  
            t1+=self.R_skill.cast_time
            return damage_p1,t1,damage_single,action_p1
        
        elif action_p1=="AA":
            if d <= self.Attack_range:
                damage_single=self.AA(p2)
                damage_p1+=self.AA(p2)
            else:
                pass
            t1+=1/(self.AS)
            return damage_p1,t1,damage_single,action_p1
        
        else:
            return damage_p1,t1,damage_single,action_p1
    
    def give_variable(self,opponent):
        pass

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
      opponent.CC="None"

Ashe_p1=Ashe()
Ashe_p2=Ashe()