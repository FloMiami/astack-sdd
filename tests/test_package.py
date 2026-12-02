import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED = {'write-spec', 'write-plan', 'execute', 'verify', 'learn'}

class PackageChecks(unittest.TestCase):
    def test_manifest_and_marketplace(self):
        market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
        self.assertEqual(market['name'], 'astack-sdd-marketplace')
        self.assertEqual(len(market['plugins']), 1)
        entry = market['plugins'][0]
        plugin = ROOT / entry['source']
        self.assertTrue(plugin.resolve().is_relative_to(ROOT))
        manifest = json.loads((plugin / '.claude-plugin/plugin.json').read_text())
        self.assertEqual(entry['name'], manifest['name'])
        self.assertEqual(manifest['name'], 'astack-sdd')
        self.assertRegex(manifest['version'], r'^\d+\.\d+\.\d+$')

    def test_five_manual_skills(self):
        skills = ROOT / 'plugins/astack-sdd/skills'
        self.assertEqual({p.name for p in skills.iterdir() if p.is_dir()}, EXPECTED)
        for name in EXPECTED:
            with self.subTest(skill=name):
                content = (skills / name / 'SKILL.md').read_text()
                opening, front, body = content.split('---', 2)
                self.assertEqual(opening, '')
                fields = dict(line.split(': ', 1) for line in front.strip().splitlines())
                self.assertEqual(fields['name'], name)
                self.assertEqual(fields['disable-model-invocation'], 'true')
                self.assertNotIn('allowed-tools', fields)
                self.assertIn('$ARGUMENTS', body)
                self.assertLess(len(body.split()), 600)

    def test_no_automatic_components(self):
        plugin = ROOT / 'plugins/astack-sdd'
        for name in ('hooks', 'agents', '.mcp.json', 'settings.json', 'commands'):
            self.assertFalse((plugin / name).exists(), name)
        self.assertFalse((ROOT / 'CLAUDE.md').exists())

    def test_readme_mentions_all_commands(self):
        readme = (ROOT / 'README.md').read_text()
        for name in EXPECTED:
            self.assertIn('/astack-sdd:' + name, readme)
        self.assertIn('Alfonso Graziano', readme)
        self.assertIn('/plugin marketplace add ', readme)

if __name__ == '__main__':
    unittest.main()
