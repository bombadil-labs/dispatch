import json
from datetime import date
from pathlib import Path
from unittest import TestCase
from priorities import validate, rank, unique


class Priorities(TestCase):
    def setUp(self):
        self.cfg = json.loads(Path(__file__).with_name("priorities.json").read_text(), object_pairs_hook=unique)
        validate(self.cfg)
        self.day = date(2026,12,19)
        self.cfg["tasks"] = [dict(lab="research-lab", id=i, priority=i, expires=str(self.day), why="test") for i in ("P4","P0","P1","P3")]
        self.cfg["interests"] = [dict(topic="test", weight="high", expires=str(self.day))]
        self.items = [dict(lab="research-lab",id=i) for i in ["P4","normal","P1","P0","P3","matched"]]
        self.items[-1]["topics"] = ["test"]

    def test_priority_before_interest_and_no_injection(self):
        self.assertEqual([x["id"] for x in rank(self.cfg,self.items,self.day)], ["P0","P1","matched","normal","P3"])
        self.assertEqual(rank(self.cfg,[],self.day), [])

    def test_expiry_and_scope(self):
        self.assertEqual(rank(self.cfg,self.items,date(2026,12,20)), self.items)
        other = [dict(lab="engineering-lab",id="P4")]
        self.assertEqual(rank(self.cfg,other,self.day), other)

    def test_invalid(self):
        for field in ("tasks","interests"):
            with self.assertRaises(ValueError):
                validate({**self.cfg,field:self.cfg[field]*2})
        with self.assertRaises(ValueError):
            validate({**self.cfg,"mix":{"directed":99,"explore":1,"revisit":0}})
        self.cfg["tasks"][0]["expires"]="never"
        with self.assertRaises(ValueError):
            validate(self.cfg)
