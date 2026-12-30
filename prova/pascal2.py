from pathlib import Path
exec(Path('pascal.py').read_text('utf-8-sig').replace('itens.json','ordem2.json').replace('pascal.jsonl','pascal2.jsonl'))
