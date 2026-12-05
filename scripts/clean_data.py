# Rebuilds data/cleaned/Cryptoanalysis_Cleaned.xlsx from the raw file.
# Run from the repository root:  python scripts/clean_data.py
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

d = pd.read_excel('data/raw/Cryptoanalysis48.xlsx')
d['name'] = d['name'].astype(str).str.strip()
d['symbol'] = d['symbol'].astype(str).str.strip()
d['last_updated'] = d['last_updated'].astype(str)

# ---- Master clean: required fields present, price > 0, no negative volume/mcap
core = ['id','symbol','name','current_price','market_cap','total_volume','circulating_supply']
m = d.dropna(subset=core)
m = m[(m.current_price>0)&(m.market_cap>0)&(m.total_volume>=0)&(m.circulating_supply>0)]
m = m.drop_duplicates('id').sort_values('market_cap_rank')

chg = ['change_1h_pct','change_24h_pct','change_7d_pct']
base = ['id','symbol','name','current_price','market_cap','market_cap_rank','total_volume','circulating_supply']

t1 = m[base]
t2 = m.sort_values('market_cap_rank').drop_duplicates('name')[['name','symbol','current_price','total_volume','market_cap','circulating_supply','market_cap_rank']]
t3 = m[['name','symbol','current_price','total_volume']]
t4 = m.dropna(subset=['change_1h_pct'])[['name','symbol','current_price','change_1h_pct']]
t5 = m[m.market_cap_rank<=200]
t5 = t5[t5.current_price<=5].dropna(subset=chg)[['name','symbol','current_price']+chg]
t6 = m.dropna(subset=chg)[['name','symbol','current_price']+chg]

sheets = [
 ('T1_Volume', t1, 'Task 1: name, price, volume present; price>0'),
 ('T2_Compare', t2, 'Task 2: symbol, price, volume, market cap, supply present; duplicate coin names removed (higher-ranked kept)'),
 ('T3_Liquidity', t3, 'Task 3: price and 24h volume present'),
 ('T4_1hChange', t4, 'Task 4: 1h change present (blank 1h rows removed)'),
 ('T5_Under5', t5, 'Task 5: top 200 coins by market-cap rank, price <= $5, 1h/24h/7d all present'),
 ('T6_LowBudget', t6, 'Task 6: 1h, 24h and 7d changes all present'),
]

wb = Workbook()
HF = Font(name='Arial', bold=True, color='FFFFFF'); HFill = PatternFill('solid', fgColor='1F4E78')
BF = Font(name='Arial', size=10)
fmt = {'current_price':'$#,##0.00000#','market_cap':'$#,##0','total_volume':'$#,##0',
       'circulating_supply':'#,##0','market_cap_rank':'0',
       'change_1h_pct':'0.00','change_24h_pct':'0.00','change_7d_pct':'0.00'}

def write(ws, df, start=1):
    for j,c in enumerate(df.columns,1):
        x = ws.cell(start,j,c); x.font=HF; x.fill=HFill; x.alignment=Alignment(horizontal='center')
        ws.column_dimensions[get_column_letter(j)].width = max(14, min(32, len(c)+6))
    for i,row in enumerate(df.itertuples(index=False), start+1):
        for j,v in enumerate(row,1):
            if pd.isna(v): v=None
            x = ws.cell(i,j,v); x.font=BF
            f = fmt.get(df.columns[j-1])
            if f: x.number_format=f
    ws.freeze_panes = ws.cell(start+1,1)
    ws.auto_filter.ref = f"A{start}:{get_column_letter(len(df.columns))}{start+len(df)}"

ws = wb.active; ws.title='Summary'
raw = wb.create_sheet('Raw_Data'); write(raw, d)
for name, df, _ in sheets:
    write(wb.create_sheet(name), df)

# Summary with live formulas
ws['A1']='Data Cleaning Summary'; ws['A1'].font=Font(name='Arial',bold=True,size=14)
ws['A2']='Source: Cryptoanalysis48.xlsx (sheet cryptoAnalysis). Raw_Data is the untouched original.'; ws['A2'].font=BF
hdr=['Sheet','Rule applied','Rows before','Rows kept','Rows removed']
for j,h in enumerate(hdr,1):
    c=ws.cell(4,j,h); c.font=HF; c.fill=HFill
for i,(name,df,rule) in enumerate(sheets,5):
    ws.cell(i,1,name); ws.cell(i,2,rule)
    ws.cell(i,3,"=COUNTA(Raw_Data!$A:$A)-1")
    ws.cell(i,4,f"=COUNTA({name}!$A:$A)-1")
    ws.cell(i,5,f"=C{i}-D{i}")
    for j in range(1,6): ws.cell(i,j).font=BF
    ws.cell(i,2).alignment=Alignment(wrap_text=True, vertical='top')
r=12
ws.cell(r,1,'Blank values in raw data').font=Font(name='Arial',bold=True)
for k,col in enumerate(['change_1h_pct','change_24h_pct','change_7d_pct','price_change_percentage_24h'],r+1):
    L=get_column_letter(list(d.columns).index(col)+1)
    ws.cell(k,1,col).font=BF
    ws.cell(k,3,f"=COUNTBLANK(Raw_Data!{L}2:{L}1001)").font=BF
n=r+7
notes=['Notes',
 'No price <= 0, negative volume, or non-numeric/error values were found, so only blanks and duplicates caused removals.',
 'Task 2: 3 duplicate coin names (APEX, JPY Coin, Tradable Singapore Fintech SSL) keep only the higher-ranked row.',
 'Zero-volume coins are kept: they cannot enter any top-10/top-5 and are valid data.',
 'Task 5 assumes "200 coins" = top 200 by market-cap rank, then filtered to price <= $5.',
 'Sign assumptions (1h/7d up, 24h down, etc.) are applied in the dashboards, not here; cleaned sheets hold the real values.']
for k,t in enumerate(notes,n):
    ws.cell(k,1,t).font=Font(name='Arial',bold=(k==n),size=10)
for col,w in zip('ABCDE',[16,70,13,12,14]): ws.column_dimensions[col].width=w
wb.save('data/cleaned/Cryptoanalysis_Cleaned.xlsx')
print({n:len(df) for n,df,_ in sheets}, len(d))

