---
layout: home
hero:
  name: MS43 Wiki
  text: The M54 engine ECU, documented
  tagline: Memory map, checksums, map catalogue, XDF coverage, DS2 protocol and flashing for the Siemens MS43 DME (BMW E46 / E39 / E53 / E85 with the M54).
  actions:
    - theme: brand
      text: Binary layout
      link: /layout/memory-map
    - theme: alt
      text: XDF coverage
      link: /research/coverage
    - theme: alt
      text: Download XDF
      link: /tuning/xdf
features:
  - title: Memory map
    details: Boot, program, calibration and adaptation regions of the 512 KB flash, ECU-bus vs file addresses, ident fields.
    link: /layout/memory-map
  - title: Checksums
    details: Every checksum the boot and program verify, with a verify/fix tool.
    link: /layout/checksums
  - title: Map catalogue
    details: Every table, curve and constant in the community 430069 XDF, grouped by category.
    link: /maps/
  - title: XDF coverage
    details: The program disassembled with a purpose-built C166 disassembler and checked against the XDF. What's used but not defined, and what's defined but never read.
    link: /research/coverage
  - title: DS2 and fault codes
    details: Job table, status blocks and fault codes from the production SGBD.
    link: /communication/ds2
  - title: Read / write with nfsx
    details: Dump and flash an MS43 over K-line from the command line or in the browser at nfsx.bimmerz.app.
    link: /tools/nfsx
---

::: warning Work in progress
Everything here is tagged **[verified]** or **[inferred]**; treat inferred items as hypotheses. Flashing a modified image is at your own risk.
:::

## Built on the work of

- **The [MS4x community](https://www.ms4x.net)** (MS4x Dev Team): the 430069 / 430064 XDFs and the Community Patchlist, redistributed on the [XDF page](/tuning/xdf) with credit.
