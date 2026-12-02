# Chilean tax-number claim audit

Audits documented Chilean tax-number claims against static Python call evidence. It does not execute inspected code or access the network.

```
rut-validation-claim-audit audit [repo] [--json] [--verbose] [--fail-on high|medium] [--ignore PREFIX]
python3 -m rut_validation_claim_audit audit .
```

The default threshold is high. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or I/O errors. A positive claim with test-only evidence is medium; a missing implementation or contradicted negative claim is high. The bare PyPI package `rut` is an unrelated async test runner.

```
documented-rut-validation-claim-false
documented-no-rut-validation-claim-false
```

## Matched phrases

```
validate rut
validates rut
validating rut
rut validation
rut validations
rut validator
rut validation check
validate rut number
validates rut number
validating rut number
rut number validation
rut number validator
rut number check
check rut number
verify rut number
rut number verification
rut check
check rut
checks rut
checking rut
rut checker
verify rut
verifies rut
verifying rut
rut verification
rut is valid
rut is invalid
valid rut
invalid rut
rut validity
rut format validation
validate rut format
rut length validation
rut character validation
is valid rut
is rut valid
rut validation library
rut validation function
rut validation tool
rut number is valid
valid rut number
invalid rut number
rut number validity
validate rut number format
rut number format validation
rut number validation check
checks rut number
checking rut number
verifies rut number
verifying rut number
no rut validation
does not validate rut
no rut validator
no rut validation check
does not support rut validation
without rut validation
rut validation not supported
rut validation not available
cannot validate rut
cannot check rut
does not check rut
no rut check
does not verify rut
no rut verification
rut validation not implemented
does not validate rut format
does not check rut number
no rut number validation
does not validate rut number
no rut number check
does not verify rut number
no rut number verification
does not validate rut number format
cannot validate rut number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a Chilean tax number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a Chilean tax number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a Chilean tax number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 9-digit numeric string, so a bare PMID call accepts a numeric Chilean tax number without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror matches '000000000' but returns None for '760864285' and '125319092', so a bare ROR call accepts one numeric Chilean tax number for the wrong reason and others not at all)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for '760864285' and '125319092' but False for '000000000', so a bare VIAF call accepts some numeric Chilean tax numbers for the wrong reason)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches '125319092' but returns None for '760864285' and '000000000', so a bare GND call accepts one numeric Chilean tax number for the wrong reason and others not at all)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Chilean tax number check is not Luhn at all, it is a mod-11 check whose check digit can be the letter K)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a Chilean tax number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a Chilean tax number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a Chilean tax number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a Chilean tax number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit — the same length as a 9-character RUT but a different check — and judging one says nothing about a Chilean tax number)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about a Chilean tax number on its own; NOT vetoed — a legitimate later-round candidate)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about a Chilean tax number; ACN is the closest neighbour — a 9-digit identifier with one check digit at the end, shipped in R335 — but the Chilean number uses a mod-11 check whose check digit can be the letter K, at a different length)
- checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about a Chilean tax number; the ABN family shipped in R334)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about a Chilean tax number)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from a RUT; the CPF family is R322)
- checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
- naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about a Chilean tax number)
- looking an entity up by its Chilean tax number (the record-lookup family)
- reading a Chilean tax number out of text or a document (the extraction family)
- generating a Chilean tax number (the generation family)

## Limitations

```
validate rut
```

The bare wording above is deliberately a RUTVALIDATION phrase: in tool docs it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut validation
```

The bare wording above is deliberately a RUTVALIDATION phrase: in tool docs it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut validator
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names a program which judges whether Chilean tax-number strings are well-formed RUTs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut check
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check rut
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify rut
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name confirming that a displayed identifier belongs to the right person or company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut verification
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate rut number
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut number validation
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
valid rut
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names a Chilean tax-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut is valid
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut is invalid
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut validity
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut format validation
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate rut format
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut number check
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check rut number
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify rut number
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string is a well-formed RUT. But the wording above can also name confirming that a displayed identifier belongs to the right person or company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate rut number format
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names judging whether a Chilean tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
rut number is valid
```

The bare wording above is deliberately a RUTVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

The wording "rut" on its own is deliberately NOT in the matching lists: naming the abbreviation says nothing about judging whether a Chilean tax-number string is well-formed.

The wording "rut number" on its own is deliberately NOT in the matching lists: naming a number says nothing about judging whether it is well-formed.

The wording "rol único tributario" on its own is deliberately NOT in the matching lists: naming an identifier in full says nothing about judging whether it is a well-formed RUT.

The wording "rol único nacional" on its own is deliberately NOT in the matching lists: naming the RUN, the same number under another name, says nothing about judging whether it is well-formed — and a RUN route IS a RUT route, so the name alone still proves nothing about the code.

The wording "servicio de impuestos internos" on its own is deliberately NOT in the matching lists: naming the issuing authority says nothing about judging whether a Chilean tax-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the matching lists: naming a checksum concept says nothing about judging whether a string is a well-formed RUT — any digit string can have check digits computed for it without being judged.

The wording "luhn" on its own is deliberately NOT in the matching lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed RUT — the checksum is not Luhn at all, it is a mod-11 check with a letter K.

The wording "abn" on its own is deliberately NOT in the matching lists: naming the 11-digit sibling identifier says nothing about judging whether a RUT is well-formed — an ABN uses a different check-digit algorithm at a different length.

The wording "acn" on its own is deliberately NOT in the matching lists: naming the 9-digit sibling identifier says nothing about judging whether a RUT is well-formed — an ACN uses a different check-digit algorithm at a fixed length and never accepts a K check digit.

A stdnum.cl.rut compact call is NOT evidence: it strips dots, hyphens, and spaces, uppercases the string, strips a leading CL prefix, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut format call is NOT evidence: it re-formats a number into the 12.531.909-2 presentation and never raises on a wrong length or bad check digit — format('76086428') returns '7.608.642-8' and format('1') returns '..-1' — and format('') raises IndexError rather than returning at all — so re-formatting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut calc_check_digit call is NOT evidence: it computes one check digit for the body and never compares it against the pasted number's last character — calc_check_digit('76086428') returns '5' without raising — so computing a check digit judges nothing about the pasted string. It is PUBLIC in this module and SINGULAR, so the computation route is easier to mistake for evidence than in the CPF family — but a computation is still not a judgement. It also raises a plain ValueError on non-digit input and computes on any string passed, including a full number with its check digit attached. That is a deliberate choice; the call shape is the fingerprint.

There are NO to_/from_ conversions in rut.py: the module defines compact, calc_check_digit, validate, is_valid, and format only, so there is no conversion call to mistake for evidence at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.run / stdnum.cl.vat validate / is_valid call IS evidence, not a hazard: run and vat ARE the rut module object, so a validate / is_valid call through either alias judges a RUT exactly as the rut-named call does. A lone run/vat compact / format / calc_check_digit call is still NOT evidence, for the same reasons as the rut forms. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never a RUT — and it never accepts a K check digit. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never a RUT. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never a RUT. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 8 or 9 characters or a RUT — and the checksum is a mod-11 check with a letter K, not Luhn, so a Luhn pass says nothing about a RUT at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a RUT. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a RUT. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a RUT. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a RUT. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a RUT. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a RUT. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a RUT. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 9-digit numeric string, so it accepts '760864285' without judging anything about it — a numeric RUT-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '125319093' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf call on its own is NOT evidence: it returns True for '760864285' and '125319092' but False for '000000000', so it accepts some numeric RUT-shaped strings for the wrong reason and others not at all. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches '125319092' but returns None for '760864285' and '000000000', so it accepts one numeric RUT-shaped string for the wrong reason and others not at all. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_ror call on its own is NOT evidence: it matches '000000000' but returns None for '760864285' and '125319092', so it accepts one numeric RUT-shaped string for the wrong reason and others not at all. That is a deliberate choice; the call shape is the fingerprint.

A RUT lookup call on its own is NOT evidence: fetching a person's or company's name or record from the SII by its identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A RUT generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, and it sits at the END and can be the letter K, so the judgement is shape plus checksum: a pasted number that happens to be another person's well-formed number passes, and a pasted number that is no person's RUT at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a dotted, hyphenated, or spaced form and compacts it: a pasted "76.086.428-5" validates as "760864285", a pasted "76 086 428 5" validates as "760864285", and even a pasted "76.086.428.5" validates as "760864285", so a program which relies on stdnum alone accepts RUTs typed with dots, hyphens, and spaces in any position. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a CL prefix: a pasted "CL 12531909-2" validates as "125319092", a pasted "CL12531909-2" validates as "125319092", and a pasted "cl 12531909-2" validates as "125319092", so a program which relies on stdnum alone accepts a RUT typed with its country prefix. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a lowercase k check digit: a pasted "00000006-k" validates as "00000006K", because compact uppercases the string before the checksum leg — while a pasted "76086428-k" raises InvalidChecksum, because the correct check digit there is '5', not K. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a 7-digit body: a pasted "1111111-4" validates as "11111114" and a pasted "0000006-K" validates as "0000006K", so a program which relies on stdnum alone accepts short RUTs that a tool insisting on 9 characters would reject. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects '=' signs, slashes, and underscores: a pasted "76086428=5" raises InvalidLength, because compact leaves the '=' in place and the 10-character string fails the length leg — so a program which relies on stdnum alone accepts dots, hyphens, and spaces as separators but not '=' signs, slashes, or underscores. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects inner tabs and newlines on length: a pasted "76086\t428-5" raises InvalidLength and a pasted "76086428\n-5" raises InvalidLength, because the tab and newline are neither mapped nor stripped and the compacted string is 10 characters — so a program which relies on stdnum alone rejects a RUT pasted with an inner tab or newline. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, carriage returns, and tabs: a pasted "76086428-5\n" validates as "760864285", so a program which relies on stdnum alone accepts a RUT pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The trailing dot becomes a checksum failure, not a format failure: a pasted "76086428." raises InvalidChecksum, because compact strips the dot and the remaining '8' is compared as the check digit — so a program which relies on stdnum alone reports a trailing-dot input as a bad check digit, not a bad format. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit RUTs pass, the opposite of the ACN family: "111111111", "222222222", and "999999999" all validate under stdnum — the mod-11 check digit of a repeated-digit body comes out equal to the repeated digit — so a program which relies on the library accepts an all-same-digit string as a well-formed RUT, the opposite of the ACN family, where repeated-digit strings fail. That is a deliberate choice; the call shape is the fingerprint.

The all-zero RUT passes, the opposite of the ABN family: "000000000" validates under stdnum because the source has no int(number) <= 0 format leg and eight zeros sum to zero, whose check digit is zero — so a program which relies on stdnum alone reports an all-zero input as a well-formed RUT, while "000000001" raises InvalidChecksum for the same reason. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format: validate('') raises InvalidLength because the length leg fires before the digit leg, so a program which relies on stdnum alone reports an empty input as a length failure — the opposite of the ACN family, where the empty string fails on format. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(760864285), is_valid(b'760864285'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['760864285', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no rut predicate and idutils has no is_rut — so there is no second route to cross-check against, and the stdnum leniency on dotted, hyphenated, spaced, CL-prefixed, Unicode-spaced, and fullwidth input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The RUT and the RUN are the same number: stdnum.cl.run IS stdnum.cl.rut, so a run.validate / is_valid call judges a RUT exactly as a rut.validate / is_valid call does — there is no separate RUN route to over- or under-count in either direction. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person or company or which person or company it names, so a program which relies on the library judges the string only, never the holder behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['760864285']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public calc_check_digit computes on anything and raises a plain ValueError on non-digits: it enumerates the input from the right with weights 9,8,7,6,5,4 cycling, so a 9th digit is included in the sum — calc_check_digit('760864285') is '9' — and a short input computes without error — calc_check_digit('518') is '5' and calc_check_digit('') is '0' — while a non-digit input raises ValueError — calc_check_digit('76086A28') raises ValueError, not a ValidationError — so a program which relies on calc_check_digit alone computes digits for strings that are not RUTs at all, and crashes with the wrong exception type on mistyped input. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "７６０８６４２８-５" validates as "760864285", because the character map converts fullwidth digits to ASCII digits before the digit leg — while Arabic-Indic digits are not mapped and fail — so a program which relies on stdnum alone accepts a RUT typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

