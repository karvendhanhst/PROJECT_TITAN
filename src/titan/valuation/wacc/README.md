# WACC (Weighted Average Cost of Capital)

## Purpose

The WACC module calculates the Weighted Average Cost of Capital using the
Capital Asset Pricing Model (CAPM) for the cost of equity.

This module is responsible only for WACC-related calculations and does not
perform Discounted Cash Flow (DCF) valuation.

---

## Financial Theory

The Weighted Average Cost of Capital represents the average rate of return
required by providers of capital.

It is commonly used as the discount rate in DCF valuation.

---

## Formula

Cost of Equity

Re = Rf + β × ERP

Where

- Rf = Risk-Free Rate
- β = Equity Beta
- ERP = Equity Risk Premium

---

After-Tax Cost of Debt

Rd(after tax) = Rd × (1 − Tax Rate)

---

Capital Structure

Weight of Equity = Equity / (Equity + Debt)

Weight of Debt = Debt / (Equity + Debt)

---

Weighted Average Cost of Capital

WACC = We × Re + Wd × Rd(after tax)

---

## Inputs

- Risk-Free Rate
- Beta
- Equity Risk Premium
- Cost of Debt
- Tax Rate
- Market Value of Equity
- Market Value of Debt

---

## Outputs

- Cost of Equity
- After-Tax Cost of Debt
- Equity Weight
- Debt Weight
- WACC

---

## Dependencies

None

This module is independent.

---

## Used By

- Discount Factor
- DCF Valuation
- Reverse DCF
- Monte Carlo Valuation
- Sensitivity Analysis

---

## References

- Aswath Damodaran – Investment Valuation
- CFA Institute – Equity Valuation
- McKinsey – Valuation