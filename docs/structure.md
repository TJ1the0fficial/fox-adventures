# File structure
``` mermaid
flowchart LR
	subgraph back
		main["
		<b>main.py</b>
		Handles all of the main things, like starting the webeview server.
		"]
		
		api["
		<b>api.py</b>
		Allows the transmission of data between back-end and front-end.
		"]
		api <--> |makes a <b>data object</b>| data
		
		data["
		<b>data.py</b>
		Contains all of the data classes used to prepare data. 
		(All of the data classes will inherit from a parent data class, 
		which will have a couple of useful functions.)
		"]
		
		db["
		<b>db.py</b>
		Handles the use of getting record from the databases, 
		or changing records in the database.
		"]
		
		r["
		<b>role.py</b>
		Roles affects the attributes and other things.
		"]
		
		c["
		<b>character.py</b>
		Characters posess attributes and functions to deal with other characters in various ways.
		"]
		
		r --> c
		e --> c
		
		e["
		<b>effect.py</b>
		Affects the attributes of characters.
		"]
	end
	api --> |return data| receiver
	
	subgraph databases
		user["
		<b>user.db</b>
		Designed for only one user, will have dynamic values. This means that 
		only these values will be changed during the game.
		"]
		
		item["
		<b>item.db</b>
		Every item will be saved here. They will posess json value, which will 
		need to be processed by a json reader. Treat it as an item dictionary.
		"]
	end
	db <--> user
	db <--> item
	
	subgraph front
		index["
		<b>index.html</b>
		The first page loaded. Propably the menu.
		"]
		
		receiver["
		<b>receiver.js</b>
		Handles file requests from other scripts.
		"]
	end
	receiver --> |requests data| api
```
# Fight scene

^5bc653

``` mermaid
flowchart TB
	ofs["
	<b>onFightScene</b>
	When the fights starts. This is an event.
	"]
	
	gd["
	<b>get_difficulty</b>
	The player sets the difficulty level in the beginning of the game, which will be a value added every time to the level's local difficulty.
	"]
	
	pe["
	<b>prepare_enemies</b>
	By the level, there should be a difficulty level, which would influence the strength of the enemies. Get the weights ready, attributes, etc.
	"]
	
	pt["
	<b>prepare_team</b>
	"]
	
	FM["
	<b>fight_manager</b>
	Fight manager us a function, which will let each member of a fight use their skills. Then it passes the turn to the next member.
	"]
	
	T["
	<b>onTurn</b>
	Every character has a turn. At the beginning of the turn, effects are checked if they have run out or not.
	"]
	
	V["
	<b>Victory</b>
	Shows a dialogue menu based on what the conclusion of the battle is.
	"]
	
	ofs --> gd
	ofs --> pe
	ofs --> pt
	
	pt --> FM
	pe --> FM
	gd --> FM

	FM --> V
```
# Databases
A lot of the databases will have tables, that follow a certain pattern.
The idea is that we have a name table, where the name is saved, then in another table all of the stuff which is connected to the thing which has the name. Like items, or effects. Effects may grant either health increase, or damage increase and etc. This saves memory and it is a lot better, because this way we don't have to worry about duplicates.

Use case would be to get all of the attributes from dict using the name of the effect, item, etc.
Also, attributes are integers, they point to an enum class inside attribute.py. Attributes are like HEAL,DAMAGE,SPEED,etc.
We can abuse the sql query, as it is well optimised for this purpose.
``` mermaid
erDiagram
	direction LR
	subgraph static.db
		item_name {
			integer id
			text name
		}
		
		item_dict {
			int id
			integer nameid
			integer attribute
			integer value
		}
		
		itemn ||--|| itemd : "nameid"
		

		effect_name {
			integer id
			text name
		}
		
		effect_dict {
			integer id
			integer nameid
			integer attribute
			integer value
		}
		
		effectn ||--|| effectd : "nameid"
		
		character {
			integer id
			integer name
			integer health
			float defense "percentage taken out of incoming damage between 0 and 1"
			integer damage
			integer speed
			
		}
	end
	
	subgraph user.db
		quest_name {
			integer id
			text name
		}
		
		quest_req[quest_requirement] {
			integer id
			integer nameid
			integer requirement
			integer value
		}
		
		quest_name ||--|| quest_req : "nameid"
	end
```
# Exported File Structure
x/SzilyStudio/FoxAdventures/
/databases/...

I didn't think about this before hand. AI mentioned a module for this.
``` python
import os
from platformdirs import user_data_dir

save_dir = user_data_dir(appname="MyGame", appauthor="MyStudio")
os.makedirs(save_dir, exist_ok=True)

db_path = os.path.join(save_dir, "save.db")
```
Seems pretty useful. Will use it later, much later.
Maybe separate the usage between venv and normal.
Like check if the program runs in a virtual environment, and if not, generate the files.
We will have to add the static databases.

Also, pyinstaller is the tool to make .exe executable files. I also have to figure that out later.