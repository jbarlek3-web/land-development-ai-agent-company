import pandas as pd
import numpy as np
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

def get_npv(rate, flows):
    return sum(f / (1 + rate)**i for i, f in enumerate(flows))

def get_irr(flows, iterations=1000):
    rate = 0.1
    for _ in range(iterations):
        npv = get_npv(rate, flows)
        if abs(npv) < 0.01:
            return rate
        derivative = sum(-i * f / (1 + rate)**(i + 1) for i, f in enumerate(flows))
        if derivative == 0: break
        new_rate = rate - npv / derivative
        if abs(new_rate - rate) < 0.00001: return new_rate
        rate = new_rate
        if abs(rate) > 100: return None
    return rate

def calculate_scenario(scenario_type, cost_infl=0, rate_delta=0):
    acquisition = 800000
    if scenario_type == 'A':
        base_reno = 12000 * 80
        base_new = 10000 * 250
        rent = 22.00
        vacancy = 0.05
        base_cap = 0.065
        lease_up = 0.5
        area = 22000
    else:
        base_reno = 12000 * 50
        base_new = 8000 * 200
        rent = 20.00
        vacancy = 0.08
        base_cap = 0.07
        lease_up = 0.7
        area = 20000
        
    reno = base_reno * (1 + cost_infl)
    new_c = base_new * (1 + cost_infl)
    soft = (reno + new_c) * 0.15
    total_dev = reno + new_c + soft
    total_inv = acquisition + total_dev
    
    noi = area * rent * (1 - vacancy)
    exit_cap = base_cap + rate_delta
    exit_val = noi / exit_cap
    disc_rate = 0.10 + rate_delta
    
    cf = [
        -(acquisition + total_dev * 0.2),
        -(total_dev * 0.8),
        noi * lease_up,
        noi,
        noi,
        noi + exit_val
    ]
    
    irr = get_irr(cf)
    npv = get_npv(disc_rate, cf)
    return irr, npv, total_inv, noi

# Create Excel
wb = openpyxl.Workbook()
wb.remove(wb.active)

header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")

def create_summary_sheet(wb):
    ws = wb.create_sheet("Executive Summary")
    ws.append(["298 Pauline Drive - HBU Underwriting Model"])
    ws.merge_cells('A1:E1')
    ws['A1'].font = Font(size=16, bold=True)
    
    ws.append([])
    ws.append(["Scenario Comparison", "Scenario A: Medical Office", "Scenario B: Retail Strip (HBU)"])
    
    irr_a, npv_a, inv_a, noi_a = calculate_scenario('A')
    irr_b, npv_b, inv_b, noi_b = calculate_scenario('B')
    
    data = [
        ["Total Investment", inv_a, inv_b],
        ["Stabilized NOI", noi_a, noi_b],
        ["Base Case IRR", irr_a, irr_b],
        ["Base Case NPV (10%)", npv_a, npv_b],
        ["Status", "Alternative", "Highest & Best Use"]
    ]
    
    for row in data:
        ws.append(row)
        
    for cell in ws[3]:
        cell.font = header_font
        cell.fill = header_fill
        
    for row in ws.iter_rows(min_row=4, max_row=8, min_col=2, max_col=3):
        for cell in row:
            if row[0].row in [4, 5, 7]:
                cell.number_format = '"$"#,##0'
            elif row[0].row == 6:
                cell.number_format = '0.00%'

def create_sensitivity_sheet(wb, scenario_name, scenario_code):
    ws = wb.create_sheet(f"Sensitivity - {scenario_name}")
    ws.append([f"Sensitivity Analysis: {scenario_name}"])
    ws.merge_cells('A1:F1')
    ws['A1'].font = Font(size=14, bold=True)
    
    ws.append([])
    ws.append(["IRR Analysis", "Rate Delta (-1%)", "Base (0%)", "Rate Delta (+1%)", "Rate Delta (+2%)"])
    
    cost_inflations = [-0.1, 0, 0.1, 0.2]
    rate_deltas = [-0.01, 0, 0.01, 0.02]
    
    for cost in cost_inflations:
        row = [f"Cost Infl. {cost:+.0%}"]
        for delta in rate_deltas:
            irr, _, _, _ = calculate_scenario(scenario_code, cost, delta)
            row.append(irr)
        ws.append(row)
        
    for cell in ws[3]:
        cell.font = header_font
        cell.fill = header_fill
    for row in ws.iter_rows(min_row=4, max_row=7, min_col=2, max_col=5):
        for cell in row:
            cell.number_format = '0.00%'
            
    ws.append([])
    ws.append(["NPV Analysis (k)", "Rate Delta (-1%)", "Base (0%)", "Rate Delta (+1%)", "Rate Delta (+2%)"])
    
    for cost in cost_inflations:
        row = [f"Cost Infl. {cost:+.0%}"]
        for delta in rate_deltas:
            _, npv, _, _ = calculate_scenario(scenario_code, cost, delta)
            row.append(npv / 1000)
        ws.append(row)
        
    start_row = 10
    for cell in ws[start_row]:
        cell.font = header_font
        cell.fill = header_fill
    for row in ws.iter_rows(min_row=start_row+1, max_row=start_row+4, min_col=2, max_col=5):
        for cell in row:
            cell.number_format = '"$"#,##0"k"'

create_summary_sheet(wb)
create_sensitivity_sheet(wb, "Scenario A", "A")
create_sensitivity_sheet(wb, "Scenario B", "B")

for ws in wb.worksheets:
    for col in ws.columns:
        max_length = 0
        first_cell = col[0]
        column = get_column_letter(first_cell.column)
        for cell in col:
            try:
                if cell.value and len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        ws.column_dimensions[column].width = max_length + 2

wb.save("/home/ubuntu/skills/institutional-hbu-underwriter/templates/HBU_Underwriting_Template.xlsx")
print("Template Excel generated successfully.")
