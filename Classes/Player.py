class Player:
   def __init__(self,name,x,y,level,items,base_HP,base_AD,base_AP,base_AS,base_AR,base_MR,base_Cri,Attack_range,HP_per_level,AD_per_level,AP_per_level,
                AS_per_level,AS_Ratio,AR_per_level,MR_per_level,Skill_haste,base_lethality,
                base_ADpen,base_APpen,base_HPgen,size,Q_skill,W_skill,E_skill,R_skill,CC,CC_duration,AA_count=0):
      self.name=name
      self.x=x
      self.y=y
      self.level=level
      self.items=items
      self.Base_HP=base_HP
      self.Base_AD=base_AD
      self.Base_AP=base_AP
      self.Base_AS=base_AS
      self.Base_AR=base_AR
      self.Base_MR=base_MR
      self.Base_Cri=base_Cri
      self.Skill_haste=0
      self.Attack_range=Attack_range
      self.HP_per_level=HP_per_level
      self.AD_per_level=AD_per_level
      self.AP_per_level=AP_per_level
      self.AS_per_level=AS_per_level
      self.AS_Ratio=AS_Ratio
      self.AR_per_level=AR_per_level
      self.MR_per_level=MR_per_level
      self.Bonus_HP=0
      self.Bonus_AD=0
      self.Bonus_AP=0
      self.Bonus_AS=0
      self.Bonus_AR=0
      self.Bonus_MR=0
      self.Bonus_Cri=0
      if self.items:
         for item in items:
            self.Bonus_AP+=item.HP
         for item in items:
            self.Bonus_AD+=item.AD
         for item in items:
            self.Bonus_AP+=item.AP
         for item in items:
            self.Bonus_AS+=item.AS
         for item in items:
            self.Bonus_AR+=item.AR
         for item in items:
            self.Bonus_MR+=item.MR
         for item in items:
            self.Bonus_Cri+=item.Cri 
         for item in items:
            self.Skill_haste+=item.Skill_haste
      self.HP=self.Base_HP+self.Bonus_HP+self.HP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.AD=self.Base_AD+self.Bonus_AD+self.AD_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.AP=self.Base_AP+self.Bonus_AP+self.AP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.AS=self.Base_AS+(self.Bonus_AS+self.AS_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1)))*self.AS_Ratio
      self.AR=self.Base_AR+self.Bonus_AR+self.AR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.MR=self.Base_MR+self.Bonus_MR+self.MR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.Cri=self.Bonus_Cri
      self.Bonus_HP_normal=self.Bonus_HP
      self.Bonus_AD_normal=self.Bonus_AD
      self.Bonus_AP_normal=self.Bonus_AP
      self.Bonus_AS_normal=self.Bonus_AS
      self.Bonus_AR_normal=self.Bonus_AR
      self.Bonus_MR_normal=self.Bonus_MR
      self.HP_normal=self.Base_HP+self.Bonus_HP_normal+self.HP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))#ステータスの普段の値　変化させない
      self.AD_normal=self.Base_AD+self.Bonus_AD_normal+self.AD_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.AP_normal=self.Base_AP+self.Bonus_AP_normal+self.AP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.AS_normal=self.Base_AS+(self.Bonus_AS_normal+self.AS_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1)))*self.AS_Ratio
      self.AR_normal=self.Base_AR+self.Bonus_AR_normal+self.AR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.MR_normal=self.Base_MR+self.Bonus_MR_normal+self.MR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
      self.Attack_range_normal=Attack_range
      self.Cri_normal=self.Bonus_Cri
      self.base_lethality=base_lethality
      self.base_ADpen=base_ADpen
      self.base_APpen=base_APpen
      self.base_HPgen=base_HPgen
      self.size=size
      self.Q_skill=Q_skill
      self.W_skill=W_skill
      self.E_skill=E_skill
      self.R_skill=R_skill
      self.CC=CC
      self.CC_duration=CC_duration
      self.AA_count=AA_count

   def update_status(self):
         self.HP=self.Base_HP+self.Bonus_HP+self.HP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
         self.AD=self.Base_AD+self.Bonus_AD+self.AD_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
         self.AP=self.Base_AP+self.Bonus_AP+self.AP_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
         self.AS=self.Base_AS+(self.Bonus_AS+self.AS_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1)))*self.AS_Ratio
         self.AR=self.Base_AR+self.Bonus_AR+self.AR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
         self.MR=self.Base_MR+self.Bonus_MR+self.MR_per_level*(self.level-1)*(0.7025+0.0175*(self.level-1))
         self.Cri=self.Bonus_Cri

   
   
      