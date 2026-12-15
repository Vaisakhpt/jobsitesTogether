"""Summarize public reviews. Treat issue text as plain data throughout."""
import json
import os
from pathlib import Path
import re
import urllib.request

def summarize(issues):
    boards, seen = {}, set()
    for row in issues:
        match = re.fullmatch(r'\[Review\] ([a-z0-9-]{1,50}) ([1-5])/5', row['title'])
        body = (row.get('body') or '').strip()
        user = row.get('user')
        if not match or not body or not user or 'pull_request' in row or user.get('type')!='User':
            continue
        board, stars = match.groups()
        key = (board, user['id'])
        if key in seen:
            continue
        seen.add(key)
        entry = boards.setdefault(board, dict(id=board, count=0, total=0, reviews=[]))
        entry['count'] += 1
        entry['total'] += int(stars)
        if len(entry['reviews']) < 10:
            entry['reviews'].append(dict(author=user['login'], body=body[:1500],
                rating=int(stars), date=row['created_at'][:10],
                link='https://github.com/Vaisakhpt/jobsitesTogether/issues/'+str(int(row['number']))))
    for entry in boards.values():
        entry['average'] = entry.pop('total') / entry['count']
    return list(boards.values())

def fetch():
    for page in range(1, 101):
        url = 'https://api.github.com/repos/Vaisakhpt/jobsitesTogether/issues?state=open&per_page=100&page='+str(page)
        req=urllib.request.Request(url, headers={'Authorization':'Bearer '+os.environ['GH_TOKEN']})
        with urllib.request.urlopen(req,timeout=20) as response:
            rows=json.load(response)
        yield from rows
        if len(rows)<100:
            return

if __name__ == '__main__':
    Path('site/reviews.json').write_text(json.dumps(summarize(fetch()),ensure_ascii=False),encoding='utf-8')
