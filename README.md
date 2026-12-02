# Declassified Intelligence Archive

A study collection of **officially declassified** records from intelligence agencies (CIA, FBI, NSA, MI5, MI6, GCHQ and others): where each agency publishes them, an index of 2,709 records from the 2025 JFK release, sample documents, and a script to download more.

> **Only public material.** Everything here was officially released by a government (FOIA reading rooms, national archives, agency history pages). Nothing classified, leaked or stolen is included or linked. US government records are in the public domain; UK records stay on The National Archives and agency sites (Crown copyright), so they are linked, not copied.

## What's inside

| Path | What it is |
|---|---|
| [`jfk-2025/index.csv`](jfk-2025/index.csv) | All **2,709** records from the National Archives' March 2025 JFK release: record number, agency, release date and the official PDF link. **1,493 CIA**, **382 FBI**, 242 House Select Committee on Assassinations, 70 Senate Church Committee, 522 other. |
| [`jfk-2025/samples/`](jfk-2025/samples) | 9 sample PDFs downloaded from archives.gov (8 CIA, 1 FBI) |
| [`scripts/download_jfk.py`](scripts/download_jfk.py) | Download more records by agency or record number |

```bash
python3 scripts/download_jfk.py --agency CIA --limit 20
python3 scripts/download_jfk.py --agency FBI --limit 5
```

The JFK record number tells you the source agency: **104-** = CIA, **124-** = FBI, **157-** = Senate Church Committee, **180-** = House Select Committee on Assassinations.

## Official declassified sources, by agency

### United States

| Agency | Where they publish declassified files |
|---|---|
| **CIA** | [CIA FOIA Electronic Reading Room](https://www.cia.gov/readingroom/) · [CREST 25-year program archive](https://www.cia.gov/readingroom/collection/crest-25-year-program-archive) (millions of pages: OSS field manuals, Cold War reports, Stargate, U-2) |
| **FBI** | [The FBI Vault](https://vault.fbi.gov/): released case files on famous people, events and investigations |
| **NSA** | [NSA Declassification & Transparency Initiatives](https://www.nsa.gov/Helpful-Links/NSA-FOIA/Declassification-Transparency-Initiatives/): Venona decrypts, Cold War cryptologic histories |
| **National Archives (NARA)** | [JFK Assassination Records](https://www.archives.gov/research/jfk) · [2025 release](https://www.archives.gov/research/jfk/release-2025) (source of this repo's index) |
| **Independent research** | [National Security Archive (George Washington University)](https://nsarchive.gwu.edu/): FOIA-obtained documents with expert briefing books |

### United Kingdom

| Agency | Where they publish |
|---|---|
| **MI5 (Security Service)** | [MI5 history](https://www.mi5.gov.uk/history) · [MI5 at The National Archives](https://www.mi5.gov.uk/history/mi5-at-the-national-archives): released MI5 files are catalogued at The National Archives in Kew (series KV) |
| **MI6 (Secret Intelligence Service)** | [SIS: our history](https://www.sis.gov.uk/about-us/our-history/). SIS does not release its operational files; its official history covers 1909 to 1949 |
| **GCHQ** | [Our origins and WWI](https://www.gchq.gov.uk/section/history/our-origins-and-wwi) · [Bletchley Park and WWII](https://www.gchq.gov.uk/section/history/bletchley-park-and-wwii) · [1950s onwards](https://www.gchq.gov.uk/section/history/1950s-onwards) |

## Sample documents in this repo

| File | Agency | Source |
|---|---|---|
| `104-10130-10026.pdf` | CIA | [archives.gov](https://www.archives.gov/files/research/jfk/releases/2025/0318/104-10130-10026.PDF) |
| `104-10130-10080.pdf` | CIA | [archives.gov](https://www.archives.gov/files/research/jfk/releases/2025/0318/104-10130-10080.PDF) |
| `104-10130-10085.pdf` | CIA | [archives.gov](https://www.archives.gov/files/research/jfk/releases/2025/0318/104-10130-10085.PDF) |
| `104-10146-10221.pdf` | CIA | National Archives JFK 2025 release |
| `104-10003-10041.pdf` | CIA | National Archives JFK 2025 release |
| `104-10004-10156.pdf` | CIA | National Archives JFK 2025 release |
| `104-10009-10021.pdf` | CIA | National Archives JFK 2025 release |
| `104-10012-10022.pdf` | CIA | National Archives JFK 2025 release |
| `124-10188-10185.pdf` | FBI | National Archives JFK 2025 release |

Exact links for every record are in [`jfk-2025/index.csv`](jfk-2025/index.csv).

## Why I made this

I'm studying cybersecurity and intelligence history. Declassified records show how agencies really collected, analysed and protected information: tradecraft, counter-intelligence and the security mistakes that led to leaks. This repo is my organised starting point for reading them.

## Author

**Ram Mukesh Yadav**, CSE @ NIT Srinagar · [Portfolio](https://urstrulyrammukesh.github.io) · [GitHub](https://github.com/urstrulyrammukesh)
