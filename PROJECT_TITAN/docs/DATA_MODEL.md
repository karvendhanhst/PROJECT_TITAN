# Project Titan Data Model

Version: 2.0

---

# Purpose

The data model defines the core business objects used throughout Project Titan.

Every module must consume and produce these objects rather than raw dictionaries.

---

# Root Object

CompanyFinancials

Represents one company analysis.

Contains

Metadata

Income Statement

Balance Sheet

Cash Flow

Ratios

Forecast

Valuation

Research

Validation

---

# Metadata

Stores company information.

Fields

Company Name

Ticker

ISIN

Exchange

Sector

Industry

Currency

Reporting Unit

Financial Year End

---

# Income Statement

Stores historical income statement data.

Fields

Revenue

Other Income

COGS

Employee Cost

Operating Expenses

EBITDA

Depreciation

EBIT

Finance Cost

PBT

Tax

PAT

EPS

Every line item stores multiple years.

Example

Revenue

FY2021

FY2022

FY2023

FY2024

FY2025

---

# Balance Sheet

Fields

Cash

Receivables

Inventory

Other Current Assets

PPE

Intangible Assets

Investments

Total Assets

Trade Payables

Debt

Lease Liabilities

Other Liabilities

Total Liabilities

Share Capital

Reserves

Equity

---

# Cash Flow Statement

Fields

Operating Cash Flow

Investing Cash Flow

Financing Cash Flow

Capex

Free Cash Flow

Net Increase in Cash

Opening Cash

Closing Cash

---

# Ratios

Growth

Revenue CAGR

PAT CAGR

EBITDA Margin

EBIT Margin

Net Margin

Liquidity

Current Ratio

Quick Ratio

Cash Ratio

Efficiency

Asset Turnover

Inventory Days

Receivable Days

Payable Days

Cash Conversion Cycle

Profitability

ROE

ROCE

ROIC

ROA

Leverage

Debt Equity

Interest Coverage

Net Debt EBITDA

Quality

Piotroski F Score

Altman Z Score

Beneish M Score

---

# Forecast

Stores projected financial statements.

Years

FY2026

FY2027

FY2028

FY2029

FY2030

Projected Items

Revenue

EBITDA

EBIT

PAT

Operating Cash Flow

Capex

Free Cash Flow

Debt

Cash

---

# Valuation

Contains valuation outputs.

Fields

Enterprise Value

Equity Value

Intrinsic Value

Fair Value Per Share

Current Market Price

Upside

Downside

Margin of Safety

---

# Sensitivity

Stores valuation sensitivity.

Dimensions

WACC

Terminal Growth

Scenario

Bull

Base

Bear

---

# Relative Valuation

Fields

PE

EV EBITDA

EV Sales

PB

PEG

Target Multiple

Fair Value

---

# Research

Fields

Business Overview

Industry Overview

SWOT

Management

Key Risks

Catalysts

Investment Thesis

Recommendation

Target Price

---

# Validation

Stores extraction quality.

Checks

Assets = Liabilities + Equity

Cash Flow Balance

Duplicate Items

Missing Years

Missing Values

Confidence Score

Validation Status

---

# Ownership Rules

Extraction Layer

Creates statements.

Normalization Layer

Standardizes statements.

Validation Layer

Validates statements.

Analytics Layer

Calculates ratios.

Forecast Layer

Creates projections.

Valuation Layer

Creates valuation.

Presentation Layer

Generates reports.

No layer modifies another layer's responsibility.

---

# Design Principles

Single Source of Truth

Immutable Results

Strong Typing

No Raw Dictionaries

Configuration Driven

Extensible

Testable