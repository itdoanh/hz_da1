from pathlib import Path
p=Path(r'C:\code\hz\js\hz-brain.js')
s=p.read_text(encoding='utf-8')
old="""      var br={text:head,products:picked,chips:['So sánh '+picked[0].MaSP+' và '+picked[1].MaSP,'Tìm theo ngân sách','Sản phẩm đang giảm giá'],intent:'best',constraints:c};"""
new="""      var br={text:head,products:picked,chips:['So sánh '+picked[0].MaSP+' và '+picked[1].MaSP,'Tìm theo ngân sách','Sản phẩm đang giảm giá'],intent:'best',constraints:c,
        blocks:[
          {kind:'metrics',title:'Tín hiệu nổi bật',items:[
            {label:'Mẫu đề xuất',value:String(picked.length)},
            {label:'Bán chạy nhất',value:String((picked[0].LuotBan||0))+' lượt'},
            {label:'Tầm giá',value:money(Math.min.apply(null,picked.map(price)))+' – '+money(Math.max.apply(null,picked.map(price)))}
          ]},
          {kind:'chart',title:'Lượt bán các mẫu gợi ý',unit:'lượt',series:picked.map(function(p){return {label:p.TenSP.split(' ').slice(-2).join(' '),value:p.LuotBan||0};})}
        ]};"""
assert old in s
s=s.replace(old,new,1)
old2="""  var r3={text:lead,products:results.map(function(x){return x.product;}),chips:nextChips(c,results),intent:'shop',constraints:c,reasons:results.map(function(x){return x.score;})};"""
new2="""  var r3={text:lead,products:results.map(function(x){return x.product;}),chips:nextChips(c,results),intent:'shop',constraints:c,reasons:results.map(function(x){return x.score;}),
    blocks:[{kind:'specs',title:'Điểm khớp yêu cầu',items:[
      {label:'Loại sản phẩm',value:c.type?typeLabel(c.type):'Mọi loại'},
      {label:'Không gian',value:c.room?((S().getCategories().filter(function(x){return x.MaDM===c.room;})[0]||{}).TenDM||c.room):'Mọi phòng'},
      {label:'Ngân sách',value:c.budget?c.budget.label:'Không giới hạn'},
      {label:'Mẫu phù hợp',value:String(results.length)+' / '+S().getProducts().length}
    ]}]};"""
assert old2 in s
s=s.replace(old2,new2,1)
p.write_text(s,encoding='utf-8')
print('best/shop blocks added')
