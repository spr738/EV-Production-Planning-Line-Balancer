"""Greedy precedence-aware line balancing demo with illustrative task times."""
TASKS={"chassis":(8,[]),"harness":(6,["chassis"]),"battery":(10,["chassis"]),"motor":(7,["chassis"]),"connect":(8,["battery","motor","harness"]),"test":(9,["connect"]),"finish":(5,["test"])}

def balance(tasks, takt):
    pending=set(tasks); done=set(); stations=[]
    while pending:
        station=[]; used=0; progress=True
        while progress:
            progress=False
            for name in sorted(pending):
                duration, predecessors=tasks[name]
                if set(predecessors)<=done and used+duration<=takt:
                    station.append(name); used+=duration; pending.remove(name); done.add(name); progress=True; break
        if not station: raise ValueError("Cycle or task longer than takt; review precedence and task times")
        stations.append((station,used))
    return stations

def main():
    demand_per_shift=48; shift_minutes=480; takt=shift_minutes/demand_per_shift
    stations=balance(TASKS,takt); total=sum(t for t,_ in TASKS.values())
    print(f"Demand {demand_per_shift}/shift | available {shift_minutes} min | takt {takt:.1f} min/unit")
    for i,(tasks,time) in enumerate(stations,1): print(f"Station {i}: {', '.join(tasks)} ({time}/{takt:.1f} min)")
    print(f"Stations: {len(stations)} | theoretical efficiency: {100*total/(len(stations)*takt):.1f}%")
if __name__=="__main__": main()
