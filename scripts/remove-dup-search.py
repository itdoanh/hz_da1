from pathlib import Path
p = Path(r'C:\code\hz\js\hz-ai.js')
s = p.read_text(encoding='utf-8')
needle = "function structuredSearch(msg,limit){"
first = s.index(needle)
second = s.index(needle, first + 1)
# second function ends at the next '\nfunction detectRoomDM' or EOF
end = s.index("\nfunction detectRoomDM", second)
s = s[:second] + s[end + 1:]
p.write_text(s, encoding='utf-8')
print('removed duplicate structuredSearch')
