from pathlib import Path
p=Path(r'C:\code\hz\js\hz-brain.js')
s=p.read_text(encoding='utf-8')
old="""  for(var r=0;r<rooms.length;r++){if(rooms[r][0].test(c.core)){c.room=rooms[r][1];break;}}"""
new="""  for(var r=0;r<rooms.length;r++){if(rooms[r][0].test(c.core)){c.room=rooms[r][1];break;}}
  if(/ban trang diem|bàn trang điểm|giuong|giường|tu quan ao/.test(c.core))c.room='DM02';
  else if(/ban an|bàn ăn|ghe an|ghế ăn/.test(c.core))c.room='DM03';"""
assert old in s
p.write_text(s.replace(old,new,1),encoding='utf-8')
print('room hints patched')
