# Migration Workflow

## 1. Source Extraction

Raw data is assumed to originate from a fictional legacy practice management system.

The extracted data is stored as CSV files for this demonstration.

---

## 2. Data Profiling

The source datasets are profiled to identify:

- Missing values
- Duplicate records
- Data types
- Invalid values
- Referential integrity issues

---

## 3. Data Cleaning

Cleaning activities include:

- Removing whitespace
- Standardising text
- Standardising email addresses
- Standardising phone numbers
- Removing duplicates
- Converting dates
- Converting numeric fields

---

## 4. Data Mapping

Source fields are mapped to target fields using the mapping document.

The mapping defines:

- Source field
- Target field
- Transformation rule

---

## 5. Data Transformation

Python and SQL are used to transform the cleaned data into migration-ready structures.

---

## 6. Validation

Validation checks ensure that:

- Required fields are populated
- IDs are unique
- Relationships are valid
- Dates are correctly formatted
- Duplicate records are identified
- Numeric values are valid

---

## 7. Migration Preparation

Only records that satisfy the required validation rules should proceed to the target migration process.

---

## 8. Post-Migration Validation

After loading into the target platform, record counts and key relationships should be compared between source and target datasets.
