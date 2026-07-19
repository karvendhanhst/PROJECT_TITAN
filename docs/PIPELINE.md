# Project Titan Pipeline

Version: 2.0

---

# Purpose

The Project Titan Pipeline defines the end-to-end workflow for transforming an Annual Report into a complete equity research output.

Each stage has one responsibility.

Each stage receives a defined input and produces a defined output.

No stage should skip another stage.

---

# Pipeline Overview

Annual Report

↓

PDF Extraction

↓

Statement Classification

↓

Table Detection

↓

Financial Extraction

↓

Normalization

↓

Validation

↓

Financial Repository

↓

Ratio Analysis

↓

Forecast

↓

Valuation

↓

Presentation

↓

Research Report

---

# Stage 1 - Load Input

Input

Annual Report PDF

Responsibility

Load PDF from disk.

Output

PDF Document

---

# Stage 2 - PDF Extraction

Module

PDF Parser

Input

PDF Document

Responsibility

Extract text

Extract tables

Extract page metadata

Output

Extracted Pages

Extracted Tables

---

# Stage 3 - Statement Classification

Module

Statement Classifier

Input

Extracted Pages

Responsibility

Identify

Income Statement

Balance Sheet

Cash Flow Statement

Notes

Output

Statement Pages

---

# Stage 4 - Table Detection

Module

Table Locator

Input

Statement Pages

Responsibility

Locate the primary financial tables.

Output

Financial Tables

---

# Stage 5 - Financial Extraction

Module

Financial Extractor

Input

Financial Tables

Responsibility

Extract financial line items.

Output

Raw Financial Data

---

# Stage 6 - Normalization

Modules

Financial Dictionary

Financial Mapper

Normalizer

Data Cleaner

Unit Detector

Input

Raw Financial Data

Responsibility

Standardize names

Clean numbers

Detect units

Normalize years

Output

Normalized Financial Data

---

# Stage 7 - Validation

Module

Validation Engine

Checks

Assets = Liabilities + Equity

Cash Flow Balance

Duplicate Items

Missing Years

Missing Values

Output

Validated Financial Data

Validation Report

---

# Stage 8 - Repository

Module

CompanyFinancialsRepository

Responsibility

Store all validated financial information.

Acts as the Single Source of Truth.

Output

CompanyFinancials

---

# Stage 9 - Analytics

Modules

Ratio Engine

Trend Engine

Quality Engine

Responsibility

Calculate

Growth

Margins

Liquidity

Profitability

Efficiency

Leverage

Quality Scores

Output

Financial Ratios

---

# Stage 10 - Forecast

Module

Forecast Engine

Input

Historical Financial Data

Responsibility

Forecast future financial statements.

Output

ForecastResult

---

# Stage 11 - Valuation

Modules

DCF Engine

Relative Valuation

Sensitivity Engine

Responsibility

Calculate

Enterprise Value

Equity Value

Intrinsic Value

Fair Value

Output

ValuationResult

---

# Stage 12 - Presentation

Modules

Excel Builder

Dashboard

Research Report

Responsibility

Generate professional deliverables.

Output

Excel Workbook

Research Report

Dashboard

---

# Error Handling

Each stage should:

Validate its input.

Return structured errors.

Log failures.

Never terminate the entire pipeline without reporting the reason.

---

# Logging

Every stage must write logs.

Example

INFO

Loading PDF

INFO

Extracting Financial Statements

WARNING

Missing FY2022 Revenue

ERROR

Cash Flow Validation Failed

---

# Future Extensions

OCR

AI Financial Extraction

Market Data APIs

Peer Comparison

Portfolio Analytics

REST API

Web Application

Cloud Deployment

---

# Pipeline Principles

One Input

One Output

One Responsibility

No Circular Dependencies

Single Source of Truth

Configuration Driven

Fully Testable