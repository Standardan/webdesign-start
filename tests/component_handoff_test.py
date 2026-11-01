#!/usr/bin/env python3
"""Component handoff receipt regressions; no network or third-party source required."""
import copy
import hashlib
import json
import unittest
from pathlib import Path
import run_check_test as base
from run_check_test import check, run_check


class ComponentHandoffTest(unittest.TestCase):
    setUp = base.RunCheckTest.setUp
    tearDown = base.RunCheckTest.tearDown
    assertCode = base.RunCheckTest.assertCode

    def boardui(self):
        def write(path, value):
            p = self.project / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(value, encoding='utf-8')
            return hashlib.sha256(value.encode()).hexdigest()
        source_hash = write('.webdesign-start/upstream/button.tsx', 'export const Button = () => <button>Fixture</button>;')
        write('.webdesign-start/upstream/LICENSE', 'Synthetic test license receipt; no third-party code.')
        write('.webdesign-start/upstream/usage.tsx', '<Button />')
        built_hash = write('src/Button.tsx', 'export const Button = () => <button>Styled fixture</button>;')
        write('.webdesign-start/compile.log', 'Synthetic fixture: build succeeded.')
        r = copy.deepcopy(self.record)
        r['steps']['components'].update(mode='boardui', stack='React/Tailwind compiled static', sources=[{
            'name': 'button', 'source_url': 'https://www.boardui.com/r/button.json',
            'revision': 'sha256:' + source_hash, 'source_path': '.webdesign-start/upstream/button.tsx',
            'source_sha256': source_hash, 'license_path': '.webdesign-start/upstream/LICENSE',
            'usage_path': '.webdesign-start/upstream/usage.tsx',
        }])
        r['steps']['build'].update(files=['index.html', 'src/Button.tsx'], used_components=[{
            'name': 'button', 'path': 'src/Button.tsx', 'sha256': built_hash,
        }], compile={'status': 'pass', 'command': 'fixture compiler', 'output_path': '.webdesign-start/compile.log'})
        appendix_path = self.project / '.webdesign-start/components.md'
        old_appendix = appendix_path.read_text()
        appendix = 'IMPLEMENTATION\n```implementation\n' + json.dumps(run_check.implementation_payload(r['steps']['components'])) + '\n```'
        appendix_path.write_text(appendix)
        r['steps']['components']['sha256'] = hashlib.sha256(appendix.encode()).hexdigest()
        bundle = self.project / '.webdesign-start/bundle.md'
        bundle.write_text(bundle.read_text().replace(old_appendix, appendix))
        return r

    def test_boardui_receipts_pass_without_equating_styled_and_upstream_bytes(self):
        status, out = check(self.project, self.boardui())
        self.assertEqual(status, 0, out)

    def test_handoff_native_appendix_cannot_back_boardui_receipt(self):
        native_appendix = (self.project / '.webdesign-start/components.md').read_text()
        r = self.boardui()
        path = self.project / '.webdesign-start/components.md'
        boardui_appendix = path.read_text()
        path.write_text(native_appendix)
        r['steps']['components']['sha256'] = hashlib.sha256(native_appendix.encode()).hexdigest()
        bundle = self.project / '.webdesign-start/bundle.md'
        bundle.write_text(bundle.read_text().replace(boardui_appendix, native_appendix))
        self.assertCode(r, 'COMPONENTS', '--through', 'contract')

    def test_handoff_missing_source_descriptor_cannot_pass_even_with_current_hash(self):
        r = self.boardui()
        path = self.project / '.webdesign-start/components.md'
        old = path.read_text()
        payload = run_check.implementation_payload(r['steps']['components'])
        del payload['sources'][0]['usage_path']
        appendix = '```implementation\n' + json.dumps(payload) + '\n```'
        path.write_text(appendix)
        r['steps']['components']['sha256'] = hashlib.sha256(appendix.encode()).hexdigest()
        bundle = self.project / '.webdesign-start/bundle.md'
        bundle.write_text(bundle.read_text().replace(old, appendix))
        self.assertCode(r, 'COMPONENTS', '--through', 'contract')

    def test_handoff_missing_version_rejected(self):
        r = self.boardui(); del r['component_handoff_version']
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_boolean_version_rejected(self):
        r = self.boardui(); r['component_handoff_version'] = True
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_missing_step_rejected(self):
        r = self.boardui(); del r['steps']['components']
        self.assertCode(r, 'OPEN', '--through', 'contract')

    def test_handoff_native_reason_required(self):
        self.record['steps']['components']['reason'] = ''
        self.assertCode(self.record, 'COMPONENTS')

    def test_handoff_native_does_not_claim_sources(self):
        r = self.boardui(); r['steps']['components']['mode'] = 'native'
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_missing_or_stale_appendix_rejected(self):
        for value in ['', '0' * 64, None, []]:
            with self.subTest(value=value):
                r = self.boardui(); r['steps']['components']['sha256'] = value
                self.assertCode(r, 'COMPONENTS', '--through', 'contract')

    def test_handoff_omitted_appendix_rejected(self):
        r = self.boardui()
        p = self.project / '.webdesign-start/bundle.md'
        p.write_text(p.read_text().replace((self.project / '.webdesign-start/components.md').read_text(), ''))
        self.assertCode(r, 'COMPONENTS', '--through', 'contract')

    def test_handoff_malformed_receipts_rejected_without_exception(self):
        for field, values in {'mode': [None, [], {}], 'stack': [None, []],
                              'sources': [None, [], {}, [None], [{}], [{'name': []}]]}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    r = self.boardui(); r['steps']['components'][field] = value
                    self.assertCode(r, 'COMPONENTS')

    def test_handoff_bad_source_fields_rejected(self):
        fields = {'name': ['', None, [], ' '], 'source_url': [None, [], 'http://www.boardui.com/r/button.json',
                   'https://www.boardui.com.evil.test/r/button.json', 'https://github.com/Other/boardui/blob/main/button.tsx', 'https://github.com/BoardUI/boardui/../../Other/file', 'https://github.com/BoardUI/boardui/%2e%2e/file'],
                  'revision': [None, 'main', 'latest', 'sha256:' + '0' * 64],
                  'source_sha256': ['', '0'*64, []], 'source_path': [None, 'missing.tsx', '/etc/hosts'],
                  'license_path': [None, 'missing'], 'usage_path': [None, 'missing']}
        for field, values in fields.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    r = self.boardui(); r['steps']['components']['sources'][0][field] = value
                    self.assertCode(r, 'COMPONENTS')

    def test_handoff_source_edit_invalidates_receipt(self):
        r = self.boardui()
        (self.project / '.webdesign-start/upstream/button.tsx').write_text('changed')
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_duplicate_source_rejected(self):
        r = self.boardui(); r['steps']['components']['sources'] *= 2
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_build_requires_every_integrated_component(self):
        for used in [None, [], {}, [None], [{}], [{'name': []}], [{'name': 'unknown'}]]:
            with self.subTest(used=used):
                r = self.boardui(); r['steps']['build']['used_components'] = used
                self.assertCode(r, 'COMPONENTS')

    def test_handoff_integrated_file_hash_and_separate_snapshot_required(self):
        r = self.boardui(); source = r['steps']['components']['sources'][0]
        r['steps']['build']['used_components'][0].update(path=source['source_path'], sha256=source['source_sha256'])
        self.assertCode(r, 'COMPONENTS')
        r = self.boardui(); (self.project / 'src/Button.tsx').write_text('changed')
        self.assertCode(r, 'COMPONENTS')

    def test_handoff_compile_receipt_required(self):
        for value in [None, {}, [], {'status': 'fail', 'command': 'compiler', 'output_path': '.webdesign-start/compile.log'},
                      {'status': 'pass', 'command': [], 'output_path': '.webdesign-start/compile.log'},
                      {'status': 'pass', 'command': 'compiler', 'output_path': 'missing'}]:
            with self.subTest(value=value):
                r = self.boardui(); r['steps']['build']['compile'] = value
                self.assertCode(r, 'COMPONENTS')

    def test_handoff_unrelated_routes_unchanged(self):
        for route in ['prompt-only', 'small-change', 'audit']:
            r = run_check.template(route, self.project)
            self.assertNotIn('component_handoff_version', r)
            self.assertNotIn('components', r['steps'])
        self.assertIn('components', run_check.template('client', self.project)['steps'])


if __name__ == '__main__':
    unittest.main()
