# Project Titan Coding Standards

---

# General Principles

- One responsibility per class
- One responsibility per module
- Small, readable functions
- Explicit names
- No duplicate logic

---

# Naming

Classes

PascalCase

Example

ForecastEngine

Functions

snake_case

Example

calculate_wacc()

Variables

snake_case

Constants

UPPER_CASE

---

# Type Hints

Every public function should use type hints.

Example

def calculate(
    company: CompanyFinancials
) -> ValuationResult:

---

# Docstrings

Every public class and method requires a docstring.

---

# Logging

Use logging.

Never use print() in production code.

---

# Configuration

No hardcoded paths.

No hardcoded assumptions.

Everything belongs in config.

---

# Error Handling

Raise meaningful exceptions.

Log errors.

Never silently ignore failures.

---

# Testing

Every module must have

Unit Tests

Integration Tests

---

# Documentation

Whenever a public interface changes

Update

README

Architecture

Data Model

Pipeline

---

# Git

Feature Branches

Meaningful Commit Messages

Tagged Releases

Code Reviews