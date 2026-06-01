# Risk Control Clause Mapper

Risk Control Clause Mapper is a small open-source toolkit for turning investment restriction clauses into a structured risk-control checklist.

It is designed for compliance, risk control, and operations teams who need to map fund or portfolio contract clauses to system configuration items. The project intentionally uses anonymized examples and does not include any real product, client, company, or contract names.

## What it does

- Defines a simple JSON format for clause-to-control mapping.
- Validates whether each control item has the required fields.
- Groups controls by category and severity.
- Generates a Markdown summary that can be reviewed before system configuration.

## Example use cases

- Extract investment scope restrictions into a control table.
- Track which contract clause supports each risk-control setting.
- Review missing thresholds, missing clause references, or unclear control ownership.
- Create an auditable bridge between legal documents and risk systems.

## Quick start

```bash
python3 -m riskmapper validate examples/sample_controls.json
python3 -m riskmapper report examples/sample_controls.json
```

## Data model

Each control item records:

- `control_id`: internal control identifier
- `clause_ref`: anonymized clause reference
- `category`: investment scope, concentration, leverage, liquidity, counterparty, or other
- `rule`: plain-language control requirement
- `threshold`: structured threshold value when applicable
- `severity`: low, medium, high, or critical
- `system_field`: target field or module in the risk-control system
- `evidence`: short explanation of how the clause supports the control

See [schemas/control.schema.json](schemas/control.schema.json) and [examples/sample_controls.json](examples/sample_controls.json).

## Project status

This project is in an early public stage. The initial goal is to provide a clean, transparent, reusable structure for contract-to-control mapping. Future work may include CSV import/export, clause extraction helpers, richer validation rules, and templates for review workflows.

## Privacy and anonymization

Do not commit confidential contracts, product names, company names, client names, account identifiers, or non-public business terms. Use generic names and anonymized clause references in examples and issues.

## License

MIT
