# -*- coding: utf-8 -*-
"""Consulta a API publica do Cebraspe para eventos (concursos) e lista arquivos.
Uso: python questoes_api_cebraspe.py <slug_evento> [--save]
Grava JSON em pesquisa/fontes-primarias/provas/_api_<slug>.json
"""
import json
import os
import sys
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'Accept': 'application/json'})

OUT = 'pesquisa/fontes-primarias/provas'


def get_event(slug):
    url = f'https://apis.cebraspe.org.br/cebraspe/eventos/{slug}'
    r = s.get(url, timeout=40)
    print('GET', url, '->', r.status_code, 'len', len(r.content))
    if r.status_code != 200:
        print(r.text[:500])
        return None
    return r.json()


def summarize(data):
    if not isinstance(data, dict):
        print(type(data), str(data)[:300])
        return
    print('chaves:', list(data.keys())[:40])
    for k in ('titulo', 'nome', 'sigla', 'idEvento', 'status', 'isInscricaoAberta'):
        if k in data:
            print(f'  {k}: {str(data[k])[:200]}')
    # procurar listas de arquivos
    def walk(o, path=''):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, (dict, list)):
                    walk(v, f'{path}.{k}')
                elif isinstance(v, str) and any(t in k.lower() for t in ('url', 'arquivo', 'link')):
                    pass
        elif isinstance(o, list):
            for i, v in enumerate(o[:3]):
                walk(v, f'{path}[{i}]')
    # listar chaves de nivel 1 que sejam listas
    for k, v in data.items():
        if isinstance(v, list):
            print(f'LISTA {k}: {len(v)} itens; exemplo chaves:',
                  list(v[0].keys()) if v and isinstance(v[0], dict) else type(v[0]).__name__ if v else 'vazio')


def list_files(data):
    """Tenta extrair recursivamente itens com URL/chave de arquivo."""
    out = []

    def walk(o, path=''):
        if isinstance(o, dict):
            # heuristica: objeto com url/chave/nome
            keys = {k.lower(): k for k in o.keys()}
            urlk = next((keys[k] for k in keys if k in ('url', 'urlarquivo', 'link', 'href', 'arquivo')), None)
            if urlk and isinstance(o[urlk], str):
                out.append((path, o))
            else:
                for k, v in o.items():
                    walk(v, f'{path}.{k}')
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f'{path}[{i}]')

    walk(data)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    slug = sys.argv[1]
    data = get_event(slug)
    if data is None:
        sys.exit(2)
    if '--save' in sys.argv:
        os.makedirs(OUT, exist_ok=True)
        p = os.path.join(OUT, f'_api_{slug}.json')
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print('salvo', p, os.path.getsize(p), 'bytes')
    summarize(data)
