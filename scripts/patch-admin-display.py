from pathlib import Path
p=Path(r'C:\code\hz\js\hz-ai.js');s=p.read_text(encoding='utf-8')
s=s.replace("return {label:String(d.day).slice(5),value:d.value};","return {label:String(d.day).slice(5),value:d.value,display:money(d.value)};",1)
s=s.replace("return {label:c.label,value:c.value};});","return {label:c.label,value:c.value,display:money(c.value)};});",1)
p.write_text(s,encoding='utf-8')
print('admin chart labels formatted')
