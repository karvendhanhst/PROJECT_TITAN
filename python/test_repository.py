from src1.repository.company_repository import CompanyRepository
from src1.models.income_statement import IncomeStatementYear

repo = CompanyRepository()

company = repo.get_company()

company.metadata.company_name = "Infosys"

company.income_statements.append(

    IncomeStatementYear(

        year="FY2025",

        revenue=195000,

        pat=32000

    )

)

repo.set_company(company)

print("=" * 50)

print(repo.metadata.company_name)

print(repo.income_statements[0])

print("=" * 50)