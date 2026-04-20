from src.manager import Manager
from src.models import Parameters

def get_manager():
    params = Parameters(
        apartments_json_path="data/apartments.json",
        tenants_json_path="data/tenants.json",
        transfers_json_path="data/transfers.json",
        bills_json_path="data/bills.json"
    )
    return Manager(params)

def test_settlement_data_integrity():
    manager = get_manager()
    
    total_costs = manager.get_apartment_costs("apart-polanka", 2024, 1)
    settlement = manager.get_settlement("apart-polanka", 2024, 1)
    settlements = manager.create_tenants_settlements(settlement)
    
    total_due = sum(s.total_due_pln for s in settlements)
    
    assert round(total_due, 2) == round(total_costs, 2)

def test_get_debtors_functional():
    manager = get_manager()
    debtors = manager.get_debtors("apart-polanka", 1, 2024)
    
    assert isinstance(debtors, list)

def test_get_tax_functional():
    manager = get_manager()
    tax_amount = manager.get_tax(2024, 1, 0.085)
    
    assert isinstance(tax_amount, int)
    assert tax_amount >= 0