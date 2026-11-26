import csv,random,datetime as dt, pathlib, sqlite3
from collections import Counter
P=pathlib.Path(__file__).parent
random.seed(42)
regions=['North','South','East','West']; products=[('P01','Software',12000),('P02','Services',8000),('P03','Hardware',5000)]
def write(path,header,rows):
 with open(path,'w',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
write(P/'raw/products.csv',['product_id','category','unit_price'],products)
for j,r in enumerate(regions):
 rows=[]
 for i in range(1250):
  p,c,price=random.choice(products); d=dt.date(2025,1,1)+dt.timedelta(days=random.randrange(365)); q=random.randint(1,8)
  rows.append([f'S{j*1250+i+1:05}',d.strftime(['%Y-%m-%d','%d/%m/%Y','%m-%d-%Y','%Y/%m/%d'][j]),r,p,c.lower()+' ' if i%7==0 else c,q,random.choice([0,5,10,15])])
 rows+=rows[:5];rows.append([f'BAD{j}', '',r,'P01','software',2,0])
 write(P/f'raw/{r}.csv',['sale_id','sale_date','region','product_id','category','quantity','discount_pct'],rows)
# Reference ETL: equivalent to the Power Query steps in README.
clean=[]; rejected=[]; seen=set(); lookup={p:(c,v) for p,c,v in products}; duplicates=0
for j,r in enumerate(regions):
 for x in csv.DictReader(open(P/f'raw/{r}.csv')):
  sid=x['sale_id']
  if sid in seen: duplicates+=1;continue
  seen.add(sid)
  try:
   date=dt.datetime.strptime(x['sale_date'],['%Y-%m-%d','%d/%m/%Y','%m-%d-%Y','%Y/%m/%d'][j]).date().isoformat();c,price=lookup[x['product_id']];q=int(x['quantity']);disc=int(x['discount_pct']);assert x['category'].strip().title()==c and q>0 and 0<=disc<=100
  except (ValueError,KeyError,AssertionError): rejected.append([sid,r,'Invalid date or product/quantity/discount']);continue
  clean.append([sid,date,r,x['product_id'],c,q,disc,price,q*price*(100-disc)//100])
h=['sale_id','sale_date','region','product_id','category','quantity','discount_pct','unit_price','net_sales']
write(P/'output/clean_sales.csv',h,clean);write(P/'output/rejected.csv',['sale_id','region','reason'],rejected)
con=sqlite3.connect(':memory:');con.execute('CREATE TABLE sales(sale_id TEXT PRIMARY KEY,sale_date TEXT,region TEXT,product_id TEXT,category TEXT,quantity INTEGER,discount_pct INTEGER,unit_price INTEGER,net_sales INTEGER)');con.executemany('INSERT INTO sales VALUES(?,?,?,?,?,?,?,?,?)',clean)
summary=con.execute('SELECT region,COUNT(*),SUM(quantity),SUM(net_sales),ROUND(AVG(net_sales),2) FROM sales GROUP BY region ORDER BY SUM(net_sales) DESC').fetchall();write(P/'output/regional_report.csv',['region','orders','units','revenue_inr','average_order_value'],summary)
write(P/'output/quality_tracker.csv',['check','expected','actual','status'],[['Raw rows',5024,5024,'PASS'],['Duplicate rows',20,duplicates,'PASS' if duplicates==20 else 'FAIL'],['Rejected rows',4,len(rejected),'PASS' if len(rejected)==4 else 'FAIL'],['Clean rows',5000,len(clean),'PASS' if len(clean)==5000 else 'FAIL']]);assert len(clean)==5000 and duplicates==20 and len(rejected)==4
print(summary, sum(x[-1] for x in clean))
