from src1.forecast.forecast_defaults import ForecastDefaults

defaults = ForecastDefaults()

print("=" * 80)

print("Forecast Years            :", defaults.forecast_years)
print("Revenue Growth            :", defaults.long_term_revenue_growth)
print("Growth Fade              :", defaults.revenue_growth_fade)

print("Target EBIT Margin       :", defaults.target_ebit_margin)
print("Target Net Margin        :", defaults.target_net_margin)

print("Receivable Days          :", defaults.receivable_days)
print("Inventory Days           :", defaults.inventory_days)
print("Payable Days            :", defaults.payable_days)

print("Capex % Revenue          :", defaults.capex_percent_of_revenue)
print("Depreciation % Capex     :", defaults.depreciation_percent_capex)

print("Tax Rate                 :", defaults.tax_rate)
print("WACC                     :", defaults.wacc)
print("Terminal Growth          :", defaults.terminal_growth_rate)

print("=" * 80)