import hcl2
from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1]

def permit(values):
    if values['operator_role'] != 'continuity-governor': raise ValueError('FORBIDDEN')
    if not values['supplier_id'].startswith('SUP-') or not values['approval_ticket'].startswith('BCP-'): raise ValueError('VALIDATION')
    if values['current_state'] != 'risk-assessed': raise ValueError('CONFLICT')
    if values['primary_region'] == values['recovery_region'] or not 0 < values['rto_minutes'] <= 240: raise ValueError('VALIDATION')
    return {'status': 'continuity-approved', 'supplier_id': values['supplier_id']}

def valid(): return {'supplier_id':'SUP-247','operator_role':'continuity-governor','approval_ticket':'BCP-247','primary_region':'ap-south-1','recovery_region':'ap-southeast-1','rto_minutes':60,'current_state':'risk-assessed'}

class ContinuityGovernanceTests(unittest.TestCase):
    def test_hcl_module_defines_resource_and_preconditions(self):
        with (ROOT / 'main.tf').open() as stream: parsed = hcl2.load(stream)
        self.assertEqual(parsed['resource'][0]['terraform_data']['supplier_continuity_governance']['input'], '${local.recovery_record}')
        self.assertEqual((ROOT / 'main.tf').read_text().count('precondition'), 4)
    def test_approved_supplier_continuity_policy(self):
        self.assertEqual(permit(valid())['status'], 'continuity-approved')
    def test_authorization_validation_and_conflict_controls(self):
        cases = [('operator_role','operator','FORBIDDEN'), ('supplier_id','invalid','VALIDATION'), ('current_state','active','CONFLICT'), ('rto_minutes',0,'VALIDATION')]
        for field,value,code in cases:
            values=valid(); values[field]=value
            with self.assertRaisesRegex(ValueError, code): permit(values)

if __name__ == '__main__': unittest.main()

