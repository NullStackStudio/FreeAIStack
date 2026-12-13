import pathlib
import re
import shutil
import subprocess
import unittest


class ComparisonTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'Node.js required')
    def test_selection_limit_and_removal(self):
        html = (pathlib.Path(__file__).resolve().parents[1] / 'index.html').read_text()
        logic = re.search(r'const chosen=new Set\(\);\nfunction toggleChoice\(name\)\{[^\n]+\}', html).group()
        subprocess.run(['node', '-e', logic + '''
const assert=require('node:assert/strict');
for(const name of ['A','B','C','D']) toggleChoice(name);
assert.deepEqual([...chosen], ['A','B','C']);
toggleChoice('B'); toggleChoice('D');
assert.deepEqual([...chosen], ['A','C','D']);
chosen.clear(); assert.equal(chosen.size,0);
'''], check=True)
