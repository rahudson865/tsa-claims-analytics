"""Reproducible TSA claims analysis — Reese (Reezy) Hudson."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd

ROOT = Path(__file__).resolve().parent

def load(data):
    raw = pd.read_csv(data/'tsa_claims2.csv', low_memory=False)
    t = raw.drop_duplicates().copy()
    for col in ['Claim Type','Claim Site','Airport Code','Disposition']:
        t[col] = t[col].astype('string').str.strip().replace({'-':pd.NA,'':pd.NA})
    t['Airport Code'] = t['Airport Code'].str.upper()
    for col in ['Claim Amount','Close Amount']:
        t[col+' numeric'] = pd.to_numeric(t[col].astype('string').str.replace(r'[$,;]','',regex=True).str.strip(),errors='coerce')
    dates = pd.to_datetime(t['Date Received'],format='%d-%b-%y',errors='coerce')
    t['Received year'] = dates.dt.year.where(dates.dt.year.between(2002,2015))
    a = pd.read_csv(data/'GlobalAirportDatabase.csv',low_memory=False)
    return raw,t,a

def run(data=ROOT/'data', out=ROOT/'visualizations'):
    out.mkdir(parents=True,exist_ok=True)
    raw,t,a=load(data)
    plt.rcParams.update({'figure.facecolor':'white','axes.facecolor':'#F5F7FA','axes.spines.top':False,'axes.spines.right':False,'text.color':'#101D35','axes.labelcolor':'#101D35','font.size':11})
    def save(name,title,xlabel='',ylabel=''):
        plt.title(title,loc='left',fontweight='bold');plt.xlabel(xlabel);plt.ylabel(ylabel);plt.tight_layout();plt.savefig(out/(name+'.png'),dpi=160,bbox_inches='tight');plt.close()
    def bars(s,name,title):
        plt.figure(figsize=(10,5));s.sort_values().plot.barh(color='#365DA8');save(name,title,'Recorded claims')
    bars(t['Claim Type'].value_counts(),'01_claim_types','Claim types | recorded frequency')
    bars(t['Claim Site'].value_counts(),'02_claim_sites','Claim sites | recorded frequency')
    cross=pd.crosstab(t['Claim Site'],t['Claim Type']);cross=cross.loc[:,cross.sum().nlargest(5).index];cross.plot.barh(stacked=True,figsize=(11,6),colormap='tab20c');save('03_site_type','Claim types by site | five leading types','Recorded claims')
    money=t['Claim Amount numeric']; valid=money[money.ge(0)]; cap=valid.quantile(.99)
    plt.figure(figsize=(10,5));valid[valid.le(cap)].plot.hist(bins=40,color='#365DA8');save('04_claim_amount','Claim amounts | nonnegative values through 99th percentile','USD','Records')
    disp=t['Disposition'].fillna('Missing').value_counts();bars(disp,'05_disposition','Claim disposition | including missing values')
    approved=t['Disposition'].isin(['Approve in Full','Settle']); paid=t.loc[approved & money.gt(0) & t['Close Amount numeric'].ge(0)].copy(); ratio=100*paid['Close Amount numeric']/paid['Claim Amount numeric']; plt.figure(figsize=(10,5));ratio[ratio.between(0,100)].plot.hist(bins=20,color='#365DA8');save('06_paid_ratio','Settlement ratios | displayed range 0–100%','Percent of requested amount','Records')
    counts=t['Airport Code'].value_counts();bars(counts.head(5),'07_airports','Five leading airport codes | claim volume')
    trend=t.loc[t['Close Amount numeric'].ge(0)].groupby('Received year')['Close Amount numeric'].sum(min_count=1);plt.figure(figsize=(10,5));trend.plot(marker='o',color='#365DA8');save('08_close_trend','Recorded close amounts by received year','Year','USD (sum of available values)')
    a['IATACode']=a['IATACode'].astype('string').str.strip().str.upper(); a=a[a['Country'].str.upper().isin(['UNITED STATES','USA','US'])].copy(); lat='LatitudeDecimalDegrees';lon='LongitudeDecimalDegrees';a=a[a[lat].between(-90,90)&a[lon].between(-180,180)&~((a[lat]==0)&(a[lon]==0))];a=a[['IATACode',lat,lon]].drop_duplicates();a=a[~a['IATACode'].duplicated(keep=False)];m=counts.rename('Claims').rename_axis('IATACode').reset_index().merge(a,on='IATACode',validate='one_to_one');states=gpd.read_file(f'zip://{data/"maps.zip"}!maps/states.shp').to_crs(4326);points=gpd.GeoDataFrame(m,geometry=gpd.points_from_xy(m[lon],m[lat]),crs=4326);fig,ax=plt.subplots(figsize=(12,7));states.plot(ax=ax,color='#D9E5F6',edgecolor='white');points.plot(ax=ax,markersize=points.Claims**.5*2,color='#70283F',alpha=.55);ax.set_xlim(-125,-66);ax.set_ylim(24,50);save('09_map','Recorded claims | contiguous US airport view','Longitude','Latitude')
    known=t['Disposition'].notna(); summary={'raw_rows':len(raw),'deduplicated_rows':len(t),'known_dispositions':int(known.sum()),'approved_or_settled':int(approved.sum()),'all_record_rate':float(approved.mean()),'known_rate':float(approved.sum()/known.sum()),'parsed_claim_amounts':int(money.notna().sum()),'median_nonnegative_claim':float(valid.median()),'maximum_claim':float(valid.max()),'ratio_records':len(ratio),'mean_ratio_percent':float(ratio.mean()),'median_ratio_percent':float(ratio.median()),'ratios_over_100':int(ratio.gt(100).sum()),'dates_excluded':int(t['Received year'].isna().sum()),'matched_airport_codes':len(m),'matched_claims':int(m.Claims.sum()),'top_airports':counts.head(5).to_dict()};return summary

if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
