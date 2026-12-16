import pandapower as pp
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pandapower.plotting as pplt
import csv
import os


# Creating IEEE 5 Bus Configuration
def create_grid():

    grid = pp.create_empty_network(name="Grid")

    # Creating 5 buses
    b1 = pp.create_bus(grid, name="North", vn_kv=110)
    b2 = pp.create_bus(grid, name="South", vn_kv=110)
    b3 = pp.create_bus(grid, name="Lake", vn_kv=110)
    b4 = pp.create_bus(grid, name="Main", vn_kv=110)
    b5 = pp.create_bus(grid, name="Elm", vn_kv=110)

    bus = [b1, b2, b3, b4, b5]

    # Line configuration
    line_data = [
        (0, 1, 0.02, 0.06, 0.030, 130),  # North-South
        (0, 2, 0.08, 0.24, 0.025, 60),   # North-Lake
        (1, 2, 0.06, 0.18, 0.020, 40),   # South-Lake
        (1, 3, 0.06, 0.18, 0.020, 40),   # South-Main
        (1, 4, 0.04, 0.12, 0.015, 80),   # South-Elm
        (2, 3, 0.01, 0.03, 0.010, 30),   # Lake-Main
        (3, 4, 0.08, 0.24, 0.025, 10)    # Main-Elm
    ]

    Z_base = (110 ** 2) / 100
    frequency = 50

    line_names = [
        "North-South",
        "North-Lake",
        "South-Lake",
        "South-Main",
        "South-Elm",
        "Lake-Main",
        "Main-Elm"
    ]

    # Creating transmission lines
    for i, (f, t, r_pu, x_pu, b_pu, rating) in enumerate(line_data):

        r_ohm = r_pu * Z_base
        x_ohm = x_pu * Z_base

        c_nf = (b_pu / (2 * 3.14159265359 * frequency * Z_base)) * 1e9

        max_i = rating / (3 ** 0.5 * 110)

        pp.create_line_from_parameters(
            grid,
            from_bus=bus[f],
            to_bus=bus[t],
            length_km=1,
            r_ohm_per_km=r_ohm,
            x_ohm_per_km=x_ohm,
            c_nf_per_km=c_nf,
            max_i_ka=max_i,
            name=line_names[i]
        )
    # Creating Generator
    pp.create_ext_grid(grid,b1,vm_pu=1.06,name="Slack gen")
    pp.create_gen(grid,b2, p_mw=40,min_q_mvar=-30,max_q_mvar=30,vm_pu=1)
    load_data=[
        (20,10,b2),
        (45,15,b3),
        (40,5,b4),
        (60,10,b5)
        ]
    for p,q,b in load_data:
        pp.create_load(grid,b,p_mw=p,q_mvar=q)

    return grid

# def load_flow():
#     grid=create_grid()  
#     pp.runpp(grid)
#     print(grid.res_bus) 
#     print(grid.res_line) 
#     print(grid.res_gen)

def contingency_analysis():
    grid=create_grid()
    vmax=1.05
    vmin=0.95
    llmax=100
    voltmax=0
    lloadmax=0
    voltmin=float("inf")
    maxvoltoutageline=None
    minvoltoutageline=None
    lloadoutageline=None
    maxvoltbus=None
    minvoltbus=None
    maxloadline=None
    contingency_result=[]
    worst_result=[]
    
    
    critical=list()
    lines=grid.line.index
    for l in lines:
        try:
            grid.line.loc[l,"in_service"]=False
            pp.runpp(grid,enforce_q_limits=True)
            active_lines = grid.line.index[grid.line.in_service]
            max_loading=grid.res_line.loc[
    active_lines,"loading_percent"
].max()
            maxloadline_current = grid.res_line.loc[
          active_lines, "loading_percent"
      ].idxmax()
            
            if(grid.res_bus.vm_pu.max()>vmax or grid.res_bus.vm_pu.min()<vmin or max_loading>llmax):
                critical.append(l)
                
                if grid.res_bus.vm_pu.max() > vmax:
                  voltmax = grid.res_bus.vm_pu.max()
                  maxvoltoutageline = l
                  maxvoltbus = grid.res_bus.vm_pu.idxmax()

                if grid.res_bus.vm_pu.min() < vmin:
                  voltmin = grid.res_bus.vm_pu.min()
                  minvoltoutageline = l
                  minvoltbus = grid.res_bus.vm_pu.idxmin()

                if max_loading > lloadmax:
                  lloadmax = max_loading
                  lloadoutageline = l
                  maxloadline = grid.res_line.loc[
        active_lines, "loading_percent"
    ].idxmax()
            contingency_result.append({"Outaged Line": grid.line.loc[l, "name"],
            "Maximum Voltage (pu)":  grid.res_bus.vm_pu.max(),
            "Maximum Voltage Bus": grid.bus.loc[grid.res_bus.vm_pu.idxmax(), "name"],
            "Minimum Voltage (pu)":grid.res_bus.vm_pu.min() ,
            "Minimum Voltage Bus": grid.bus.loc[grid.res_bus.vm_pu.idxmin(), "name"],
            "Maximum Loading (%)": max_loading,
            "Overloaded Line": grid.line.loc[maxloadline_current, "name"],
            "Status":"Converged"})
            
            
                    
        except pp.LoadflowNotConverged:
            critical.append(l)
            contingency_result.append({
        "Outaged Line": grid.line.loc[l, "name"],
        "Maximum Voltage (pu)": None,
        "Maximum Voltage Bus": None,
        "Minimum Voltage (pu)": None,
        "Minimum Voltage Bus": None,
        "Maximum Loading (%)": None,
        "Overloaded Line": None,
        "Status": "Not Converged"
    })
        grid.line.loc[l,"in_service"]=True
        
        
    # Writing in file
    
    
    df1=pd.DataFrame(contingency_result)
    df1.to_csv(r"C:\Users\madur\OneDrive\Documents\N-1ContingencyAnalysisof5BusNet\Contingency_Report.csv",index=False)
    worst_result.append({
        "Maximum Voltage": voltmax,
        "Max Volt Outaged Line":maxvoltoutageline,
        "Max Voltage Bus":maxvoltbus,
        "Minimum Voltage": voltmin,
        "Min Volt Outaged Line":minvoltoutageline,
        "Min Voltage Bus":minvoltbus,
        "Maximum Loaded Percentage": lloadmax,
        "Max Loaded Outaged Line": lloadoutageline,
        "Maximum Loaded Line": maxloadline 
        })
    df2=pd.DataFrame(worst_result)
    df2.to_csv(r"C:\Users\madur\OneDrive\Documents\N-1ContingencyAnalysisof5BusNet\Worst_Case_Report.csv",index=False)
   
    
    # Printing Report
    
    print("\nN-1 CONTINGENCY ANALYSIS REPORT")

    print(f"\nMaximum Voltage: {voltmax:.4f} pu")
    print(f"Outaged Line: {grid.line.loc[maxvoltoutageline, 'name']}")
    print(f"Voltage at Bus: {grid.bus.loc[maxvoltbus, 'name']}")

    print(f"\nMinimum Voltage: {voltmin:.4f} pu")
    print(f"Outaged Line: {grid.line.loc[minvoltoutageline, 'name']}")
    print(f"Voltage at Bus: {grid.bus.loc[minvoltbus, 'name']}")

    print(f"\nMaximum Loading: {lloadmax:.2f}%")
    print(f"Outaged Line: {grid.line.loc[lloadoutageline, 'name']}")
    print(f"Overloaded Line: {grid.line.loc[maxloadline, 'name']}")
    
        
        
        
      
    #Plotting graph 
    ax=pplt.simple_plot(grid)
    calc=pplt.create_line_collection(grid,
        lines=critical,color="red",linewidth=5,use_bus_geodata=True
        )
    pplt.draw_collections([calc],ax=ax)
    save_path = os.path.join(
    r"C:\Users\madur\OneDrive\Documents\N-1ContingencyAnalysisof5BusNet",
    "Contingency_Analysis.png"
)

    ax.figure.savefig(
    save_path,
    dpi=300,
    bbox_inches="tight"
)

    print("Image saved:", os.path.exists(save_path))
    print("Saved location:", save_path)
    plt.show()
contingency_analysis()
    
