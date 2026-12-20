import json
import unittest
from pathlib import Path
from bootstrap import render, validate, unique, ROLES


class Config(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name('workers.json').read_text(), object_pairs_hook=unique)

    def test_roster(self):
        validate(self.data)
        self.assertEqual(len(ROLES), 12)
        self.data['workers']['H1']['mode'] = 'hold'
        validate(self.data)

    def test_refuse_drift(self):
        for field, value in [('role','engineering'), ('mode','go'), ('focus',' '), ('permission','write')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.setUp()
                self.data['workers']['H1'][field] = value
                validate(self.data)
        with self.assertRaises(ValueError):
            json.loads('{"R1":1,"R1":2}', object_pairs_hook=unique)

    def test_guardrails(self):
        for key in ROLES:
            if key == 'L1':
                with self.assertRaises(ValueError):
                    render(key)
                continue
            prompt = render(key)
            self.assertIn('workers.'+key, prompt)
            self.assertIn('roles.'+ROLES[key], prompt)
            self.assertIn('workers.json', prompt)
            if key.startswith('V'):
                self.assertIn('No self-review', prompt)
            if key.startswith('H'):
                self.assertIn('No admission, writes', prompt)

    def test_research_lanes(self):
        for n in '123':
            prompt = render('R'+n)
            self.assertIn('send commands only via research/commands-w'+n, prompt)
            self.assertIn('after accepted admission', prompt)
            self.assertIn('research/project-coordination:lab/factory/decisions/', prompt)
            self.assertIn('Stop on contrary routing', prompt)
            self.assertNotIn('research/commands-w'+n+' only', prompt)
