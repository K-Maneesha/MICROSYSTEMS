
from app.services.outlet_service import (
    get_all_outlets,
    get_outlet_by_code,
    get_outlet_billing,
    get_outlet_visits
)

from app.services.performance_service import (
    get_monthly_billing,
    get_bdm_visit_performance
)

from app.services.gps_service import verify_outlet_location


print("\n========== OUTLET SERVICE TEST ==========")

outlets = get_all_outlets()
print("Total outlets:", len(outlets))

if not outlets.empty:
    outlet_code = outlets.iloc[0]["Outlet Code"]

    outlet = get_outlet_by_code(outlet_code)
    print("Outlet details:", outlet["Outlet Name"])

    billing = get_outlet_billing(outlet_code)
    print("Billing records:", len(billing))

    visits = get_outlet_visits(outlet_code)
    print("Historical visits:", len(visits))


print("\n========== PERFORMANCE SERVICE TEST ==========")

monthly = get_monthly_billing()
print(monthly.to_string(index=False))

bdm_performance = get_bdm_visit_performance("BDM001")
print("\nBDM001 Performance:", bdm_performance)


print("\n========== GPS SERVICE TEST ==========")

gps_result = verify_outlet_location(
    11.0000, 76.0000,
    11.0000, 76.0000,
    10
)

print("GPS Result:", gps_result)

print("\n========== SERVICE TEST COMPLETED ==========")
