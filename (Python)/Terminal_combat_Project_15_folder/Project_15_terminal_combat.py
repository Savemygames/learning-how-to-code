import Mob_class as Mob_class

Enemy1 :Mob_class.Enemy = Mob_class.Enemy(True , "Enemy2" , 50 , 10 , 25)
Player1 :Mob_class.Player =  Mob_class.Player(True , "Player1" , 100 , 25)

Enemy1.Attack(Player1)
print(vars(Enemy1) , vars(Player1))