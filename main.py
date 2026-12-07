#!/usr/bin/env python3
"""Estimate round duct diameter from airflow and velocity."""
import argparse,json,math
def calculate(flow,velocity):
    if flow<=0 or velocity<=0: raise ValueError("Flow and velocity must be positive.")
    area=(flow/3600)/velocity; diameter=math.sqrt(4*area/math.pi)
    return {"area_m2":area,"diameter_m":diameter,"diameter_mm":diameter*1000}
def main():
    p=argparse.ArgumentParser(description="Round duct sizing estimator")
    p.add_argument("--flow",type=float,default=500); p.add_argument("--velocity",type=float,default=3)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert calculate(500,3)["diameter_mm"]>0; print("Self-test passed."); return
        print(json.dumps(calculate(a.flow,a.velocity),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
