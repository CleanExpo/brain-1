"""TRD deterministic, fail-closed evidence gate. Python standard library only.

Passing means the required verification workflow is satisfied, NOT proof that
statements are true. Trust rests in independent sources and external reviewers.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import hmac
import json
import os
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

VERSION = '1.0.0'
VALID_RISKS = {'routine', 'high', 'critical'}
VALID_TYPES = {'observation', 'calculation', 'quotation', 'summary', 'interpretation', 'recommendation'}
REVIEWERS = ('Claude', 'JEV')
REQUIRED_DIMENSIONS = ('authority', 'authentication', 'accuracy', 'realism', 'currency')
IGNORE_DIRS = {'.git', '.trd', 'node_modules', '.venv', 'venv', '__pycache__', '.next', 'dist', 'build', '.cache'}
LEGACY_EXTENSIONS = {'.md', '.txt', '.rst', '.html', '.htm', '.pdf', '.docx', '.csv', '.json', '.xlsx', '.pptx'}


def canonical_bytes(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


def digest_object(obj):
    return digest_bytes(canonical_bytes(obj))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def safe_path(root, relative):
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError('Expected a nonempty relative path')
    base = Path(root).resolve()
    value = (base / relative).resolve()
    try:
        value.relative_to(base)
    except ValueError:
        raise ValueError('File path escapes project root') from None
    if not value.is_file():
        raise ValueError('Referenced file does not exist')
    return value


def verify_file(root, entry, path_key='path', hash_key='sha256'):
    try:
        if not isinstance(entry, dict):
            return None, 'expected file fingerprint object'
        target = safe_path(root, entry.get(path_key))
        expected = entry.get(hash_key, '')
        if not re.fullmatch(r'[0-9a-f]{64}', expected):
            return None, f'missing/invalid {hash_key}'
        if not hmac.compare_digest(sha256_file(target), expected):
            return None, 'content fingerprint mismatch'
        return target, None
    except (ValueError, TypeError, OSError) as e:
        return None, str(e)


def read_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def now_utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def days_since(date_text):
    parsed = dt.datetime.fromisoformat(date_text.replace('Z', '+00:00'))
    if parsed.tzinfo is None:
        raise ValueError('timestamp must include timezone')
    return (dt.datetime.now(dt.timezone.utc) - parsed.astimezone(dt.timezone.utc)).total_seconds() / 86400


def sign_review(payload, key):
    if not isinstance(key, str) or len(key) < 32:
        raise ValueError('A secret of at least 32 characters is required')
    review = dict(payload)
    review.pop('signature', None)
    review['signature'] = hmac.new(key.encode('utf-8'), canonical_bytes(review), hashlib.sha256).hexdigest()
    return review


def review_signature_valid(review, key):
    if not key or len(key) < 32:
        return False
    sig = review.get('signature', '')
    if not isinstance(sig, str) or not re.fullmatch('[0-9a-f]{64}', sig):
        return False
    return hmac.compare_digest(sign_review(review, key)['signature'], sig)


def validate_calculation(c):
    if not isinstance(c, dict):
        return 'structured calculation missing'
    operation = c.get('operation')
    try:
        numbers = [Decimal(str(n)) for n in c.get('inputs', [])]
        actual = Decimal(str(c.get('result')))
        tolerance = Decimal(str(c.get('tolerance', '0.000001')))
        if not numbers or tolerance < 0 or any(not n.is_finite() for n in numbers+[actual, tolerance]):
            return 'invalid numeric inputs or tolerance'
        if operation == 'sum':
            calc = sum(numbers)
        elif operation == 'subtract' and len(numbers) == 2:
            calc = numbers[0] - numbers[1]
        elif operation == 'multiply':
            calc = Decimal('1')
            for n in numbers:
                calc *= n
        elif operation == 'divide' and len(numbers) == 2 and numbers[1] != 0:
            calc = numbers[0] / numbers[1]
        else:
            return 'unsupported calculation or input count'
        if abs(calc - actual) > tolerance:
            return f'arithmetic mismatch (calculated {calc}, supplied {actual})'
        if not c.get('unit') or not c.get('method'):
            return 'unit and documented calculation method required'
        return None
    except (InvalidOperation, TypeError, ValueError, ZeroDivisionError):
        return 'malformed numeric calculation'


def _issue(issues, code, message, severity='HOLD'):
    issues.append({'code': code, 'severity': severity, 'message': message})


def _norm_text(s):
    return ' '.join(str(s).split()).casefold()


def check_case(case, root, reviews=None, max_age_days=365, keys=None):
    """Return the full inspectable result; no online claims or automatic web-authentication.

    Source origin is *attested* by audit evidence. A truthful statement cannot be
    certified by code alone. Cryptographic reviewer signatures are mandatory.
    """
    reviews = reviews or {}
    keys = keys or {}
    root = Path(root).resolve()
    results = []
    case_issues = []
    if not isinstance(case, dict):
        raise ValueError('case must be a JSON object')
    case_id = case.get('case_id')
    if not isinstance(case_id, str) or not case_id.strip():
        _issue(case_issues, 'CASE_ID', 'Case ID is missing', 'BLOCK')
    if not isinstance(case.get('jurisdiction'), str) or not case['jurisdiction'].strip():
        _issue(case_issues, 'JURISDICTION', 'Jurisdiction is missing')
    artifact, artifact_error = verify_file(root, case.get('artifact', {}))
    if artifact_error:
        _issue(case_issues, 'ARTIFACT_INTEGRITY', artifact_error, 'BLOCK')
    sources = case.get('sources', [])
    claims = case.get('claims', [])
    if not isinstance(sources, list) or not isinstance(claims, list) or not claims:
        _issue(case_issues, 'EMPTY_CASE', 'A nonempty claims array and sources array are required', 'BLOCK')
        sources, claims = [], []
    if len({s.get('id') for s in sources if isinstance(s, dict)}) != len(sources):
        _issue(case_issues, 'SOURCE_IDS', 'Source identifiers must be unique', 'BLOCK')
    if len({c.get('id') for c in claims if isinstance(c, dict)}) != len(claims):
        _issue(case_issues, 'CLAIM_IDS', 'Claim identifiers must be unique', 'BLOCK')
    sources_by_id = {s.get('id'): s for s in sources if isinstance(s, dict)}
    source_issues = {}
    source_contents = {}
    for sid, source in sources_by_id.items():
        problems = []
        doc, doc_error = verify_file(root, source)
        if doc_error:
            _issue(problems, 'SOURCE_INTEGRITY', doc_error, 'BLOCK')
        elif doc.stat().st_size > 15 * 1024 * 1024:
            _issue(problems, 'SOURCE_SIZE', 'Source >15MB requires a controlled excerpt')
        else:
            try:
                source_contents[sid] = _norm_text(doc.read_text(encoding='utf-8'))
            except (UnicodeError, OSError):
                _issue(problems, 'SOURCE_TEXT', 'Evidence must have a UTF-8 text snapshot')
        origin = source.get('origin', {})
        if not isinstance(origin, dict):
            origin = {}
        if origin.get('status') != 'attested' or not all(origin.get(k) for k in ('method', 'checked_by', 'checked_at')):
            _issue(problems, 'ORIGIN', 'Source origin requires a documented external attestation')
        else:
            proof, proof_error = verify_file(root, origin.get('proof', {}))
            if proof_error:
                _issue(problems, 'ORIGIN_PROOF', f'Attestation proof: {proof_error}')
            try:
                age = days_since(origin['checked_at'])
                if age < -1 or age > max_age_days:
                    _issue(problems, 'ORIGIN_AGE', 'Source origin attestation is stale or future-dated')
            except (ValueError, TypeError):
                _issue(problems, 'ORIGIN_TIME', 'Origin attestation time must be offset-aware ISO 8601')
        for key in ('publisher', 'title', 'independence_group', 'source_type'):
            if not isinstance(source.get(key), str) or not source[key].strip():
                _issue(problems, 'SOURCE_METADATA', f'Missing source {key}')
        if source.get('source_type') == 'ai_generated':
            _issue(problems, 'AI_AS_SOURCE', 'AI text cannot be a validating source', 'BLOCK')
        try:
            age = days_since(source['retrieved_at'])
            if age < -1 or age > max_age_days:
                _issue(problems, 'RETRIEVAL_AGE', 'Source snapshot needs a refreshed retrieval review')
        except (ValueError, KeyError, TypeError):
            _issue(problems, 'RETRIEVAL_TIME', 'Source retrieved_at must be offset-aware ISO 8601')
        source_issues[sid] = problems

    case_hash = digest_object(case)
    per_review = {}
    for name in REVIEWERS:
        review = reviews.get(name)
        errors = []
        if not isinstance(review, dict):
            _issue(errors, 'REVIEW_MISSING', f'{name} independent review is missing')
            per_review[name] = {'review': None, 'issues': errors}
            continue
        if review.get('reviewer') != name:
            _issue(errors, 'REVIEW_IDENTITY', f'Reviewer must be {name}', 'BLOCK')
        if review.get('case_id') != case_id or review.get('case_sha256') != case_hash:
            _issue(errors, 'REVIEW_CASE', 'Review is for a different or changed case', 'BLOCK')
        if not review_signature_valid(review, keys.get(name)):
            _issue(errors, 'REVIEW_SIGNATURE', 'Signature missing/invalid or independent key unavailable', 'BLOCK')
        if not all(isinstance(review.get(k), str) and review[k].strip() for k in ('run_id', 'model_id')):
            _issue(errors, 'REVIEW_RUN', 'Independent run and model metadata required')
        if review.get('independent_context') is not True:
            _issue(errors, 'REVIEW_ISOLATION', 'Review must attest independent raw-evidence context')
        try:
            age = days_since(review['reviewed_at'])
            if age < -1 or age > 30:
                _issue(errors, 'REVIEW_AGE', 'Review stale or future dated')
        except (ValueError, KeyError, TypeError):
            _issue(errors, 'REVIEW_TIME', 'Review timestamp invalid')
        per_review[name] = {'review': review, 'issues': errors}
    a = per_review['Claude']['review']
    b = per_review['JEV']['review']
    if a and b and (a.get('run_id') == b.get('run_id') or a.get('model_id') == b.get('model_id')):
        for name in REVIEWERS:
            _issue(per_review[name]['issues'], 'REVIEW_NOT_INDEPENDENT', 'Reviewer model IDs and run IDs must differ', 'BLOCK')

    for claim in claims:
        if not isinstance(claim, dict):
            _issue(case_issues, 'CLAIM_TYPE', 'Every claim must be an object', 'BLOCK')
            continue
        cid = claim.get('id', '(missing ID)')
        problems = []
        risk = claim.get('risk')
        ctype = claim.get('type')
        if risk not in VALID_RISKS or ctype not in VALID_TYPES:
            _issue(problems, 'CLAIM_SCHEMA', 'Invalid risk or claim type', 'BLOCK')
        if not isinstance(cid, str) or not cid.strip():
            _issue(problems, 'CLAIM_ID', 'Claim ID missing', 'BLOCK')
        if not isinstance(claim.get('text'), str) or not claim['text'].strip():
            _issue(problems, 'CLAIM_TEXT', 'Claim text missing', 'BLOCK')
        if not isinstance(claim.get('context'), str) or not claim['context'].strip():
            _issue(problems, 'CLAIM_CONTEXT', 'Claim must identify applicable context and time')
        if claim.get('known_conflict'):
            _issue(problems, 'KNOWN_CONFLICT', 'Unresolved contradictory evidence declared', 'BLOCK')
        if ctype == 'observation':
            m = claim.get('measurement', {})
            if not isinstance(m, dict) or not all(m.get(k) for k in ('raw_record_source_id', 'measured_at', 'instrument', 'unit', 'calibration_status')):
                _issue(problems, 'MEASUREMENT', 'Original record, timestamp, instrument, units and calibration status required')
            else:
                if m['raw_record_source_id'] not in sources_by_id:
                    _issue(problems, 'RAW_RECORD', 'Original measurement source missing', 'BLOCK')
                try:
                    days_since(m['measured_at'])
                except (ValueError, TypeError):
                    _issue(problems, 'MEASUREMENT_TIME', 'Measurement timestamp must include time zone')
        if ctype == 'calculation':
            err = validate_calculation(claim.get('calculation'))
            if err:
                _issue(problems, 'CALCULATION', err, 'BLOCK')
        citations = claim.get('citations', [])
        if not isinstance(citations, list):
            citations = []
        required = 3 if risk in ('high', 'critical') else 2
        distinct = set()
        seen_source = set()
        for citation in citations:
            if not isinstance(citation, dict):
                _issue(problems, 'CITATION_SCHEMA', 'Citation must be an object', 'BLOCK')
                continue
            sid = citation.get('source_id')
            if sid in seen_source:
                _issue(problems, 'DUPLICATE_CITATION', 'Repeated source citation does not increase corroboration')
                continue
            seen_source.add(sid)
            src = sources_by_id.get(sid)
            if not src:
                _issue(problems, 'SOURCE_MISSING', 'Referenced source does not exist', 'BLOCK')
                continue
            for p in source_issues.get(sid, []):
                _issue(problems, f'SOURCE_{p["code"]}', f'{sid}: {p["message"]}', p['severity'])
            if citation.get('support') != 'direct':
                _issue(problems, 'INDIRECT_SUPPORT', 'Direct support is mandatory; interpretation is reviewed separately')
                continue
            quote = citation.get('exact_quote', '')
            if not isinstance(quote, str) or len(quote.strip()) < 8:
                _issue(problems, 'EXACT_QUOTE', 'A substantive exact quote is required')
                continue
            if sid not in source_contents or _norm_text(quote) not in source_contents[sid]:
                _issue(problems, 'QUOTE_NOT_FOUND', 'Exact source excerpt is not in the fingerprinted evidence snapshot', 'BLOCK')
                continue
            if not citation.get('locator'):
                _issue(problems, 'LOCATOR', 'Page/line/table locator required')
                continue
            if not source_issues.get(sid):
                publisher = str(src.get('publisher', '')).strip().casefold()
                group = str(src.get('independence_group', '')).strip().casefold()
                if publisher and group:
                    distinct.add(group)
        if len(distinct) < required:
            _issue(problems, 'CORROBORATION', f'{required} independent authenticated sources required; {len(distinct)} eligible')
        for name in REVIEWERS:
            state = per_review[name]
            if state['issues']:
                for issue in state['issues']:
                    _issue(problems, issue['code'], f'{name}: {issue["message"]}', issue['severity'])
                continue
            r = state['review']
            match = [x for x in r.get('claims', []) if isinstance(x, dict) and x.get('id') == cid]
            if len(match) != 1:
                _issue(problems, 'REVIEW_CLAIM_MISSING', f'{name} has no unique claim assessment')
                continue
            assessment = match[0]
            verdict = assessment.get('verdict')
            if verdict != 'supported':
                _issue(problems, 'REVIEW_VERDICT', f'{name} verdict: {verdict}', 'BLOCK' if verdict in ('contradicted', 'unsupported') else 'HOLD')
            for dimension in REQUIRED_DIMENSIONS:
                if assessment.get(dimension) != 'pass':
                    _issue(problems, 'REVIEW_DIMENSION', f'{name}: {dimension} is not pass')
            if assessment.get('contradictions') != 'none':
                _issue(problems, 'REVIEW_CONTRADICTIONS', f'{name} unresolved contradiction', 'BLOCK')
            if not isinstance(assessment.get('reason'), str) or len(assessment['reason'].strip()) < 20:
                _issue(problems, 'REVIEW_REASON', f'{name} needs reasoned evidence assessment')
        status = 'BLOCK' if any(i['severity'] == 'BLOCK' for i in problems) else ('HOLD' if problems else 'PASS')
        results.append({'claim_id': cid, 'risk': risk, 'status': status, 'issues': problems, 'cited_sources': sorted(str(c.get('source_id')) for c in citations if isinstance(c, dict))})
    status = 'BLOCK' if any(x['severity'] == 'BLOCK' for x in case_issues) or any(x['status'] == 'BLOCK' for x in results) else ('HOLD' if case_issues or any(x['status'] != 'PASS' for x in results) else 'PASS')
    return {'trd_version': VERSION, 'case_id': case_id, 'case_sha256': case_hash, 'status': status, 'evaluated_at': now_utc(), 'claim_counts': {s: sum(r['status'] == s for r in results) for s in ('PASS', 'HOLD', 'BLOCK')}, 'case_issues': case_issues, 'claims': results, 'interpretation': 'PASS verifies the configured evidence-review process, not the metaphysical truth of claims.', 'reviewer_signatures': {name: bool(per_review[name]['review'] and not any(i['code'] == 'REVIEW_SIGNATURE' for i in per_review[name]['issues'])) for name in REVIEWERS}}


def inventory(root):
    root = Path(root).resolve()
    files = []
    for p in sorted(root.rglob('*')):
        if p.is_symlink() or not p.is_file() or p.suffix.lower() not in LEGACY_EXTENSIONS:
            continue
        rel = p.relative_to(root)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        files.append({'path': str(rel).replace('\\', '/'), 'sha256': sha256_file(p), 'bytes': p.stat().st_size, 'status': 'UNREVIEWED', 'action': 'Extract material claims and register evidence for retrospective verification'})
    return {'schema': 'trd-legacy-inventory/1', 'root': str(root), 'generated_at': now_utc(), 'files': files, 'note': 'A file fingerprint is not a claim audit. Every prior fact stays UNREVIEWED until converted into a TRD case.'}


def backfill(root, max_file_bytes=2_000_000):
    """Build an unverified passage queue. No semantic truth judgments made."""
    root = Path(root).resolve()
    records = inventory(root)
    passages = []
    for entry in records['files']:
        item = {'path': entry['path'], 'sha256': entry['sha256'], 'status': 'UNREVIEWED', 'candidates': []}
        target = safe_path(root, entry['path'])
        if target.suffix.lower() not in {'.md', '.txt', '.rst', '.csv', '.html', '.htm', '.json'}:
            item['next_step'] = 'Extract text with original page/row references in a trusted document parser; review claims individually.'
        elif target.stat().st_size > max_file_bytes:
            item['next_step'] = 'Large file requires chunked/streamed extraction and privacy screening.'
        else:
            try:
                text = target.read_text(encoding='utf-8')
                paragraph = []
                start_line = None
                def flush():
                    nonlocal paragraph, start_line
                    candidate = '\n'.join(paragraph).strip()
                    if candidate and len(candidate) >= 25 and not candidate.startswith('```'):
                        item['candidates'].append({'line_start': start_line, 'line_end': start_line + len(paragraph) - 1,
                            'original_text': candidate, 'status': 'UNVERIFIED',
                            'next_step': 'Review and split material facts into atomic claims with evidence source IDs'})
                    paragraph = []
                    start_line = None
                for index, line in enumerate(text.splitlines(), 1):
                    if not line.strip():
                        flush()
                    else:
                        if start_line is None:
                            start_line = index
                        paragraph.append(line)
                flush()
                item['next_step'] = 'Use Claude to propose atomic assertions; JEV challenges them. Register evidence before any PASS.'
            except (UnicodeError, OSError):
                item['next_step'] = 'Cannot read as UTF-8: manual extraction with locators required.'
        passages.append(item)
    return {'schema': 'trd-backfill/1', 'generated_at': now_utc(), 'files': passages,
            'candidate_count': sum(len(i['candidates']) for i in passages),
            'warning': 'Passages are only candidates; not automatically verified facts. All remain UNVERIFIED.'}
