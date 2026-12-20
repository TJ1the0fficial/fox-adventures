import role

class Character:
    # role
    _role : role.Role

    # health
    _health : int
    _max_health : int
    _max_health_modifier : float = 1.0

    health_change : dict[str,int] = {"from" : 0, "to" : 0}

    # defense
    _defense : float # it defends a percent of the damage
    _defense_modifier : float = 1.0

    # damage
    _damage : int
    _damage_modifier : float = 1.0
    _critical_chance : float = 0.0

    # speed
    _speed : int
    _speed_modifier : float = 1.0

    # effects
    effects = []

    # inventory
    inventory : dict[str,int] = {
        "tool" : 0
    }

    def __init__(
        self,role : role.Role,
        max_health : int,
        defense : float,
        damage : int,
        speed : int
    ) -> None:
        self._role = role

        self._max_health = max_health
        self._max_health_modifier = 1.0
        self._health = max_health
        self.health_change = {"from" : 0, "to" : 0}

        self._defense = defense
        self._defense_modifier = 1.0

        self._damage = damage
        self._damage_modifier = 1.0

        self._speed_modifier = 1.0
        self._speed = speed

        self.effects = []

    def __str__(): #type: ignore
        return "character"

    # calculations
    def calc_max_health(self) -> int:
        return int(self._max_health * self._max_health_modifier)

    def calc_defense(self) -> float:
        return self._defense * self._defense_modifier

    def calc_damage(self) -> int:
       return int(self._damage * self._damage_modifier)

    def calc_speed(self) -> int:
        return int(self._speed * self._speed_modifier)

    # miscellanous
    def has_health_changed(self) -> bool:
        return self.health_change["from"] == self.health_change["to"]

    def is_dead(self) -> bool:
        return self._health <= 0

    def apply_damage(self,damage : int):
        self.health_change["from"] = self._health
        self._health -= damage - int(damage * self.calc_defense())
        self.health_change["to"] = self._health

    def apply_healing(self,healing : int):
        self._health = min(self._health + healing, self.calc_max_health())

    def roll_effects(self): # like a revolver, check for ran out effects
        for i in range(len(self.effects)):
            effect = self.effects[i]
            if (effect):
                self.effects.remove(effect)
