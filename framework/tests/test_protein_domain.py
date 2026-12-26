import hashlib
import json
import unittest
from ls_framework.protein import assess_protein

def record(uncertain=False):
    raw=b">r1\nAX\n" if uncertain else b">r1\nAA\n"
    seq=b"AX" if uncertain else b"AA"
    a={"schema_version":"1.0.0","kind":"PROTEIN_FASTA_COMPOSITION_AUDIT","source_sha256":hashlib.sha256(raw).hexdigest(),
       "record_count":1,"residue_count":2,"records":[{"id":"r1","length":2,"sequence_sha256":hashlib.sha256(seq).hexdigest(),
       "canonical_residues":1 if uncertain else 2,"uncertain_residues":1 if uncertain else 0,
       "counts":{"A":1,"X":1} if uncertain else {"A":2},"uncertain_positions":[2] if uncertain else [],"uncertain_positions_truncated":False}],
       "status":"WARN_UNCERTAIN_RESIDUES" if uncertain else "PASS",
       "scope":"Protein FASTA parsing and residue composition only",
       "not_verified":["sequence biological identity","sequence accuracy against external databases","protein function","protein structure"]}
    return raw,a

class TestProteinDomain(unittest.TestCase):
    def test_valid_and_uncertainty(self):
        for u,s in [(False,"PASS"),(True,"INDETERMINATE")]:
            data,report=record(u)
            self.assertEqual(assess_protein(data,json.dumps(report).encode())["status"],s)
    def test_count_and_input_tamper(self):
        data,report=record()
        report["records"][0]["canonical_residues"]=1
        self.assertEqual(assess_protein(data,json.dumps(report).encode())["status"],"FAIL")
        data,report=record()
        self.assertEqual(assess_protein(data+b"X",json.dumps(report).encode())["status"],"FAIL")
    def test_pdb_domain_report(self):
        data=b"synthetic PDB"
        report={"schema_version":"1.0.0","kind":"PROTEIN_PDB_CA_AUDIT","source_sha256":hashlib.sha256(data).hexdigest(),
          "model_scope":"first model only","chain_count":1,"observed_ca_count":2,"chains":[{"chain":"A","observed_ca_residues":2,
          "observed_sequence_sha256":"b"*64,"nonstandard_residues":0,"residue_codes":{"A":2}}],"status":"PASS","warnings":[],
          "not_verified":["full protein sequence","missing residues or coordinate completeness","chemical correctness","steric validity","structural quality or fold accuracy"]}
        self.assertEqual(assess_protein(data,json.dumps(report).encode())["status"],"PASS")
        report["chains"][0]["residue_codes"]={"A":1}
        self.assertEqual(assess_protein(data,json.dumps(report).encode())["status"],"FAIL")
