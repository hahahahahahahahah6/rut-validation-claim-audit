import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from rut_validation_claim_audit.audit import audit, claims, evidence, prose
from rut_validation_claim_audit.phrases import RUTVALIDATION, NORUTVALIDATION, GENERIC_NAMES, README_PROSE_BAN
ROOT = Path(__file__).resolve().parents[1]

# Every stdnum.cl.rut/run/vat evidence route form, written out as literals
# (not built by concatenation) so the coverage check can see each one.
POSITIVE_FORMS = (
    'from stdnum.cl.rut import validate as v\nv(x)',
    'from stdnum.cl.rut import validate\nvalidate(x)',
    'import stdnum.cl.rut as rt\nrt.validate(x)',
    'import stdnum.cl.rut\nstdnum.cl.rut.validate(x)',
    'from stdnum.cl import rut\nrut.validate(x)',
    'import stdnum\nstdnum.cl.rut.validate(x)',
    'import stdnum.cl as cl\ncl.rut.validate(x)',
    'from stdnum.cl.rut import is_valid as iv\niv(x)',
    'from stdnum.cl.rut import is_valid\nis_valid(x)',
    'import stdnum.cl.rut as rt\nrt.is_valid(x)',
    'import stdnum.cl.rut\nstdnum.cl.rut.is_valid(x)',
    'from stdnum.cl import rut\nrut.is_valid(x)',
    'import stdnum\nstdnum.cl.rut.is_valid(x)',
    'import stdnum.cl as cl\ncl.rut.is_valid(x)',
    'from stdnum.cl.run import validate as v\nv(x)',
    'from stdnum.cl.run import validate\nvalidate(x)',
    'import stdnum.cl.run as rt\nrt.validate(x)',
    'import stdnum.cl.run\nstdnum.cl.run.validate(x)',
    'from stdnum.cl import run\nrun.validate(x)',
    'import stdnum\nstdnum.cl.run.validate(x)',
    'import stdnum.cl as cl\ncl.run.validate(x)',
    'from stdnum.cl.run import is_valid as iv\niv(x)',
    'from stdnum.cl.run import is_valid\nis_valid(x)',
    'import stdnum.cl.run as rt\nrt.is_valid(x)',
    'import stdnum.cl.run\nstdnum.cl.run.is_valid(x)',
    'from stdnum.cl import run\nrun.is_valid(x)',
    'import stdnum\nstdnum.cl.run.is_valid(x)',
    'import stdnum.cl as cl\ncl.run.is_valid(x)',
    'from stdnum.cl.vat import validate as v\nv(x)',
    'from stdnum.cl.vat import validate\nvalidate(x)',
    'import stdnum.cl.vat as rt\nrt.validate(x)',
    'import stdnum.cl.vat\nstdnum.cl.vat.validate(x)',
    'from stdnum.cl import vat\nvat.validate(x)',
    'import stdnum\nstdnum.cl.vat.validate(x)',
    'import stdnum.cl as cl\ncl.vat.validate(x)',
    'import stdnum.cl\nstdnum.cl.vat.validate(x)',
    'from stdnum.cl.vat import is_valid as iv\niv(x)',
    'from stdnum.cl.vat import is_valid\nis_valid(x)',
    'import stdnum.cl.vat as rt\nrt.is_valid(x)',
    'import stdnum.cl.vat\nstdnum.cl.vat.is_valid(x)',
    'from stdnum.cl import vat\nvat.is_valid(x)',
    'import stdnum\nstdnum.cl.vat.is_valid(x)',
    'import stdnum.cl as cl\ncl.vat.is_valid(x)',
    'import stdnum.cl\nstdnum.cl.vat.is_valid(x)',
    'import stdnum.cl\nstdnum.cl.rut.validate(x)',
    'import stdnum.cl\nstdnum.cl.rut.is_valid(x)',
    'import stdnum.cl\nstdnum.cl.run.validate(x)',
    'import stdnum.cl\nstdnum.cl.run.is_valid(x)',
)

class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, count in ((RUTVALIDATION, 50), (NORUTVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(set(values)), count)
            self.assertEqual(len(values), count)
        self.assertFalse(set(RUTVALIDATION) & set(NORUTVALIDATION))
        self.assertEqual(set(README_PROSE_BAN), set(RUTVALIDATION + NORUTVALIDATION))
        self.assertTrue(all(any(y in n for y in RUTVALIDATION) for n in NORUTVALIDATION))
        self.assertTrue(all(n.replace('_', ' ') in RUTVALIDATION for n in GENERIC_NAMES))

    def test_claims(self):
        for phrase in RUTVALIDATION:
            with self.subTest(phrase=phrase): self.assertTrue(claims(phrase)[0])
        for phrase in NORUTVALIDATION:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate rut\n```')), (False, False))
        self.assertEqual(claims(prose('`validate rut`')), (True, False))
        for value, expected in [('documented rut validation claim false', (True, False)), ('rut validation claim audit', (True, False)), ('documented no rut validation claim false', (False, True))]: self.assertEqual(claims(value), expected)

    def test_stdnum(self):
        for source in POSITIVE_FORMS:
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('from stdnum.cl.rut import validate\nx = validate(x)', 'from stdnum.cl import rut\nresult = rut.is_valid(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)', 'import stdnum\nstdnum.rut.validate(x)', 'import stdnum.rut\nstdnum.rut.validate(x)', 'from stdnum import rut\nrut.validate(x)', 'rut.validate(x)', 'from stdnum.au.acn import validate\nvalidate(x)', 'from stdnum.cl.rut import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.cl.rut import validate\nclass validate: pass\nvalidate(x)', 'from stdnum.cl.rut import validate\nvalidate = x\nvalidate(v)', 'from stdnum.cl.rut import validate\nvalidate: str = x\nvalidate(v)', 'from stdnum.cl.rut import validate\nwith x as validate: pass\nvalidate(v)', 'from stdnum.cl.rut import validate\nasync with x as validate: pass\nvalidate(v)', 'from stdnum.cl import rut\nrut = 2\nrut.validate(x)', 'from stdnum.cl import rut\ndef rut(): pass\nrut.validate(x)', 'from stdnum.cl import rut\nwith x as rut: pass\nrut.validate(x)', 'from stdnum.cl import rut\nasync with x as rut: pass\nrut.validate(x)', 'from stdnum.cl.rut import *\nvalidate(x)', 'from stdnum.cl.rut import validate', 'import stdnum.cl.rut', 'from stdnum.cl.rut import validate\nvalidate'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.cl import rut, run, vat
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat, ValidationError, InvalidComponent
        except ImportError: return
        for v in ('76086428-5','12531909-2','12.531.909-2','CL 12531909-2','76.086.428-5','000000000','111111111','222222222','999999999','00000006K','00000006-k'):
            self.assertIs(rut.is_valid(v), True)
        for v in ('12531909-3','76086428-0','76086428-k','7608642855','',None,760864285,b'760864285',0,1.5,{'a': 1},['760864285','X']):
            self.assertIs(rut.is_valid(v), False)
        self.assertIs(rut.is_valid(['760864285']), True)
        self.assertIs(rut.is_valid(('760864285',)), True)
        for v, expected in [('76086428-5','760864285'),('760864285','760864285'),('76.086.428-5','760864285'),('76 086 428 5','760864285'),('76.086.428.5','760864285'),('CL 12531909-2','125319092'),('CL12531909-2','125319092'),('cl 12531909-2','125319092'),('CL125319092','125319092'),('12531909-2','125319092'),('12.531.909-2','125319092'),('00000006-K','00000006K'),('00000006-k','00000006K'),('00000006K','00000006K'),('0000006-K','0000006K'),('0000006-k','0000006K'),('00000000-0','000000000'),('000000000','000000000'),('00000001-9','000000019'),('11111111-1','111111111'),('1111111-4','11111114'),('1234567-4','12345674'),('12345678-5','123456785'),('76086428-5 ','760864285'),(' 76086428-5','760864285'),('  76086428-5  ','760864285'),('76086428--5','760864285'),('76086428..5','760864285'),('76086428-5.','760864285'),('76086428-5\n','760864285'),('76086428\u00a0-5','760864285'),('76\u2003086\u2003428-5','760864285'),('\uff17\uff16\uff10\uff18\uff16\uff14\uff12\uff18-\uff15','760864285')]: self.assertEqual(rut.validate(v), expected)
        for v in [['760864285'], ('760864285',)]: self.assertEqual(rut.validate(v), '760864285')
        for exc, vals in [(InvalidChecksum,('12531909-3','76086428-0','76086428-k','76086428.','76086428','7608642-5','00000006-0','76086428-a')),(InvalidLength,('7608642855','76086428555','76086428-5X','X76086428-5','CL CL76086428-5','',' ','-','K','CL','76086\t428-5','76086428\n-5','76086428=5')),(InvalidFormat,('76086A28-5','7608642A-5','\u0667\u0666\u0660\u0668\u0666\u0664\u0662\u0668-\u0665'))]:
            for v in vals:
                with self.assertRaises(exc): rut.validate(v)
        for v in [None,760864285,760864285.0,b'760864285',0,1.5,True]:
            with self.assertRaises(InvalidFormat): rut.validate(v)
        for v in [{'a': 1}, ['760864285','X']]:
            with self.assertRaises(InvalidLength): rut.validate(v)
        self.assertTrue(hasattr(rut,'calc_check_digit')); self.assertFalse(hasattr(rut,'calc_check_digits'))
        self.assertFalse(hasattr(rut,'to_run')); self.assertFalse(hasattr(rut,'from_run')); self.assertFalse(hasattr(rut,'to_vat'))
        for v, expected in [('76086428','5'),('12531909','2'),('00000000','0'),('11111111','1'),('99999999','9'),('12345678','5'),('1234567','4'),('1111111','4'),('00000001','9'),('00000006','K'),('0000006','K'),('760864285','9'),('7608642855','1'),('518','5'),('','0')]: self.assertEqual(rut.calc_check_digit(v),expected)
        with self.assertRaises(ValueError) as caught: rut.calc_check_digit('76086A28')
        self.assertNotIsInstance(caught.exception, ValidationError)
        for v, expected in [('76086428-5','760864285'),('76.086.428-5','760864285'),('CL 12531909-2','125319092'),('cl12531909-2','125319092'),('CL',''),(' 76086428-5 ','760864285'),('76086428-5.','760864285'),('76086428--5','760864285'),('76086 428-5','760864285'),('76086428=5','76086428=5'),('76086428/5','76086428/5'),('76086428_5','76086428_5'),('76086428\u00a0-5','760864285'),('\uff17\uff16\uff10\uff18\uff16\uff14\uff12\uff18-\uff15','760864285'),('','')]: self.assertEqual(rut.compact(v),expected)
        for v, expected in [('125319092','12.531.909-2'),('760864285','76.086.428-5'),('76086428-5','76.086.428-5'),('00000006K','00.000.006-K'),('00000006-k','00.000.006-K'),('76086428','7.608.642-8'),('7608642855','760.864.285-5'),('1234567','.123.456-7'),('1','..-1'),('12','..1-2')]: self.assertEqual(rut.format(v),expected)
        with self.assertRaises(IndexError): rut.format('')
        self.assertIs(run,rut); self.assertIs(vat,rut); self.assertEqual(run.validate('76086428-5'),'760864285'); self.assertIs(vat.is_valid('12531909-2'),True)
        self.assertEqual(vat.calc_check_digit('76086428'),'5'); self.assertEqual(vat.format('125319092'),'12.531.909-2'); self.assertEqual(run.format('125319092'),'12.531.909-2')
        self.assertEqual(InvalidLength.__mro__[:3], (InvalidLength, InvalidFormat, ValidationError))
        self.assertEqual(InvalidFormat.__mro__[:2], (InvalidFormat, ValidationError))
        self.assertEqual(InvalidChecksum.__mro__[:2], (InvalidChecksum, ValidationError))
        self.assertEqual(InvalidComponent.__mro__[:2], (InvalidComponent, ValidationError))
        self.assertEqual(ValidationError.__mro__[:2], (ValidationError, ValueError))
        from stdnum.au import acn, abn, tfn
        self.assertEqual(acn.validate('004085616'), '004085616')
        self.assertIs(acn.is_valid('004085616'), True)
        self.assertIs(acn.is_valid('111111111'), False)
        with self.assertRaises(InvalidChecksum): acn.validate('999 999 999')
        self.assertEqual(acn.calc_check_digit('00408561'), '6')
        self.assertEqual(abn.validate('51824753556'), '51824753556')
        with self.assertRaises(InvalidChecksum): abn.validate('00000000000')
        self.assertIs(abn.is_valid('51824753556'), True)
        self.assertIs(abn.is_valid('51824753557'), False)
        self.assertEqual(abn.calc_check_digits('824753556'), '51')
        self.assertEqual(tfn.validate('123456782'), '123456782')
        self.assertEqual(tfn.validate('123 456 782'), '123456782')
        with self.assertRaises(InvalidChecksum): tfn.validate('123456783')
        self.assertIs(tfn.is_valid('123456782'), True)
        self.assertIs(tfn.is_valid('123456783'), False)
        try:
            import idutils
        except ImportError: return
        names = ('is_ads','is_arrayexpress_array','is_arrayexpress_experiment','is_arxiv','is_arxiv_post_2007','is_arxiv_pre_2007','is_ascl','is_bioproject','is_biosample','is_cstr','is_doi','is_email','is_ensembl','is_genome','is_geo','is_gnd','is_hal','is_handle','is_openalex','is_pmcid','is_raid','is_refseq','is_ror','is_rrid','is_sha1','is_sra','is_uniprot','is_wikidata','is_ark','is_ean','is_ean13','is_ean8','is_isbn','is_isbn10','is_isbn13','is_isni','is_issn','is_istc','is_lsid','is_orcid','is_pmid','is_purl','is_rfc3987_ipath_absolute','is_rfc3987_iri','is_swh','is_url','is_urn','is_viaf')
        self.assertEqual(len(names), 48)
        for probe, match, none, false in [('760864285',{'is_pmid','is_viaf'},28,18),('125319092',{'is_gnd','is_pmid','is_viaf'},27,18),('000000000',{'is_pmid','is_ror'},27,19),('00000006K',set(),29,19),('12.531.909-2',set(),29,19)]:
            got_match = set(); got_none = 0; got_false = 0
            for name in names:
                result = getattr(idutils, name)(probe)
                if result is None: got_none += 1
                elif result is False: got_false += 1
                else: got_match.add(name)
            self.assertEqual(got_match, match); self.assertEqual(got_none, none); self.assertEqual(got_false, false)
        self.assertEqual(idutils.detect_identifier_schemes('760864285'), ['pmid'])
        self.assertEqual(idutils.detect_identifier_schemes('125319092'), ['gnd', 'pmid'])
        self.assertEqual(idutils.detect_identifier_schemes('000000000'), ['ror', 'pmid'])
        self.assertEqual(idutils.detect_identifier_schemes('00000006K'), [])
        self.assertEqual(idutils.detect_identifier_schemes('12.531.909-2'), [])
        for scheme in ('rut', 'run', 'vat'):
            self.assertEqual(idutils.normalize_pid('760864285', scheme), '760864285')
            self.assertEqual(idutils.to_url('760864285', scheme), '')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)'))
                self.assertTrue(evidence('from module import '+name+' as v\nv(x)'))
                self.assertFalse(evidence(name+'(x)'))
        self.assertTrue(evidence('x = thing()\nx.validate_rut(v)'))
        self.assertTrue(evidence('from module import validate_rut\nvalidate_rut(v)'))
        self.assertTrue(evidence('from module import validate_rut as v\nv(x)'))
        self.assertTrue(evidence('obj.validate_rut(x)'))
        self.assertFalse(evidence('def validate_rut(x): pass\nvalidate_rut(x)'))
        for module, attr in [('validators','rut'),('idutils','is_rut')]:
            try: lib=__import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(lib,attr))

    def test_not_evidence(self):
        for module, names in [('stdnum.cl.rut',['compact','clean','format','calc_check_digit']),('stdnum.cl.run',['compact','format','calc_check_digit']),('stdnum.cl.vat',['compact','format','calc_check_digit']),('stdnum.au.acn',['validate','is_valid','calc_check_digit']),('stdnum.au.abn',['validate','is_valid','calc_check_digits']),('stdnum.au.tfn',['validate','is_valid']),('stdnum.luhn',['validate','is_valid']),('stdnum.isin',['validate','is_valid']),('validators',['isin','rut']),('idutils',['is_pmid','is_viaf','is_gnd','is_ror','is_handle','is_rfc3987_iri','is_email','is_url','is_urn','is_lsid']),('stdnum.pl.pesel',['validate']),('stdnum.fr.siren',['validate']),('stdnum.nl.bsn',['validate']),('stdnum.es.dni',['validate']),('stdnum.isni',['validate']),('re',['match','search','fullmatch'])]:
            for name in names:
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as m\nm.'+name+'(x)'))
        for source in ('# validate rut\nx = "validate_rut(x)"','import subprocess\nsubprocess.run(["checker"])','if : broken','rut(x)','x.is_valid(x)','x.format(x)','import re\nre.match(x, y)','import re\nre.search(x, y)','import re\nre.fullmatch(x, y)','len(x) == 8','len(x) == 9','x.isdigit()','lookup(x)','generate(x)','from idutils import from_natid\nfrom_natid(x)','from idutils import detect_identifier_schemes\ndetect_identifier_schemes(x)','"validate rut"'): self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'a.py').write_text('from stdnum.cl import rut'); (p/'b.py').write_text('rut.validate(x)'); self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        def cli(*args): return subprocess.run([sys.executable,'-m','rut_validation_claim_audit',*args],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(cli('--version').stdout.strip(),'0.1.0'); self.assertEqual(cli('audit',str(ROOT)).returncode,0); self.assertEqual(cli('audit','/nonexistent-r336').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'docs').mkdir(); doc=p/'docs'/'x.md'; doc.write_text('validate rut')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,2); self.assertEqual(json.loads(result.stdout)['findings'][0]['id'],'documented-rut-validation-claim-false'); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'HIGH')
            self.assertEqual(cli('audit',tmp,'--ignore','docs','--ignore','other').returncode,0)
            self.assertIn('Documents: ', cli('audit',tmp,'--verbose').stdout); self.assertIn('Python files: ', cli('audit',tmp,'--verbose').stdout)
            doc.write_text('no rut validation'); (p/'app.py').write_text('from stdnum.cl import rut\nrut.validate(x)')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,2); self.assertEqual(json.loads(result.stdout)['findings'][0]['id'],'documented-no-rut-validation-claim-false'); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'HIGH')
            (p/'app.py').unlink(); (p/'test_app.py').write_text('from stdnum.cl import rut\nrut.validate(x)'); doc.write_text('validate rut')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'MEDIUM'); self.assertEqual(json.loads(result.stdout)['findings'][0]['id'],'documented-rut-validation-claim-false'); self.assertEqual(cli('audit',tmp,'--fail-on','medium').returncode,2)
            (p/'test_app.py').unlink(); (p/'tests').mkdir(); (p/'tests'/'app.py').write_text('from stdnum.cl import rut\nrut.validate(x)')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'MEDIUM')
        text=(ROOT/'README.md').read_text(); plain=prose(text); self.assertEqual(claims(plain),(False,False))
        for value in ('rut-validation-claim-audit','documented-rut-validation-claim-false','documented-no-rut-validation-claim-false'): self.assertIn(value,text); self.assertNotIn(value,plain)
        self.assertNotIn('the phrase',text.lower()); self.assertNotIn('a tool that',text.lower())
