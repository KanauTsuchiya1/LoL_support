import math
from PIL import Image
import Skill as sk
import Player as pl
import Item as it
#last update 2025/5/6

class Caitlyn(pl.Player):
    def __init__(self):
        super().__init__("Caitlyn",0,0,1,[],580,60,0,0.681,27,30,0,650,107,3.8,0,0.04,0.625,4.7,1.3,0,0,0,0,
                         3.5,65,sk.Caitlyn_Q,sk.Caitlyn_W,sk.Caitlyn_E,sk.Caitlyn_R,"None",0,0)
        self.Passive_stack_count=0
        self.Passive_damage_ratio=[0.6,0.6,0.6,0.6,0.6,0.6,0.8,0.8,0.8,0.8,0.8,0.8,1.2,1.2,1.2,1.2,1.2,1.2]
        self.W_start=0
        self.W_time=1.8
        self.using_W=False
#self,name,x,y,level,items,base_HP,base_AD,base_AP,base_AS,base_AR,base_MR,base_Cri,HP_per_level,
#AD_per_level,AP_per_level,AS_per_level,AS_Ratio,AR_per_level,MR_per_level,base_skill_haste,base_lethality,
#base_ADpen,base_APpen,base_HPgen,size,Q_skill,W_skill,E_skill,R_skill,CC,CC_duration,AA_count=0
     
#self,name,level,base_damage,AD_ratio,AP_ratio,AS_ratio,AR_ratio,MR_ratio,damage,cast_time,
 #               attack_range,base_cool_time,cool_time,mana,in_range,available,damage_type,AD_gain,AP_gain,
  #              AS_gain,AR_gain,MR_gain,count=0

    def Q(self,opponent):
        damage_Q=self.Q_skill.base_damage[self.Q_skill.level-1]+self.AD*self.Q_skill.AD_ratio[self.Q_skill.level-1]
        damage_Q=damage_Q*(100/(100+opponent.AR))
        damage=damage_Q
        return damage
        
    def W(self,opponent):
        opponent.W_Stack=True
        self.using_W=True
        self.Attack_range+=650
        
        
    def E(self,opponent):
        damage_E=self.E_skill.base_damage[self.E_skill.level-1]+self.AP*self.E_skill.AP_ratio[self.E_skill.level-1]
        damage_E=damage_E*(100/(100+opponent.MR))
        opponent.E_Stack=True
        self.Attack_range+=650
        damage=damage_E
        return damage
        
    def R(self,opponent):
        damage_R=self.R_skill.base_damage[self.R_skill.level-1]+self.Bonus_AD*self.R_skill.AD_ratio[self.E_skill.level-1]
        damage_R=damage_R*(100/(100+opponent.AR))        
        damage=damage_R
        return damage

    def AA(self,opponent):
        if opponent.E_Stack:
            opponent.E_Stack=False
            self.Attack_range=self.Attack_range_normal
            base_damage=self.AD
            if self.using_W==True:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
            else:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
            return damage
        
        elif opponent.W_Stack:
            opponent.W_Stack=False
            self.Attack_range=self.Attack_range_normal
            base_damage=self.AD
            if self.using_W==True:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
            else:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
            return damage

        elif self.Passive_stack_count==5:
            self.Passive_stack_count=0
            base_damage=self.AD
            if self.using_W==True:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))+self.Bonus_AD*self.W_skill.AD_ratio[self.W_skill.level-1]
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
                
            else:
                ex_damage=self.AD*(self.Passive_damage_ratio[self.level-1]+(self.Cri*(1.4875+0)))
                damage=(base_damage+ex_damage)*(100/(100+opponent.AR))
            return damage
            
        else:
            self.Passive_stack_count+=1
            base_damage=self.AD*(100/(100+opponent.AR))
            damage=base_damage
            return damage
        
    def simulate_damage_trade(self,p2,p1_combo,damage_p1,d,t1):
            action_p1=p1_combo.popleft()
            damage_single = 0
            if self.W_time<=t1-self.W_start:
                self.using_W=False
                self.AS=self.AS_normal
                self.W_start=0

            if action_p1=="Q":
                if d <= self.Q_skill.attack_range:
                    damage_single=self.Q(p2)
                    damage_p1+=self.Q(p2)
                else:
                    pass
                t1+=self.Q_skill.cast_time
                return damage_p1,t1,damage_single,action_p1

            elif action_p1=="W":
                if d <= self.W_skill.attack_range:
                    self.W(p2)
                else:
                    pass
                t1+=self.W_skill.cast_time
                return damage_p1,t1,damage_single,action_p1
                    
            elif action_p1=="E":
                if d <= self.E_skill.attack_range:
                    damage_single=self.E(p2)
                    damage_p1+=self.E(p2)
                else:
                    damage_single = 0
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
                    damage_single = self.AA(p2)
                    damage_p1+=self.AA(p2)
                else:
                    pass
                t1+=1/(self.AS)
                return damage_p1,t1,damage_single,action_p1
            
            else:
                return damage_p1,t1,damage_single,action_p1
            

    def give_variable(self,opponent):
        setattr(opponent,"W_Stack",False)
        setattr(opponent,"E_Stack",False)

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
      self.Attack_range=self.Attack_range_normal
      self.Cri=self.Bonus_Cri
      opponent.W_stack=False
      opponent.E_stack=False
      
      
Caitlyn_p1=Caitlyn()
Caitlyn_p2=Caitlyn()