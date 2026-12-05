#!/usr/bin/env python3
"""Build postman/hostino-api.postman_collection.json from openapi.json (Postman Collection v2.1).
Usage: python3 scripts/openapi-to-postman.py openapi.json postman/hostino-api.postman_collection.json"""
import json, re, sys

def skeleton(schema, spec, depth=0):
    if not isinstance(schema, dict) or depth > 4:
        return None
    if '$ref' in schema:
        ref = schema['$ref'].split('/')[-1]
        return skeleton(spec.get('components', {}).get('schemas', {}).get(ref, {}), spec, depth + 1)
    if 'example' in schema:
        return schema['example']
    if 'default' in schema:
        return schema['default']
    if schema.get('enum'):
        return schema['enum'][0]
    t = schema.get('type')
    if t == 'object' or 'properties' in schema:
        req = set(schema.get('required', []))
        props = schema.get('properties', {})
        keys = [k for k in props if k in req] or list(props)[:4]
        return {k: skeleton(props[k], spec, depth + 1) for k in keys}
    if t == 'array':
        return [skeleton(schema.get('items', {}), spec, depth + 1)]
    return {'integer': 0, 'number': 0, 'boolean': False}.get(t, '')

def main(src, dst):
    spec = json.load(open(src))
    folders = {}
    for path, ops in spec['paths'].items():
        for method, op in ops.items():
            if method not in ('get', 'post', 'put', 'patch', 'delete'):
                continue
            tag = (op.get('tags') or ['Other'])[0]
            params = op.get('parameters', []) + ops.get('parameters', [])
            pm_path = re.sub(r'\{(\w+)\}', r':\1', path).lstrip('/').split('/')
            url = {
                'raw': '{{baseUrl}}/' + '/'.join(pm_path),
                'host': ['{{baseUrl}}'],
                'path': pm_path,
                'variable': [{'key': p['name'], 'value': '', 'description': p.get('description', '')}
                             for p in params if p.get('in') == 'path'],
                'query': [{'key': p['name'], 'value': '', 'disabled': not p.get('required', False),
                           'description': p.get('description', '')} for p in params if p.get('in') == 'query'],
            }
            item = {'name': op.get('summary') or f'{method.upper()} {path}',
                    'request': {'method': method.upper(), 'header': [], 'url': url,
                                'description': op.get('description', '')}}
            body = (op.get('requestBody') or {}).get('content', {}).get('application/json', {}).get('schema')
            if body:
                item['request']['header'].append({'key': 'Content-Type', 'value': 'application/json'})
                item['request']['body'] = {'mode': 'raw', 'raw': json.dumps(skeleton(body, spec), indent=2, ensure_ascii=False)}
            folders.setdefault(tag, []).append(item)
    coll = {
        'info': {'name': 'Hostino API', 'description': spec['info'].get('description', ''),
                 'schema': 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json'},
        'auth': {'type': 'bearer', 'bearer': [{'key': 'token', 'value': '{{token}}', 'type': 'string'}]},
        'variable': [{'key': 'baseUrl', 'value': 'https://api.hostino.ai'}, {'key': 'token', 'value': ''}],
        'item': [{'name': k, 'item': v} for k, v in folders.items()],
    }
    open(dst, 'w').write(json.dumps(coll, indent=2, ensure_ascii=False) + '\n')
    print(f"{sum(len(v) for v in folders.values())} requests in {len(folders)} folders → {dst}")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
