import json,unittest
from pathlib import Path
from copy import deepcopy
try:import jsonschema
except ImportError:jsonschema=None

@unittest.skipUnless(jsonschema,'Optional dev dependency jsonschema not installed')
class SchemaTests(unittest.TestCase):
    def setUp(self):
        root=Path(__file__).parent.parent
        self.schema=json.loads((root/'finding_bundle.schema.json').read_text())
        self.bundle=json.loads((root/'fixtures/f001.findings.json').read_text())
    def test_actual_pilot_bundle_passes_declared_schema(self):
        jsonschema.Draft202012Validator.check_schema(self.schema)
        jsonschema.Draft202012Validator(self.schema,format_checker=jsonschema.FormatChecker()).validate(self.bundle)
    def test_claim_without_scope_rejected(self):
        b=deepcopy(self.bundle);del b['records'][5]['scope']
        with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(b,self.schema)
