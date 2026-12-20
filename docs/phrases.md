- **data** : An object from Data class or it's inherited classes.
- **record** : Data from the database.
- **scene** : An html file. Existing for a certain purpose. No general html files!
- **level** : Not user level, but the level the user is playing on!
- **team** : Team is referring to the player's team. Couldn't give a better name.
--- 
- **difficulty** : Global difficulty added to local difficulty. May allow more difficult enemies.
- **local difficulty** : Every level will have a local difficulty, which will set the strength of the enemies.
--- 
- **weights** : This is a concept, where a decision is made based on the weight of certain attributes. For example, an enemy has to decide whether it should attack, defend or heal. The enemy can do that by weighting all of the attribute values. Not every enemy will have healing capability. Most of them will probably have defense skills. Which means the enemy has opportunities to chose from. It can either attack, of use defense. Also, it may favor certain party members. If a team member has less health than the others, the enemy might rather choose that member instead of the other which has more health.
  Example : 
  ```mermaid 
  flowchart TB
	  A[Abdi Hp : 100]
	  B[Gál Hp : 78]
	  C[Goblin Hp : 80]
	  A --> C
	  B --> C
	  C --> |Has the least health| B
  ```
  The weights will also be influenced by their classes. The **Goblin** might rather attack the weak, while a **Skeleton Knight** would rather attack the strong. This way a **Taunt** skill to attract enemies. (**Goblin** and **Skeleton Knight** were just examples. Not guaranteed in the game.)
- **role** : Every member and enemy should have a role (rpg class) determining strength and weaknesses. Like maybe we could make a mechanic, where an enemy could dodge an attack if it is fast enough, so Tanks could be strong, but weak against fast enemies.
- **skills** : Every available attack, skill will be just called skill for the ease of not confusing them.