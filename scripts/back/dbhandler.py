import sqlite3
import os
from pathlib import Path

from item import Item
from attribute import AttributeTypes

cwd : Path = Path(os.getcwd())
wd : Path = cwd.parent.parent
database : Path = wd / "databases"
staticdb : Path = database / "static.db" # read only stuff, during run time the values in this database won't be changed
userdb : Path = database / "user.db" # user stuff, which will be manipulated

def _add_item(cur : sqlite3.Cursor,new_item : Item):
    rest_test = cur.execute(f"select name from name exist name='{new_item.name}'")

    if (rest_test.fetchone() == False):
        return

    cur.execute(f"insert into name(name) values('{new_item.name}')")
    res_name = cur.execute(f"select nameid from name where name='{new_item.name}'").fetchone()

    for attribute in new_item.attributes:
        cur.execute(f"insert into dict(nameid,attribute,value) values('{res_name}','{attribute.name}',{new_item.attributes[attribute]})")

def add_items(new_items : list[Item]):
    con = sqlite3.connect(database=staticdb)
    cur = con.cursor()

    for item in new_items:
        _add_item(cur,item)

# probably never call this one unless necessary :)
def reset():
    # remove both
    os.remove(staticdb)
    os.remove(userdb)

    # create both
    with open(staticdb,"w") as static:
        static.close()

    with open(userdb,"w") as user:
        user.close()

    # static tables
    con = sqlite3.connect(staticdb)
    cur = con.cursor()
    cur.execute("create table item_name(id integer primary key unique not null, name text unique);")
    cur.execute("create table item_dict(id integer primary key unique not null, nameid integer not null, attribute integer, value integer, foreign key (nameid) references item_name(id));")

    cur.execute("create table effect_name(id integer primary key unique not null, name text unique);")
    cur.execute("create table effect_dict(id integer primary key unique not null, nameid integer not null, attribute integer, value integer, foreign key (nameid) references effect_name(id));")
    con.close()

    # dynamic tables
    con = sqlite3.connect(userdb)
    cur = con.cursor()

    cur.execute("create table quest_name(id integer primary key unique not null, name text)")
    cur.execute("create table quest_req(id integer primary key unique not null, nameid integer not null, requirement integer not null, value integer not null)")
    con.close()
