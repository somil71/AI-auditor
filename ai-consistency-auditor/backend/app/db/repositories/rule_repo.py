from typing import List
from app.models.rule import Rule
from app.core.database import database

# Shared in-memory store (used when MongoDB is not available)
_in_memory_rules = []

class RuleRepository:
    def __init__(self):
        if database.db:
            self.collection = database.db["rules"]
            self.use_mongo = True
        else:
            self.rules = _in_memory_rules  # Use shared store
            self.use_mongo = False

    async def save(self, rule: Rule):
        if self.use_mongo:
            await self.collection.insert_one(rule.dict())
        else:
            self.rules.append(rule)

    async def get_all(self) -> List[Rule]:
        if self.use_mongo:
            rules = await self.collection.find().to_list(length=None)
            return [Rule(**rule) for rule in rules]
        else:
            return self.rules

    async def get_by_id(self, rule_id: int) -> Rule:
        if self.use_mongo:
            rule = await self.collection.find_one({"id": rule_id})
            return Rule(**rule) if rule else None
        else:
            return next((rule for rule in self.rules if rule.id == rule_id), None)

    async def update(self, rule_id: int, updated_rule: Rule):
        if self.use_mongo:
            await self.collection.update_one({"id": rule_id}, {"$set": updated_rule.dict()})
        else:
            for i, rule in enumerate(self.rules):
                if rule.id == rule_id:
                    self.rules[i] = updated_rule
                    break

    async def delete(self, rule_id: int):
        if self.use_mongo:
            await self.collection.delete_one({"id": rule_id})
        else:
            self.rules = [rule for rule in self.rules if rule.id != rule_id]