"""Smart Traffic Signal Simulator - adaptive green timing vs fixed timing."""
import random
from dataclasses import dataclass,field

@dataclass
class Approach:
    name:str; queue:int=0; arrivals_per_min:float=6; cleared:int=0; total_wait:int=0
    def arrive(self,rng): self.queue+=max(0,int(rng.gauss(self.arrivals_per_min,2)))

def simulate(minutes=20,adaptive=True,seed=3):
    rng=random.Random(seed)
    roads=[Approach("North",6,2.2),Approach("South",4,1.5),Approach("East",10,3.6),Approach("West",3,1.2)]
    cycle=0
    for minute in range(minutes):
        for r in roads: r.arrive(rng)
        # pick road: busiest queue if adaptive, else round-robin
        green=max(roads,key=lambda r:r.queue) if adaptive else roads[cycle%4]
        capacity=10  # vehicles cleared per green minute
        move=min(green.queue,capacity); green.queue-=move; green.cleared+=move
        for r in roads: r.total_wait+=r.queue
        cycle+=1
    return roads

def report(label,roads):
    cleared=sum(r.cleared for r in roads); waiting=sum(r.queue for r in roads); wait=sum(r.total_wait for r in roads)
    print(f"\n{label}: cleared {cleared} vehicles, still queued {waiting}, total wait-score {wait}")
    for r in roads: print(f"  {r.name:6} cleared {r.cleared:3}  queue left {r.queue:3}")
    return cleared,waiting,wait

if __name__=="__main__":
    print("Smart Traffic Signal Simulator (20 minutes, same traffic both runs)")
    fixed=report("FIXED round-robin signals",simulate(adaptive=False))
    smart=report("SMART adaptive signals",simulate(adaptive=True))
    if smart[0]>fixed[0] or smart[2]<fixed[2]:
        print(f"\nResult: adaptive cleared {smart[0]-fixed[0]:+} more vehicles and cut wait-score by {fixed[2]-smart[2]}.")
    print("Logic: each minute the longest queue gets green, like real sensor-based junctions.")
