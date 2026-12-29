#!/usr/bin/env python3
"""Prepare synthetic single-cell stress copies, or check actual recalculated copies.
Expectations independently authored from the four-row sample facts; preparation is not execution.
"""
import argparse, math
from pathlib import Path
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
# name, source slug, edited cell, replacement, expected dashboard C6 onward, actual row expectations, chart cells
CASES=[
 ('event-id','event-session-capacity-check-in','A9',None,[98,0,27,1,1],{'H9':None,'I9':None,'J9':None,'K9':'Held missing reference','L9':-2,'M9':None},{'C14':0,'D14':0}),
 ('event-missing-count','event-session-capacity-check-in','G9',None,[98,0,27,1,0],{'I9':None,'K9':'Held missing/invalid count','L9':None},{'C14':0,'D14':0}),
 ('event-zero-count','event-session-capacity-check-in','G9',0,[115,0,30,0,0],{'H9':18,'I9':17,'J9':3,'K9':'Eligible','L9':None},{'C14':20,'D14':17}),
 ('event-duplicate','event-session-capacity-check-in','A9','Demo workshop A',[67,0,18,2,1],{'K6':'Held duplicate session','K9':'Held duplicate session','L9':-2},{'C12':60,'D12':45,'C14':0,'D14':0}),
 ('resource-id','monthly-project-resource-capacity-forecast','A7',None,[468,445,20,1,300],{'H7':None,'I7':None,'J7':'Held missing reference','K7':'Held missing reference','L7':300},{'C13':180,'D13':200}),
 ('resource-missing-fte','monthly-project-resource-capacity-forecast','D7',None,[468,445,20,1,300],{'K7':'Held missing/invalid hours or focus','L7':300},{'C13':180,'D13':200}),
 ('resource-zero-fte','monthly-project-resource-capacity-forecast','D7',0,[468,745,320,0,0],{'H7':0,'I7':-300,'J7':'Short','K7':'Eligible'},{'C13':180,'D13':500}),
 ('refund-id','returns-refunds-reconciliation','A7',None,[55,60,0,1,5,30,0],{'F7':None,'G7':'Held missing reference','H7':'Held missing reference','I7':30},{'C15':0,'D15':0}),
 ('refund-excess-id','returns-refunds-reconciliation','A8',None,[80,50,30,1,0,0,5],{'F8':None,'G8':'Held missing reference','I8':-5},{'C14':30,'D14':30}),
 ('refund-missing-paid','returns-refunds-reconciliation','E7',None,[55,60,0,1,5,0,0],{'F7':None,'H7':'Held missing/invalid amount','I7':None},{'C15':0,'D15':0}),
 ('refund-zero-paid','returns-refunds-reconciliation','E7',0,[105,60,50,0,5,0,0],{'F7':50,'G7':'Pending','H7':'Eligible'},{'C15':50,'D15':0}),
 ('volunteer-id','volunteer-shift-coverage-planner','A6',None,[9,8,2,1,2],{'G6':None,'H6':'Held missing reference','I6':'Held missing reference','J6':2},{'C12':4,'D12':5}),
 ('volunteer-missing-confirmed','volunteer-shift-coverage-planner','F6',None,[9,8,2,1,0],{'G6':None,'I6':'Held missing/invalid count','J6':None},{'C12':4,'D12':5}),
 ('volunteer-zero-confirmed','volunteer-shift-coverage-planner','F6',0,[15,8,8,0,0],{'G6':6,'H6':'Short','I6':'Eligible'},{'C12':10,'D12':5}),
 ('maintenance-id','recurring-maintenance-interval-register','A7',None,[0,2,2,1,1],{'E7':None,'F7':None,'G7':'Held missing reference','H7':'Held missing reference','I7':-11},{'C12':0,'C15':1}),
 ('maintenance-missing-interval','recurring-maintenance-interval-register','D7',None,[0,2,2,1,0],{'E7':None,'H7':'Held invalid interval','I7':None},{'C12':0,'C15':1}),
 ('maintenance-zero-interval','recurring-maintenance-interval-register','D7',0,[0,2,2,1,0],{'E7':None,'H7':'Held invalid interval','I7':None},{'C12':0,'C15':1}),
 ('bundle-id','digital-product-bundle-discount-scenarios','A7',None,[3,160,.25,1],{'G7':None,'H7':None,'I7':None,'J7':'Held missing reference'},{'C13':None}),
 ('bundle-missing-units','digital-product-bundle-discount-scenarios','F7',None,[3,160,.25,1],{'I7':None,'J7':'Held invalid scenario inputs'},{'C13':None}),
 ('bundle-zero-units','digital-product-bundle-discount-scenarios','F7',0,[4,160,.28,0],{'I7':0,'J7':'Eligible'},{'C13':0}),
 ('wholesale-id','wholesale-quantity-tier-landed-cost','A6',None,[3,2215/300,810,1],{'G6':None,'H6':None,'I6':'Held missing reference'},{'C12':None}),
 ('wholesale-missing-price','wholesale-quantity-tier-landed-cost','D6',None,[3,2215/300,810,1],{'H6':None,'I6':'Held invalid quote inputs'},{'C12':None}),
 ('wholesale-zero-price','wholesale-quantity-tier-landed-cost','D6',0,[4,.8,40,0],{'G6':40,'H6':.8,'I6':'Eligible'},{'C12':.8}),
 ('event-partial','event-session-capacity-check-in','B204','Workshop',[120,1,27,1,0],{'K204':'Held missing reference','L204':None,'K205':None},{}),
 ('resource-partial','monthly-project-resource-capacity-forecast','B204','Design',[738,745,50,1,0],{'K204':'Held missing reference','L204':None,'K205':None},{}),
 ('refund-partial','returns-refunds-reconciliation','B204','Website',[105,80,30,1,5,0,0],{'H204':'Held missing reference','I204':None,'H205':None},{}),
 ('volunteer-partial','volunteer-shift-coverage-planner','B204','Welcome',[15,12,4,1,0],{'I204':'Held missing reference','J204':None,'I205':None},{}),
 ('maintenance-partial','recurring-maintenance-interval-register','B204','Equipment',[1,2,3,1,0],{'H204':'Held missing reference','I204':None,'H205':None},{'C15':1}),
 ('bundle-partial','digital-product-bundle-discount-scenarios','B204','Starter',[3,180,.28,2],{'J204':'Held missing reference','J6':'Held duplicate offer','J205':None},{'C12':None}),
 ('wholesale-partial','wholesale-quantity-tier-landed-cost','B204','Tier A',[3,2215/300,810,2],{'I204':'Held missing reference','I6':'Held duplicate tier','I205':None},{'C12':None}),

]
def eq(a,b):
    if a in ('',None) and b in ('',None):return True
    if isinstance(a,(int,float)) and isinstance(b,(int,float)):return math.isclose(a,b,abs_tol=1e-8,rel_tol=1e-8)
    return a==b
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--prepare-dir',type=Path);p.add_argument('--recalculated-dir',type=Path)
    p.add_argument('--case',action='append',help='Optional case names to restrict preparation/check')
    a=p.parse_args(); assert a.prepare_dir or a.recalculated_dir
    chosen=[x for x in CASES if not a.case or x[0] in a.case]
    if a.prepare_dir:
        a.prepare_dir.mkdir(parents=True,exist_ok=True)
        for name,slug,cell,value,*_ in chosen:
            w=load_workbook(ROOT/(slug+'.xlsx'));w['Tracker'][cell]=value;w.save(a.prepare_dir/(name+'.xlsx'))
        print('Prepared',len(chosen),'mutation copies only; no calculation claimed')
    if a.recalculated_dir:
        for name,slug,cell,value,k,rows,chart in chosen:
            w=load_workbook(a.recalculated_dir/(name+'.xlsx'),data_only=True);t=w['Tracker'];d=w['Dashboard']
            assert eq(t[cell].value,value),(name,cell,t[cell].value,value)
            for key,target in rows.items():assert eq(t[key].value,target),(name,key,t[key].value,target)
            for idx,target in enumerate(k,6):assert eq(d[f'C{idx}'].value,target),(name,f'C{idx}',d[f'C{idx}'].value,target)
            for key,target in chart.items():assert eq(d[key].value,target),(name,key,d[key].value,target)
            assert all(c.value in ('',None) for c in t[205])
            assert not any(c.data_type=='e' for sheet in w for row in sheet.iter_rows() for c in row)
            print('PASS',name,k)
if __name__=='__main__':main()
