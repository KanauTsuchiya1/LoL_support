import math
from PIL import Image
import Skill as sk
import Player as pl
import Item as it
#last update 2025/5/6
class Jhin(pl.Player):

    def __init__(self):
        super().__init__("Jhin",0,0,1,[],655,59,0,0.625,24,30,0,550,107,4.4,0,0,0.625,4.7,1.3,0,
                         0,0,0,3.75,65,sk.Jhin_Q,sk.Jhin_W,sk.Jhin_E,sk.Jhin_R,"None",0,0) #playerクラスの変数を記入
        self.AS=self.Base_AS*(1+((self.level-1)*0.03))
        self.Passive_ex_damage_ratio=[0.15,0.15,0.15,0.15,0.15,0.20,0.20,0.20,0.20,0.20,0.25,0.25,0.25,0.25,0.25,0.25,0.25,0.25]
        self.Passive_AD_ratio=[0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.11,0.12,0.14,0.16,0.2,0.24,0.28,0.32,0.36,0.4,0.44]
        self.AD=(self.AD)*(1+(self.Passive_AD_ratio[self.level-1]+self.Bonus_AS*0.25+self.Bonus_Cri*0.3))
        self.Passive_count=0
        

    def Q(self,opponent):
        damage=0
        damage_Q=self.Q_skill.base_damage[self.Q_skill.level-1]+self.AD*self.Q_skill.AD_ratio[self.Q_skill.level-1]+self.AP*self.Q_skill.AP_ratio[self.Q_skill.level-1]
        damage_Q=damage_Q*(100/(100+opponent.AR))
        damage=damage_Q
        opponent.HP-=damage
        return damage
            

    def W(self,opponent):
        damage=0
        damage_W=self.W_skill.base_damage[self.Q_skill.level-1]+self.AD*self.W_skill.AD_ratio[self.W_skill.level-1]
        damage_W=damage_W*(100/(100+opponent.AR))
        damage=damage_W
        opponent.HP-=damage
        return damage

        
            
        
        
    def E(self,opponent):
            damage=0
            
            return damage
        
        

    def R(self,opponent):
            enemy_HP=opponent.HP
            base_damage=[64,154,244]
            base_damage_ratio=0.25
            final_base_damage=[128,308,488]
            final_base_damage_ratio=0.5
            damage=0
            total_damage=0
            missing_HP=0
            missing_HP=0
            missing_HP_percent=0
            for n in range(3):
                missing_HP=opponent.HP_normal-enemy_HP
                missing_HP_percent=missing_HP/enemy_HP
                damage=base_damage[self.R_skill.level-1]+base_damage_ratio*self.AD
                ex_damage=missing_HP_percent*3*damage
                damage=damage+ex_damage
                damage=damage*(100/(100+opponent.AR))
                enemy_HP=enemy_HP-damage
                total_damage+=damage
            missing_HP=opponent.HP_normal-enemy_HP
            missing_HP_percent=missing_HP/enemy_HP
            final_damage=final_base_damage[self.R_skill.level-1]+final_base_damage_ratio*self.AD
            final_ex_damage=missing_HP_percent*3*final_damage
            final_damage=final_damage+final_ex_damage
            final_damage=final_damage*(100/(100+opponent.AR))
            enemy_HP=enemy_HP-final_damage
            total_damage+=final_damage
            return total_damage
            
        

    def AA(self,opponent):
        enemy_HP=opponent.HP
        missing_HP=opponent.HP_normal-enemy_HP
        damage=0
        if self.Passive_count==3:
            self.Passive_count=0
            damage_AA=(1.505*self.AD+(missing_HP*self.Passive_ex_damage_ratio[self.level-1]))*(100/(100+opponent.AR))
            damage=damage_AA
            
        else:
            damage_AA=self.AD*(100/(100+opponent.AR))
            self.Passive_count+=1
            damage=damage_AA
            
        return damage
        
        

        


    
    def simulate_damage_trade(self,p2,p1_combo,damage_p1,d,t1):
        action_p1=p1_combo.popleft()
        damage_single = 0
        if action_p1=="Q":
            if d <= self.Q_skill.attack_range:
                damage_single = self.Q(p2)
                damage_p1+=self.Q(p2)
            else:
                pass  
            t1+=self.Q_skill.cast_time
            return damage_p1,t1,damage_single,action_p1

        elif action_p1=="W":
            if d <= self.W_skill.attack_range:
                damage_single = self.W(p2)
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
                damage_single = self.R(p2)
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


Jhin_p1=Jhin()
Jhin_p2=Jhin()