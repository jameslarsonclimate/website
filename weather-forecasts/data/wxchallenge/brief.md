# WxChallenge forecast brief: Cleveland, OH (KCLE)

- Station: **KCLE**
- Target day: **2026-12-02**, scored over 2026-12-02T06Z to 2026-12-03T06Z (UTC, 06Z to 06Z)
- Submission deadline: 2026-12-02T00Z (forecasts for a day are due at 00Z that day)
- Generated: 2026-12-01T23:12:08+00:00 (refreshed several times an hour while the forecast job runs)
- Units: temperature °F, wind kt (max sustained), precipitation inches (liquid)

## How to use this brief (for AI assistants)

1. Look at all model forecasts for the target day, then the **CONSENSUS** row.
2. Check the track-record table. A model with a large, consistent bias (|bias| close to its MAE) is reliably off in that direction. The consensus tries to remove some of that bias.
3. For precip, enter roughly the ensemble **median**, not the mean: errors are charged per 0.01" and most heavily near zero. When the calibrated chances (NBM, NBM QMD, MOS) are low, 0.00 is often the best entry.
4. Use "Today so far" (the day currently in progress, not the target day) to see which models are handling the current pattern; persistent errors there often carry into the target day. "Newest runs vs obs so far today" does the same for the runs out since the deadline (e.g. the latest HRRR): check whether they have today right before leaning on their changes for the target day.
5. Think about what might be missing from the data or what would be helpful to know. Start with the cloud and dewpoint sections (too clear at night -> low too cold; too moist -> low too warm). If anything of note, suggest what to look for on the GOES or model spatial maps to nudge the forecast one way or another.
6. Read the latest AFD for the forecaster's view of the pattern.
7. Give whole °F for high/low, whole kt for wind, and precip to 0.01". State your reasoning, especially for any departure from the consensus.

## Scoring (error points; lower is better)

- High and low temperature: 1 point per °F of error.
- Max sustained wind: 0.5 point per kt of error.
- Precipitation: per 0.01" between forecast and observed: 0.4 pt for amounts 0.00 to 0.10", 0.3 for 0.11 to 0.25", 0.2 for 0.26 to 0.50", 0.1 above 0.50". A trace counts as 0.00.
- Forecasts are rounded as submitted (whole °F and kt, 0.01") before scoring.

## Guidance for the target day

Run = day/hour (UTC) of the model initialization.

| Model | Run | High °F | Low °F | Wind kt | Precip in |
| --- | --- | --: | --: | --: | --: |
| HRRR | 01/18Z | 49.4 | 32.4 | 7.4 | 0.00 |
| RRFS | 01/18Z | 49.2 | 32.2 | 8.5 | 0.00 |
| IFS | 01/12Z | 51.7 | 35.9 | 8.2 | 0.00 |
| IFS_HRES | 01/12Z | 51.6 | 31.6 | 8.0 | 0.00 |
| GFS | 01/18Z | 51.3 | 38.1 | 10.2 | 0.00 |
| GFS_MOS | 01/18Z | 53.0 | 34.0 | 9.0 | 0.00 |
| NBM | 01/22Z | 52.0 | 29.0 | 8.0 | 0.00 |
| USL | 01/22Z | 53.0 | 31.0 | 14.0 | 0.00 |
| ENS | 01/06Z | 50.8 | 31.0 | 8.1 | -0.00 |
| GEFS | 01/12Z | 49.4 | 36.4 | 10.2 | 0.00 |
| HRRRCAST (precip only) | 01/06Z | — | — | — | 0.00 |
| REFS (precip only) | 01/18Z | — | — | — | 0.00 |
| NBM_QMD (precip only) | 01/12Z | — | — | — | 0.00 |
| **CONSENSUS** |  | **51.8** | **31.1** | **11.6** | **0.00** |

Notes:
- GFS_MOS: MOS Q06 categories [0, 0, 0, 0] -> midpoints
- NBM: NBS Q06 amounts
- ENS: ensemble mean of 51 members
- GEFS: ensemble mean of 31 members; not in the consensus
- HRRRCAST: median of 18 members
- REFS: median of 14 members

GEFS is shown and scored but not used in the consensus. IFS_HRES (the IFS run at its native 9 km, hourly; IFS is the same run on the 0.25 deg open-data grid) and IFS are the same model: for each variable only the one with the lower MAE is a consensus member. Precip-only ensembles (REFS, HRRRCAST) and NBM QMD are not in the consensus either; they inform the precip choice.

## Consensus method

- High, Wind: bias-corrected (n_eff/(n_eff+3) of each model's decay-weighted mean error), 1/(MAE+0.5) weighted.
- Low: bias-corrected (n_eff/(n_eff+1) of each model's decay-weighted mean error), 1/(MAE+0.5)^2 weighted.
- Precip: not bias-corrected, 1/(MAE+0.01) weighted.
- Precip is weighted but not bias-corrected.

- High °F weights: RRFS 0.14, HRRR 0.13, NBM 0.13, IFS_HRES 0.13, USL 0.13, GFS 0.12, GFS_MOS 0.11, ENS 0.10 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Low °F weights: RRFS 0.19, IFS_HRES 0.17, HRRR 0.16, GFS_MOS 0.13, USL 0.13, NBM 0.13, ENS 0.05, GFS 0.04 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Wind kt weights: GFS 0.20, IFS 0.15, ENS 0.15, GFS_MOS 0.11, USL 0.11, HRRR 0.10, NBM 0.10, RRFS 0.09 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Precip in weights: NBM 0.16, IFS_HRES 0.14, ENS 0.12, GFS 0.12, USL 0.12, GFS_MOS 0.12, RRFS 0.11, HRRR 0.10 (no track record yet: USL) (using parent's track record: ENS from IFS)

## Ensemble spread (target day)

| Ensemble | Members | Variable | p10 | p25 | Median | p75 | p90 | Mean |
| --- | --- | --- | --: | --: | --: | --: | --: | --: |
| ENS | 51 | High °F | 50.3 | 50.5 | 50.9 | 51.1 | 51.3 | 50.8 |
| ENS | 51 | Low °F | 30.1 | 30.5 | 31.0 | 31.4 | 32.1 | 31.0 |
| ENS | 51 | Wind kt | 7.0 | 7.3 | 7.9 | 8.7 | 9.3 | 8.1 |
| ENS | 51 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 |
| GEFS | 31 | High °F | 48.9 | 49.1 | 49.4 | 49.7 | 49.9 | 49.4 |
| GEFS | 31 | Low °F | 35.8 | 36.1 | 36.4 | 36.7 | 37.0 | 36.4 |
| GEFS | 31 | Wind kt | 9.3 | 9.8 | 10.3 | 10.6 | 10.8 | 10.2 |
| GEFS | 31 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| HRRRCAST | 18 | Precip in | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 0.00 |
| REFS | 14 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Share of members reaching each 24-h precip amount:

| Ensemble | ≥0.01" | ≥0.10" | ≥0.25" | ≥0.50" |
| --- | --: | --: | --: | --: |
| ENS | 0% | 0% | 0% | 0% |
| GEFS | 0% | 0% | 0% | 0% |
| HRRRCAST | 6% | 0% | 0% | 0% |
| REFS | 0% | 0% | 0% | 0% |

NBM QMD calibrated 24-h precip percentiles: p10 0.00", p25 0.00", p50 0.00", p75 0.00", p90 0.00"

## Chance of measurable precip (≥0.01") on the target day

6-hour blocks in UTC. Brier 6h = this period's Brier score of the 6-hour chances (lower is better; number of blocks verified in brackets).

| Source | Basis | 06-12 | 12-18 | 18-00 | 00-06 | 24 h | Brier 6h (n) |
| --- | --- | --: | --: | --: | --: | --: | --: |
| GFS_MOS | GFS MOS P06 | 0% | 0% | 1% | 2% | 2% to 3% | — |
| NBM | NBS P06 | 1% | 1% | 1% | 1% | 1% to 4% | — |
| ENS | member fraction | 0% | 0% | 0% | 0% | 0% | — |
| GEFS | member fraction | 0% | 0% | 0% | 0% | 0% | — |
| HRRRCAST | member fraction | — | — | — | — | 6% | — |
| REFS | member fraction | — | — | — | — | 0% | — |
| NBM_QMD | NBM QMD | 0% | 0% | 0% | 0% | 0% | — |

## Hourly guidance through the target day

Each model's values at each valid time (UTC; local time alongside). HRRR, RRFS, IFS_HRES, USL and the ensembles are hourly, IFS, GFS, GFS_MOS and NBM 3-hourly; ENS and GEFS are ensemble means. Blank = no value at that hour. Hourly temperatures can miss the true high/low between output times; the guidance table's daily values (which also use interval max/min fields where available) are what get scored.

Dewpoint and relative humidity (context, not scored): the models' 2 m dewpoint (GFS_MOS, NBM and USL from their own guidance; ENS and GEFS the mean of their members). Moist air (a high dewpoint) slows the overnight cooling, and the low rarely falls far below the evening dewpoint on a calm night; RH near 100% means fog or low cloud is possible.

Cloud cover (context, not scored): total cloud cover from each model's own output; GFS_MOS gives categories (clear 0, few 19, scattered 44, broken 75, overcast 100) and the ensembles the mean of their members. * = averaged over the preceding interval rather than instantaneous. Clouds overnight hold the low up; clouds by day hold the high down.

Temperature (°F):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-02 06Z | Wed 01:00 | 33.7 | 33.4 | 38.3 | 33.8 | 40.0 | 38.0 | 32.0 | 33.0 | 33.9 | 38.6 |
| 12-02 07Z | Wed 02:00 | 32.9 | 33.0 |  | 33.0 |  |  |  | 33.0 | 33.2 | 38.1 |
| 12-02 08Z | Wed 03:00 | 32.5 | 32.6 |  | 32.5 |  |  |  | 32.0 | 32.6 | 37.7 |
| 12-02 09Z | Wed 04:00 | 32.4 | 32.3 | 36.9 | 31.9 | 38.9 | 37.0 | 30.0 | 32.0 | 32.1 | 37.2 |
| 12-02 10Z | Wed 05:00 | 32.4 | 32.3 |  | 31.7 |  |  |  | 31.0 | 31.5 | 36.8 |
| 12-02 11Z | Wed 06:00 | 32.4 | 32.5 |  | 31.6 |  |  |  | 31.0 | 31.0 | 36.4 |
| 12-02 12Z | Wed 07:00 | 32.5 | 32.7 | 35.9 | 31.6 | 38.2 | 37.0 | 30.0 | 31.0 | 31.6 | 36.5 |
| 12-02 13Z | Wed 08:00 | 32.5 | 33.0 |  | 32.3 |  |  |  | 32.0 | 34.0 | 37.1 |
| 12-02 14Z | Wed 09:00 | 36.1 | 36.8 |  | 35.8 |  |  |  | 34.0 | 37.6 | 38.2 |
| 12-02 15Z | Wed 10:00 | 40.1 | 40.5 | 41.1 | 40.6 | 41.4 | 44.0 | 40.0 | 39.0 | 41.0 | 39.8 |
| 12-02 16Z | Wed 11:00 | 43.5 | 43.3 |  | 45.1 |  |  |  | 44.0 | 44.4 | 42.2 |
| 12-02 17Z | Wed 12:00 | 46.4 | 45.9 |  | 48.2 |  |  |  | 48.0 | 47.6 | 45.1 |
| 12-02 18Z | Wed 13:00 | 48.3 | 47.8 | 48.8 | 50.2 | 49.0 | 50.0 | 50.0 | 50.0 | 49.9 | 47.4 |
| 12-02 19Z | Wed 14:00 | 49.3 | 48.8 |  | 51.4 |  |  |  | 52.0 | 50.8 | 48.7 |
| 12-02 20Z | Wed 15:00 | 49.4 | 49.2 |  | 51.6 |  |  |  | 52.0 | 50.7 | 49.3 |
| 12-02 21Z | Wed 16:00 | 47.8 | 48.0 | 51.5 | 50.5 | 50.8 | 53.0 | 51.0 | 51.0 | 49.8 | 49.3 |
| 12-02 22Z | Wed 17:00 | 44.6 | 44.7 |  | 46.0 |  |  |  | 47.0 | 47.7 | 48.5 |
| 12-02 23Z | Wed 18:00 | 43.3 | 42.6 |  | 44.1 |  |  |  | 46.0 | 44.8 | 47.1 |
| 12-03 00Z | Wed 19:00 | 42.9 | 41.9 | 46.9 | 43.8 | 47.7 | 48.0 | 43.0 | 43.0 | 42.7 | 46.1 |
| 12-03 01Z | Wed 20:00 | 42.7 | 41.9 |  | 43.8 |  |  |  | 43.0 | 42.0 | 45.7 |
| 12-03 02Z | Wed 21:00 | 42.5 | 42.1 |  | 43.4 |  |  |  | 43.0 | 42.2 | 45.6 |
| 12-03 03Z | Wed 22:00 | 42.3 | 42.3 | 46.1 | 43.4 | 46.7 | 47.0 | 41.0 | 43.0 | 42.2 | 45.6 |
| 12-03 04Z | Wed 23:00 | 42.0 | 42.2 |  | 43.3 |  |  |  | 43.0 | 42.1 | 45.5 |
| 12-03 05Z | Thu 00:00 | 41.7 | 42.8 |  | 42.9 |  |  |  | 43.0 | 42.0 | 45.4 |
| 12-03 06Z | Thu 01:00 | 41.5 | 43.2 | 46.0 | 42.9 | 46.2 | 45.0 | 41.0 | 43.0 | 41.9 | 45.3 |

Dewpoint (°F):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-02 06Z | Wed 01:00 | 32.3 | 32.2 | 34.0 | 31.2 | 31.3 | 30.0 | 28.0 | 29.0 | 31.0 | 30.8 |
| 12-02 07Z | Wed 02:00 | 31.7 | 32.0 |  | 30.5 |  |  |  | 28.0 | 30.5 | 30.8 |
| 12-02 08Z | Wed 03:00 | 31.4 | 31.8 |  | 29.9 |  |  |  | 28.0 | 30.1 | 30.9 |
| 12-02 09Z | Wed 04:00 | 31.4 | 31.8 | 33.1 | 29.6 | 31.7 | 30.0 | 27.0 | 28.0 | 29.7 | 31.0 |
| 12-02 10Z | Wed 05:00 | 31.4 | 31.9 |  | 29.5 |  |  |  | 28.0 | 29.2 | 31.1 |
| 12-02 11Z | Wed 06:00 | 31.5 | 32.1 |  | 29.2 |  |  |  | 27.0 | 28.9 | 31.2 |
| 12-02 12Z | Wed 07:00 | 31.5 | 32.3 | 32.6 | 29.3 | 31.5 | 30.0 | 28.0 | 27.0 | 29.1 | 31.4 |
| 12-02 13Z | Wed 08:00 | 31.6 | 32.6 |  | 29.5 |  |  |  | 28.0 | 30.3 | 31.7 |
| 12-02 14Z | Wed 09:00 | 33.8 | 34.8 |  | 31.4 |  |  |  | 30.0 | 32.1 | 32.1 |
| 12-02 15Z | Wed 10:00 | 36.3 | 36.9 | 34.7 | 34.1 | 31.9 | 33.0 | 33.0 | 32.0 | 33.6 | 32.6 |
| 12-02 16Z | Wed 11:00 | 38.6 | 38.9 |  | 35.3 |  |  |  | 33.0 | 35.0 | 33.3 |
| 12-02 17Z | Wed 12:00 | 40.0 | 40.4 |  | 37.0 |  |  |  | 35.0 | 36.3 | 34.1 |
| 12-02 18Z | Wed 13:00 | 40.3 | 40.9 | 38.3 | 38.0 | 34.7 | 34.0 | 37.0 | 36.0 | 37.3 | 34.8 |
| 12-02 19Z | Wed 14:00 | 40.3 | 41.7 |  | 38.1 |  |  |  | 37.0 | 38.0 | 35.9 |
| 12-02 20Z | Wed 15:00 | 41.5 | 42.3 |  | 38.5 |  |  |  | 38.0 | 38.5 | 37.2 |
| 12-02 21Z | Wed 16:00 | 43.4 | 42.9 | 41.2 | 39.7 | 37.6 | 35.0 | 39.0 | 38.0 | 38.8 | 38.3 |
| 12-02 22Z | Wed 17:00 | 42.9 | 42.6 |  | 39.2 |  |  |  | 38.0 | 38.7 | 38.9 |
| 12-02 23Z | Wed 18:00 | 42.1 | 41.4 |  | 38.7 |  |  |  | 37.0 | 38.2 | 39.1 |
| 12-03 00Z | Wed 19:00 | 41.8 | 41.4 | 40.2 | 38.6 | 38.4 | 36.0 | 37.0 | 37.0 | 37.7 | 39.3 |
| 12-03 01Z | Wed 20:00 | 41.6 | 41.6 |  | 38.8 |  |  |  | 37.0 | 37.7 | 39.5 |
| 12-03 02Z | Wed 21:00 | 41.6 | 41.7 |  | 38.9 |  |  |  | 37.0 | 38.0 | 39.7 |
| 12-03 03Z | Wed 22:00 | 41.3 | 42.0 | 41.3 | 39.1 | 39.0 | 36.0 | 37.0 | 37.0 | 38.2 | 39.8 |
| 12-03 04Z | Wed 23:00 | 40.9 | 42.0 |  | 39.1 |  |  |  | 37.0 | 38.3 | 40.0 |
| 12-03 05Z | Thu 00:00 | 40.6 | 42.7 |  | 39.1 |  |  |  | 37.0 | 38.4 | 40.0 |
| 12-03 06Z | Thu 01:00 | 40.4 | 42.5 | 41.3 | 39.2 | 39.4 | 36.0 | 37.0 | 37.0 | 38.4 | 40.0 |

Relative humidity (%), from each model's temperature and dewpoint (ensembles: the mean of their members' RH):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-02 06Z | Wed 01:00 | 95 | 95 | 84 | 90 | 71 | 73 | 85 | 85 | 89 | 73 |
| 12-02 07Z | Wed 02:00 | 95 | 96 |  | 90 |  |  |  | 82 | 90 | 75 |
| 12-02 08Z | Wed 03:00 | 96 | 97 |  | 90 |  |  |  | 85 | 90 | 76 |
| 12-02 09Z | Wed 04:00 | 96 | 98 | 86 | 91 | 75 | 76 | 88 | 85 | 91 | 78 |
| 12-02 10Z | Wed 05:00 | 96 | 98 |  | 91 |  |  |  | 88 | 91 | 80 |
| 12-02 11Z | Wed 06:00 | 96 | 98 |  | 91 |  |  |  | 85 | 92 | 81 |
| 12-02 12Z | Wed 07:00 | 96 | 98 | 88 | 91 | 77 | 76 | 92 | 85 | 90 | 82 |
| 12-02 13Z | Wed 08:00 | 96 | 98 |  | 89 |  |  |  | 85 | 86 | 81 |
| 12-02 14Z | Wed 09:00 | 91 | 92 |  | 84 |  |  |  | 85 | 80 | 78 |
| 12-02 15Z | Wed 10:00 | 86 | 87 | 78 | 77 | 69 | 65 | 76 | 76 | 75 | 75 |
| 12-02 16Z | Wed 11:00 | 83 | 84 |  | 68 |  |  |  | 65 | 70 | 71 |
| 12-02 17Z | Wed 12:00 | 78 | 81 |  | 65 |  |  |  | 61 | 65 | 65 |
| 12-02 18Z | Wed 13:00 | 74 | 77 | 67 | 63 | 58 | 54 | 61 | 58 | 62 | 62 |
| 12-02 19Z | Wed 14:00 | 71 | 76 |  | 60 |  |  |  | 56 | 61 | 61 |
| 12-02 20Z | Wed 15:00 | 74 | 77 |  | 61 |  |  |  | 59 | 63 | 63 |
| 12-02 21Z | Wed 16:00 | 85 | 82 | 68 | 66 | 60 | 50 | 63 | 61 | 66 | 66 |
| 12-02 22Z | Wed 17:00 | 94 | 92 |  | 77 |  |  |  | 71 | 71 | 69 |
| 12-02 23Z | Wed 18:00 | 95 | 95 |  | 81 |  |  |  | 71 | 77 | 74 |
| 12-03 00Z | Wed 19:00 | 96 | 98 | 77 | 82 | 70 | 63 | 79 | 79 | 83 | 77 |
| 12-03 01Z | Wed 20:00 | 96 | 99 |  | 82 |  |  |  | 79 | 85 | 79 |
| 12-03 02Z | Wed 21:00 | 97 | 98 |  | 84 |  |  |  | 79 | 85 | 80 |
| 12-03 03Z | Wed 22:00 | 96 | 99 | 83 | 85 | 74 | 65 | 86 | 79 | 86 | 80 |
| 12-03 04Z | Wed 23:00 | 96 | 99 |  | 85 |  |  |  | 79 | 86 | 81 |
| 12-03 05Z | Thu 00:00 | 96 | 100 |  | 86 |  |  |  | 79 | 87 | 81 |
| 12-03 06Z | Thu 01:00 | 96 | 97 | 84 | 87 | 77 | 71 | 86 | 79 | 88 | 82 |

Wind speed (kt) at the hour:

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-02 06Z | Wed 01:00 | 4.5 | 3.6 | 5.8 | 5.5 | 6.6 | 5.0 | 5.0 | 6.0 | 5.4 | 6.0 |
| 12-02 07Z | Wed 02:00 | 4.4 | 4.1 |  | 5.1 |  |  |  | 6.0 | 5.4 | 6.0 |
| 12-02 08Z | Wed 03:00 | 4.3 | 3.7 |  | 5.3 |  |  |  | 6.0 | 5.3 | 5.9 |
| 12-02 09Z | Wed 04:00 | 4.1 | 3.4 | 6.2 | 5.6 | 6.5 | 4.0 | 5.0 | 6.0 | 5.2 | 5.9 |
| 12-02 10Z | Wed 05:00 | 4.0 | 3.5 |  | 5.7 |  |  |  | 6.0 | 5.4 | 6.0 |
| 12-02 11Z | Wed 06:00 | 4.6 | 3.8 |  | 5.8 |  |  |  | 6.0 | 5.5 | 6.3 |
| 12-02 12Z | Wed 07:00 | 5.0 | 4.2 | 6.9 | 6.2 | 6.8 | 5.0 | 6.0 | 6.0 | 5.6 | 6.6 |
| 12-02 13Z | Wed 08:00 | 5.0 | 4.7 |  | 6.3 |  |  |  | 6.0 | 5.5 | 6.9 |
| 12-02 14Z | Wed 09:00 | 4.9 | 4.8 |  | 6.5 |  |  |  | 6.0 | 5.2 | 7.1 |
| 12-02 15Z | Wed 10:00 | 6.4 | 4.8 | 6.3 | 5.2 | 6.4 | 7.0 | 6.0 | 7.0 | 5.1 | 7.2 |
| 12-02 16Z | Wed 11:00 | 6.5 | 5.8 |  | 5.2 |  |  |  | 7.0 | 5.2 | 7.2 |
| 12-02 17Z | Wed 12:00 | 6.8 | 6.5 |  | 5.1 |  |  |  | 7.0 | 5.7 | 7.3 |
| 12-02 18Z | Wed 13:00 | 6.9 | 7.3 | 4.0 | 5.0 | 7.4 | 9.0 | 7.0 | 7.0 | 6.0 | 7.2 |
| 12-02 19Z | Wed 14:00 | 6.9 | 7.2 |  | 5.9 |  |  |  | 7.0 | 5.6 | 6.8 |
| 12-02 20Z | Wed 15:00 | 7.1 | 6.2 |  | 6.1 |  |  |  | 7.0 | 5.0 | 6.2 |
| 12-02 21Z | Wed 16:00 | 6.6 | 5.2 | 4.2 | 4.3 | 6.7 | 8.0 | 7.0 | 7.0 | 4.7 | 6.0 |
| 12-02 22Z | Wed 17:00 | 4.8 | 4.1 |  | 4.5 |  |  |  | 7.0 | 5.1 | 6.5 |
| 12-02 23Z | Wed 18:00 | 5.6 | 4.2 |  | 5.7 |  |  |  | 7.0 | 5.8 | 7.4 |
| 12-03 00Z | Wed 19:00 | 6.3 | 5.3 | 7.4 | 7.1 | 8.7 | 7.0 | 7.0 | 7.0 | 6.5 | 8.2 |
| 12-03 01Z | Wed 20:00 | 7.0 | 5.3 |  | 7.4 |  |  |  | 7.0 | 7.0 | 8.8 |
| 12-03 02Z | Wed 21:00 | 7.4 | 6.4 |  | 7.6 |  |  |  | 8.0 | 7.5 | 9.3 |
| 12-03 03Z | Wed 22:00 | 7.2 | 6.7 | 8.2 | 7.9 | 10.2 | 7.0 | 8.0 | 8.0 | 7.8 | 9.7 |
| 12-03 04Z | Wed 23:00 | 7.0 | 6.9 |  | 8.0 |  |  |  | 8.0 | 8.0 | 10.0 |
| 12-03 05Z | Thu 00:00 | 7.0 | 8.5 |  | 7.8 |  |  |  | 9.0 | 8.0 | 10.1 |
| 12-03 06Z | Thu 01:00 | 7.1 | 8.2 | 8.3 | 7.8 | 10.1 | 8.0 | 8.0 | 9.0 | 8.1 | 10.3 |

Precipitation (in), accumulated since the start of the day (06Z): 0.00 in every model (HRRR, RRFS, IFS, IFS_HRES, GFS, USL, ENS, GEFS) all day.

Total cloud cover (%):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-02 06Z | Wed 01:00 | 3 | 0 | 14 | 9 | 5 | 0 | 7 | 73 | 8 | 50 |
| 12-02 07Z | Wed 02:00 | 2 | 0 |  | 2 |  |  | 4 | 50 | 5 | 33 |
| 12-02 08Z | Wed 03:00 | 3 | 1 |  | 2 |  |  | 8 | 20 | 6 | 15 |
| 12-02 09Z | Wed 04:00 | 2 | 2 | 0 | 0 | 0 | 0 | 10 | 3 | 8 | 4 |
| 12-02 10Z | Wed 05:00 | 2 | 5 |  | 2 |  |  | 13 | 3 | 15 | 6 |
| 12-02 11Z | Wed 06:00 | 1 | 6 |  | 1 |  |  | 17 | 4 | 24 | 12 |
| 12-02 12Z | Wed 07:00 | 0 | 8 | 30 | 15 | 0 | 0 | 18 | 4 | 28 | 16 |
| 12-02 13Z | Wed 08:00 | 0 | 9 |  | 0 |  |  | 15 | 2 | 22 | 14 |
| 12-02 14Z | Wed 09:00 | 0 | 1 |  | 0 |  |  | 12 | 1 | 10 | 9 |
| 12-02 15Z | Wed 10:00 | 1 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 2 | 5 |
| 12-02 16Z | Wed 11:00 | 3 | 0 |  | 0 |  |  | 7 | 2 | 2 | 4 |
| 12-02 17Z | Wed 12:00 | 3 | 0 |  | 0 |  |  | 7 | 6 | 3 | 3 |
| 12-02 18Z | Wed 13:00 | 3 | 0 | 14 | 3 | 0 | 0 | 12 | 10 | 6 | 2 |
| 12-02 19Z | Wed 14:00 | 1 | 20 |  | 33 |  |  | 14 | 6 | 19 | 2 |
| 12-02 20Z | Wed 15:00 | 48 | 4 |  | 40 |  |  | 19 | 0 | 36 | 3 |
| 12-02 21Z | Wed 16:00 | 100 | 22 | 39 | 25 | 40 | 0 | 29 | 5 | 52 | 6 |
| 12-02 22Z | Wed 17:00 | 100 | 93 |  | 64 |  |  | 45 | 21 | 67 | 18 |
| 12-02 23Z | Wed 18:00 | 100 | 100 |  | 70 |  |  | 56 | 37 | 82 | 33 |
| 12-03 00Z | Wed 19:00 | 100 | 100 | 88 | 86 | 97 | 0 | 71 | 53 | 92 | 48 |
| 12-03 01Z | Wed 20:00 | 100 | 100 |  | 96 |  |  |  | 72 | 94 | 64 |
| 12-03 02Z | Wed 21:00 | 100 | 100 |  | 95 |  |  |  | 91 | 92 | 79 |
| 12-03 03Z | Wed 22:00 | 100 | 100 | 98 | 95 | 100 | 0 | 74 | 100 | 90 | 90 |
| 12-03 04Z | Wed 23:00 | 100 | 100 |  | 87 |  |  |  | 100 | 90 | 95 |
| 12-03 05Z | Thu 00:00 | 100 | 100 |  | 99 |  |  |  | 100 | 89 | 96 |
| 12-03 06Z | Thu 01:00 | 100 | 100 | 98 | 98 | 100 | 0 | 85 | 100 | 89 | 97 |

## Track record this period

Since 2026-11-08 at KCLE (forecast - observed, so negative bias = too cold / too light / too dry). Bias and MAE are decay-weighted toward recent days (half-lives: High °F 9 d, Low °F 9 d, Wind kt 18 d, Precip in 12 d). Days before 2026-12-01 are hindcasts (model runs from 23Z the evening before, as they would have been submitted). Sorted best first by mean error points per day.

| Model | Days | Pts/day | Bias high | Bias low | Bias wind | Bias precip | MAE high | MAE low | MAE wind | MAE precip |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| CONSENSUS | 23 | 7.1 | +0.1 | -0.6 | -0.8 | +0.02 | 1.7 | 2.8 | 1.8 | 0.08 |
| NBM | 23 | 8.5 | -0.6 | -1.1 | -4.2 | -0.03 | 2.1 | 3.0 | 4.3 | 0.07 |
| RRFS | 23 | 9.5 | -1.6 | +0.6 | -5.0 | +0.03 | 2.0 | 2.4 | 5.2 | 0.10 |
| IFS_HRES | 23 | 9.6 | -2.1 | +1.0 | -5.8 | +0.03 | 2.2 | 2.6 | 5.8 | 0.08 |
| HRRR | 23 | 9.6 | -1.3 | +0.4 | -3.9 | +0.07 | 2.1 | 2.7 | 4.3 | 0.11 |
| GFS_MOS | 23 | 9.9 | +2.8 | +1.4 | -3.6 | +0.00 | 2.8 | 3.0 | 4.1 | 0.09 |
| GFS | 23 | 11.7 | -0.6 | +5.6 | -1.8 | +0.01 | 2.5 | 5.6 | 2.0 | 0.09 |
| IFS | 23 | 12.3 | -1.4 | +5.1 | -2.2 | +0.03 | 2.9 | 5.1 | 2.8 | 0.09 |

## Daily verification (all 23 days this period)

One row per day; "h" = hindcast day (before the first forecast day for this city). On hindcast days the CONSENSUS is reconstructed: what the current method would have submitted using only the earlier days' track record.

Error points (lower is better):

| Date | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | CONSENSUS | Best |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 6.0 | 9.0 | 10.9 | 8.4 | 6.5 | 7.5 | 7.5 | 5.5 | CONSENSUS |
| 11-09 h | 8.5 | 9.0 | 9.8 | 10.5 | 10.0 | 9.0 | 5.5 | 6.5 | NBM |
| 11-10 h | 8.5 | 11.0 | 18.5 | 14.5 | 17.5 | 8.5 | 8.0 | 7.5 | CONSENSUS |
| 11-11 h | 15.3 | 16.8 | 16.6 | 11.3 | 15.9 | 18.1 | 5.8 | 11.4 | NBM |
| 11-12 h | 17.2 | 18.6 | 11.0 | 14.0 | 11.8 | 22.0 | 16.5 | 15.0 | IFS |
| 11-13 h | 11.1 | 10.0 | 10.1 | 7.8 | 5.4 | 7.7 | 8.7 | 3.9 | CONSENSUS |
| 11-14 h | 7.3 | 6.1 | 16.2 | 8.8 | 9.1 | 6.5 | 10.7 | 7.4 | RRFS |
| 11-15 h | 12.2 | 5.7 | 10.1 | 8.6 | 10.1 | 7.5 | 9.8 | 5.3 | CONSENSUS |
| 11-16 h | 10.4 | 9.0 | 12.4 | 7.0 | 16.5 | 12.0 | 7.5 | 5.0 | CONSENSUS |
| 11-17 h | 8.0 | 8.0 | 13.0 | 6.5 | 12.0 | 9.0 | 3.5 | 5.0 | NBM |
| 11-18 h | 9.0 | 12.5 | 15.5 | 9.5 | 17.0 | 12.0 | 7.5 | 7.5 | NBM |
| 11-19 h | 10.5 | 14.5 | 18.5 | 14.0 | 19.5 | 13.0 | 10.5 | 8.5 | CONSENSUS |
| 11-20 h | 8.5 | 9.0 | 16.5 | 7.0 | 14.5 | 6.5 | 7.0 | 6.0 | CONSENSUS |
| 11-21 h | 12.0 | 15.5 | 22.0 | 17.5 | 24.0 | 16.5 | 14.0 | 11.0 | CONSENSUS |
| 11-22 h | 9.9 | 8.2 | 14.0 | 8.8 | 15.6 | 6.9 | 6.1 | 3.4 | CONSENSUS |
| 11-23 h | 15.0 | 6.7 | 5.1 | 8.1 | 4.2 | 9.0 | 6.9 | 9.5 | GFS |
| 11-24 h | 6.2 | 6.5 | 6.5 | 6.5 | 5.5 | 5.0 | 8.0 | 5.0 | GFS_MOS |
| 11-25 h | 4.5 | 4.0 | 5.5 | 4.5 | 8.0 | 2.0 | 5.0 | 2.5 | GFS_MOS |
| 11-26 h | 10.7 | 6.4 | 6.5 | 6.1 | 5.1 | 9.9 | 9.8 | 9.7 | GFS |
| 11-27 h | 9.4 | 4.9 | 7.2 | 3.5 | 6.3 | 8.0 | 8.8 | 2.5 | CONSENSUS |
| 11-28 h | 7.1 | 5.5 | 7.5 | 12.1 | 6.8 | 8.0 | 7.4 | 4.6 | CONSENSUS |
| 11-29 h | 7.6 | 15.3 | 19.1 | 14.7 | 17.7 | 11.3 | 10.8 | 11.3 | HRRR |
| 11-30 h | 6.1 | 6.1 | 10.1 | 11.0 | 9.4 | 12.0 | 10.8 | 8.9 | HRRR |

High °F: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 58 | -3 | -4 | -4 | -3 | +0 | +3 | -1 | -2 |
| 11-09 h | 53 | -4 | -2 | +0 | -3 | +0 | +2 | +1 | +0 |
| 11-10 h | 64 | -5 | -5 | -7 | -6 | -6 | +1 | -5 | -5 |
| 11-11 h | 57 | +5 | +3 | -1 | +1 | +1 | +6 | +1 | +4 |
| 11-12 h | 51 | -2 | -1 | +2 | -3 | +2 | +3 | -1 | +1 |
| 11-13 h | 44 | -3 | -1 | +2 | -2 | +1 | +1 | +0 | +1 |
| 11-14 h | 43 | -1 | +0 | +4 | +0 | +2 | +1 | +2 | +2 |
| 11-15 h | 45 | -2 | -1 | +1 | -1 | +2 | +2 | +2 | +1 |
| 11-16 h | 47 | -5 | -4 | +1 | +1 | +3 | +5 | +3 | +1 |
| 11-17 h | 54 | -4 | -4 | -3 | -2 | +0 | +2 | -1 | -1 |
| 11-18 h | 61 | -4 | -6 | -4 | -3 | -3 | +3 | -4 | -3 |
| 11-19 h | 64 | -3 | -5 | -4 | -3 | -4 | +4 | -3 | -2 |
| 11-20 h | 66 | -4 | -4 | -11 | -6 | -8 | +3 | -5 | -3 |
| 11-21 h | 68 | -1 | -4 | -7 | -4 | -6 | +3 | -4 | -2 |
| 11-22 h | 66 | +2 | -1 | -6 | -2 | -4 | +2 | +0 | +1 |
| 11-23 h | 51 | +0 | +0 | +1 | -1 | +1 | +2 | -1 | +1 |
| 11-24 h | 40 | +0 | +1 | +1 | -1 | +1 | +0 | +1 | +1 |
| 11-25 h | 46 | +1 | -1 | +0 | -1 | +2 | +1 | +0 | +1 |
| 11-26 h | 42 | +1 | +1 | +2 | -1 | +2 | +7 | +4 | +3 |
| 11-27 h | 42 | +1 | +0 | +2 | +0 | +2 | +4 | +3 | +2 |
| 11-28 h | 45 | -2 | -1 | -1 | -3 | +1 | +6 | -2 | +0 |
| 11-29 h | 54 | -5 | -4 | -5 | -5 | -5 | +0 | -3 | -3 |
| 11-30 h | 47 | +0 | +0 | +1 | -1 | +1 | +2 | -1 | +1 |

Low °F: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 37 | +0 | +1 | +4 | +0 | +5 | +2 | -4 | +1 |
| 11-09 h | 39 | +2 | +4 | +9 | +4 | +10 | +5 | +2 | +5 |
| 11-10 h | 38 | +1 | +3 | +10 | +6 | +11 | +6 | +1 | +2 |
| 11-11 h | 37 | +2 | +2 | +9 | +2 | +11 | +5 | +0 | +1 |
| 11-12 h | 43 | -6 | -3 | +3 | -1 | +1 | +0 | -5 | -5 |
| 11-13 h | 37 | +1 | +1 | +3 | +0 | +3 | +0 | -2 | -1 |
| 11-14 h | 39 | +0 | -2 | +2 | -3 | +3 | -4 | -6 | -3 |
| 11-15 h | 41 | -1 | +0 | +4 | +1 | +4 | -3 | -4 | -1 |
| 11-16 h | 32 | +4 | +4 | +10 | +4 | +13 | +6 | +3 | +4 |
| 11-17 h | 29 | +3 | +3 | +10 | +4 | +12 | +7 | +2 | +3 |
| 11-18 h | 29 | +4 | +5 | +11 | +6 | +14 | +8 | +3 | +4 |
| 11-19 h | 33 | +5 | +6 | +12 | +8 | +13 | +7 | +5 | +5 |
| 11-20 h | 43 | -3 | -3 | +5 | +0 | +6 | +2 | -1 | -3 |
| 11-21 h | 33 | +9 | +9 | +13 | +11 | +16 | +11 | +8 | +8 |
| 11-22 h | 44 | +3 | +3 | +4 | +2 | +7 | +1 | +1 | +0 |
| 11-23 h | 39 | -6 | -3 | +1 | -2 | +1 | -5 | -3 | -6 |
| 11-24 h | 32 | -1 | -1 | +4 | -1 | +4 | -2 | -3 | -3 |
| 11-25 h | 29 | +2 | +1 | +4 | -1 | +6 | +1 | -3 | -1 |
| 11-26 h | 39 | -2 | -2 | +1 | -2 | +1 | +0 | -4 | -3 |
| 11-27 h | 37 | +3 | +1 | +4 | +0 | +2 | +2 | +1 | +0 |
| 11-28 h | 36 | -1 | -2 | +2 | -2 | +3 | +0 | -3 | -3 |
| 11-29 h | 36 | -1 | -1 | +5 | +2 | +5 | +1 | -2 | -1 |
| 11-30 h | 38 | -2 | -1 | +3 | -2 | +1 | -3 | -4 | -3 |

Wind kt: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 22 | -6 | -8 | -5 | -10 | -3 | -5 | -5 | -5 |
| 11-09 h | 17 | -5 | -6 | +0 | -7 | +0 | -4 | -5 | -3 |
| 11-10 h | 14 | -5 | -6 | -3 | -5 | -1 | -3 | -4 | -1 |
| 11-11 h | 10 | +2 | -1 | -1 | -5 | -3 | -2 | -4 | +0 |
| 11-12 h | 19 | -5 | -3 | -1 | -8 | -2 | -6 | -4 | -1 |
| 11-13 h | 18 | -7 | -8 | -2 | -8 | -1 | -7 | -7 | -2 |
| 11-14 h | 17 | -4 | -5 | +1 | -6 | -1 | -3 | -3 | +0 |
| 11-15 h | 16 | -8 | -7 | -1 | -6 | -1 | -5 | -6 | -1 |
| 11-16 h | 9 | -2 | -2 | -2 | -4 | -1 | -2 | -3 | +0 |
| 11-17 h | 7 | -2 | -2 | +0 | -1 | +0 | +0 | -1 | +2 |
| 11-18 h | 9 | -2 | -3 | -1 | -1 | +0 | -2 | -1 | +1 |
| 11-19 h | 14 | -5 | -7 | -5 | -6 | -5 | -4 | -5 | -3 |
| 11-20 h | 10 | -3 | -4 | -1 | -2 | -1 | -3 | -2 | +0 |
| 11-21 h | 13 | -4 | -5 | -4 | -5 | -4 | -5 | -4 | -2 |
| 11-22 h | 17 | -5 | -6 | -8 | -8 | -6 | -7 | -7 | -4 |
| 11-23 h | 17 | -4 | -5 | -3 | -7 | -2 | -4 | -5 | -1 |
| 11-24 h | 18 | -8 | -9 | -3 | -9 | -1 | -6 | -8 | -2 |
| 11-25 h | 14 | -3 | -4 | -3 | -5 | +0 | +0 | -4 | +1 |
| 11-26 h | 19 | +0 | -5 | +5 | -2 | +2 | +4 | +1 | +5 |
| 11-27 h | 18 | -6 | -7 | +0 | -7 | -2 | -4 | -4 | -1 |
| 11-28 h | 17 | -5 | -5 | -1 | -7 | +0 | -4 | -4 | +0 |
| 11-29 h | 15 | +2 | +2 | -6 | -4 | -1 | -4 | -3 | +1 |
| 11-30 h | 24 | -7 | -9 | -5 | -10 | -7 | -8 | -8 | -5 |

Precip in: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 0.00 | +0.00 | +0.00 | +0.01 | +0.01 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-09 h | 0.00 | +0.00 | +0.00 | +0.02 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-10 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-11 h | 0.00 | +0.21 | +0.39 | +0.17 | +0.16 | +0.06 | +0.17 | +0.07 | +0.18 |
| 11-12 h | 1.45 | -0.67 | -1.13 | -0.55 | -0.60 | -0.78 | -1.25 | -0.85 | -0.85 |
| 11-13 h | 0.14 | -0.10 | -0.11 | +0.15 | +0.06 | -0.03 | -0.09 | -0.09 | -0.03 |
| 11-14 h | 0.00 | +0.11 | +0.04 | +0.31 | +0.07 | +0.09 | +0.00 | +0.03 | +0.06 |
| 11-15 h | 0.00 | +0.14 | +0.03 | +0.12 | +0.09 | +0.09 | +0.00 | +0.02 | +0.07 |
| 11-16 h | 0.00 | +0.01 | +0.00 | +0.01 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-17 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-18 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-19 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-20 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-21 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-22 h | 0.04 | +0.06 | -0.03 | +0.00 | +0.02 | +0.04 | +0.01 | -0.04 | +0.01 |
| 11-23 h | 0.00 | +0.20 | +0.03 | +0.04 | +0.04 | +0.03 | +0.00 | +0.01 | +0.05 |
| 11-24 h | 0.00 | +0.03 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-25 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 11-26 h | 1.50 | +0.77 | +0.09 | +0.10 | +0.21 | -0.11 | +0.09 | -0.13 | +0.12 |
| 11-27 h | 0.44 | +0.18 | -0.02 | -0.06 | +0.00 | +0.07 | +0.00 | -0.14 | +0.00 |
| 11-28 h | 0.00 | +0.04 | +0.00 | +0.10 | +0.09 | +0.07 | +0.00 | +0.01 | +0.04 |
| 11-29 h | 0.22 | +0.02 | +0.62 | +0.30 | +0.27 | +0.41 | +0.52 | +0.20 | +0.37 |
| 11-30 h | 0.28 | -0.03 | -0.03 | -0.13 | -0.11 | -0.14 | -0.11 | -0.07 | -0.09 |

## Clouds (context only, not scored)

Each scored run's total cloud cover vs the observed cloud cover, in percentage points (forecast - observed: negative = too clear, positive = too cloudy). Night = the dark hours from 06Z to sunrise, which drive the low; day = sun up, which drives the high. Observed = METAR sky cover (highest layer: FEW 19%, SCT 44%, BKN 75%, OVC 100%); automated stations see clouds only up to 12,000 ft. GOES = the satellite's cloud fraction within 15 km over the same hours (GOES Clear Sky Mask). Day errors are against the METAR value; night observed (and its errors) = 70% METAR + 30% GOES, since the two often disagree at night. At night the satellite mask relies on infrared and often misses low stratus and fog. — = no data (e.g. a station outage, or a model without a cloud forecast). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 23 | +7 | 22 | +1 | 11 |
| RRFS | 23 | +0 | 17 | -14 | 19 |
| IFS | 23 | +5 | 16 | -3 | 10 |
| IFS_HRES | 23 | +5 | 14 | -5 | 11 |
| GFS | 23 | +8 | 14 | -4 | 16 |
| GFS_MOS | 23 | -9 | 16 | -13 | 18 |
| NBM | 23 | -2 | 13 | -15 | 16 |

Night clouds: observed and each model's error (forecast - observed, percentage points):

| Date | Obs | GOES | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 30% | — | +15 | -16 | +1 | -18 | -11 | -30 | -4 |
| 11-09 h | 42% | — | +10 | -28 | +11 | +10 | +4 | +0 | +8 |
| 11-10 h | 55% | — | -35 | -32 | -13 | -10 | -24 | -55 | -33 |
| 11-11 h | 38% | — | +31 | +3 | +32 | +20 | +34 | -32 | +3 |
| 11-12 h | 100% | — | +0 | +0 | +0 | +0 | -1 | +0 | -6 |
| 11-13 h | 85% | — | +13 | +2 | +8 | +10 | +15 | +15 | +2 |
| 11-14 h | 75% | — | +25 | +1 | +7 | +3 | +22 | +25 | +7 |
| 11-15 h | 96% | — | +4 | +4 | +3 | +4 | +4 | +4 | -3 |
| 11-16 h | 100% | — | +0 | +0 | +0 | +0 | -13 | -7 | -8 |
| 11-17 h | 23% | — | +24 | +32 | -21 | -17 | +11 | -23 | +14 |
| 11-18 h | 5% | — | -4 | +12 | -2 | -4 | -2 | -5 | +11 |
| 11-19 h | 8% | — | -8 | -2 | +0 | -5 | +5 | -8 | +3 |
| 11-20 h | 0% | — | +0 | +0 | +0 | +0 | +0 | +0 | +3 |
| 11-21 h | 14% | — | -14 | -11 | -14 | -14 | -11 | -14 | -7 |
| 11-22 h | 26% | — | -26 | -26 | -7 | -12 | +23 | -21 | -19 |
| 11-23 h | 100% | — | +0 | -24 | +0 | -1 | -33 | -23 | -14 |
| 11-24 h | 79% | — | -77 | -72 | -69 | -29 | +9 | -61 | -59 |
| 11-25 h | 46% | — | +54 | +28 | +27 | +19 | +51 | -46 | +19 |
| 11-26 h | 74% | — | +26 | +26 | +26 | +26 | +26 | +8 | +19 |
| 11-27 h | 96% | — | +4 | +4 | +4 | +4 | +4 | +4 | -2 |
| 11-28 h | 77% | — | +23 | +11 | +21 | +14 | +15 | +16 | -2 |
| 11-29 h | 27% | 47% | +51 | +24 | +48 | +50 | +8 | +1 | +22 |
| 11-30 h | 100% | 100% | +0 | +0 | +0 | +0 | +0 | +0 | -7 |

Day clouds: observed and each model's error (forecast - observed, percentage points):

| Date | Obs | GOES | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 33% | — | -13 | -13 | -17 | -10 | -18 | -21 | -20 |
| 11-09 h | 76% | — | -14 | -41 | +22 | +16 | -3 | -21 | -40 |
| 11-10 h | 10% | — | -6 | -10 | -7 | -9 | -8 | -4 | -6 |
| 11-11 h | 90% | — | +10 | +10 | -2 | +1 | +10 | -15 | -7 |
| 11-12 h | 100% | — | +0 | -10 | +0 | +0 | -5 | +0 | -16 |
| 11-13 h | 92% | — | +4 | -11 | -14 | -13 | +7 | +8 | -16 |
| 11-14 h | 92% | — | +8 | -2 | +7 | +6 | +8 | +8 | -10 |
| 11-15 h | 98% | — | +2 | +2 | +2 | +2 | +2 | +2 | -9 |
| 11-16 h | 86% | — | +14 | +10 | +6 | -3 | -62 | -47 | -32 |
| 11-17 h | 8% | — | +11 | -1 | -6 | -7 | +0 | -8 | +2 |
| 11-18 h | 8% | — | -6 | -5 | -4 | -7 | +0 | -8 | +2 |
| 11-19 h | 41% | — | -1 | -20 | +7 | +15 | +18 | -30 | -20 |
| 11-20 h | 6% | — | -1 | -6 | -6 | -6 | -4 | -6 | -2 |
| 11-21 h | 19% | — | -19 | +0 | -19 | -17 | +2 | -13 | -13 |
| 11-22 h | 39% | — | +6 | -31 | -13 | -22 | +50 | -21 | -20 |
| 11-23 h | 83% | — | +0 | -66 | -14 | -11 | -75 | -64 | -44 |
| 11-24 h | 80% | — | -11 | -67 | +1 | -19 | -47 | -54 | -47 |
| 11-25 h | 38% | — | +30 | -30 | -1 | -15 | +19 | -38 | -13 |
| 11-26 h | 100% | — | +0 | +0 | +0 | +0 | +0 | +0 | -8 |
| 11-27 h | 100% | — | +0 | +0 | +0 | +0 | +0 | +0 | -8 |
| 11-28 h | 79% | — | +15 | +10 | +15 | +10 | -3 | +10 | -10 |
| 11-29 h | 85% | 100% | +15 | +13 | +15 | +14 | +15 | +15 | +4 |
| 11-30 h | 100% | 100% | -33 | -35 | -31 | -19 | -9 | -6 | -24 |

## Dewpoint (context only, not scored)

Each scored run's 2 m dewpoint vs the observed dewpoint, in °F (forecast - observed: positive = too moist, negative = too dry), averaged over the same night (06Z to sunrise, drives the low) and day (sun up, drives the high) hours as the cloud section. Observed = the METAR nearest each hour; models are interpolated to every hour. A model that runs too moist at night tends to hold its low too warm, too dry to drop it too far. — = no data (the ensembles and USL only from when their dewpoints were kept). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 23 | +1.9 | 1.9 | +1.4 | 2.0 |
| RRFS | 23 | +2.0 | 2.3 | +2.1 | 2.4 |
| IFS | 23 | +4.2 | 4.2 | +3.6 | 3.6 |
| IFS_HRES | 23 | +1.7 | 2.1 | +1.6 | 1.9 |
| GFS | 23 | +1.8 | 1.8 | +0.4 | 1.3 |
| GFS_MOS | 23 | +0.4 | 1.4 | +0.6 | 1.4 |
| NBM | 23 | +0.4 | 1.3 | +1.2 | 1.6 |

Night dewpoint: observed mean (°F) and each model's error (forecast - observed, °F):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 34.4 | +2.8 | +2.4 | +5.2 | +1.1 | +1.0 | -0.1 | +0.3 |
| 11-09 h | 40.6 | -0.4 | +1.0 | +2.6 | +1.8 | -1.3 | -2.9 | +0.1 |
| 11-10 h | 37.3 | +0.9 | +2.6 | +4.7 | +1.5 | +0.2 | -0.3 | -0.3 |
| 11-11 h | 36.6 | +1.9 | +2.5 | +9.4 | +2.7 | +1.8 | -0.1 | +0.1 |
| 11-12 h | 43.5 | +2.6 | +1.7 | +2.0 | +0.7 | +0.5 | +0.2 | +0.2 |
| 11-13 h | 33.4 | +1.4 | +0.5 | +3.9 | +2.0 | -0.1 | +0.9 | -0.1 |
| 11-14 h | 32.8 | +3.3 | +1.4 | +3.4 | +1.8 | +0.5 | -1.1 | -0.2 |
| 11-15 h | 36.2 | +1.5 | +1.1 | +3.0 | +1.0 | +1.5 | -0.9 | +1.8 |
| 11-16 h | 36.7 | +1.5 | +1.1 | +2.1 | +2.1 | -0.5 | -1.4 | -0.4 |
| 11-17 h | 29.8 | +2.5 | +3.9 | +7.6 | +2.5 | +3.8 | +2.5 | +1.5 |
| 11-18 h | 30.2 | +2.9 | +4.8 | +8.0 | +3.6 | +2.2 | +0.7 | +1.1 |
| 11-19 h | 28.3 | +4.5 | +7.7 | +10.2 | +5.8 | +4.8 | +2.0 | +4.0 |
| 11-20 h | 29.4 | +3.9 | +8.0 | +11.7 | +8.5 | +8.1 | +5.3 | +4.8 |
| 11-21 h | 36.0 | +3.5 | +5.7 | +6.7 | +3.8 | +4.8 | +2.6 | +2.0 |
| 11-22 h | 32.2 | +0.5 | +0.4 | +3.2 | -1.0 | +3.4 | +2.1 | -0.6 |
| 11-23 h | 40.3 | +1.0 | +0.5 | +2.5 | +1.2 | +0.8 | -0.9 | +0.1 |
| 11-24 h | 24.5 | +1.6 | +2.7 | +4.4 | +2.0 | +0.5 | -0.8 | +1.3 |
| 11-25 h | 21.6 | +3.4 | -0.4 | +5.3 | +1.4 | +1.6 | +1.4 | -1.0 |
| 11-26 h | 31.4 | +0.2 | -1.3 | +1.2 | -1.6 | +1.7 | +0.3 | -1.9 |
| 11-27 h | 39.8 | +1.3 | -0.6 | +0.4 | -0.6 | +0.3 | +1.7 | +0.5 |
| 11-28 h | 35.5 | +0.6 | -0.1 | +2.2 | +0.2 | +0.2 | -2.5 | -2.4 |
| 11-29 h | 32.3 | +1.7 | +2.7 | +4.4 | +1.9 | +1.7 | -0.8 | -0.3 |
| 11-30 h | 40.9 | +2.5 | +2.4 | +2.4 | +2.1 | +1.4 | +0.6 | +1.8 |

Day dewpoint: observed mean (°F) and each model's error (forecast - observed, °F):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 34.6 | +0.0 | +1.8 | +4.2 | +1.0 | -1.8 | -0.8 | +1.0 |
| 11-09 h | 37.5 | -1.2 | -0.3 | +2.9 | +1.2 | +0.2 | +0.4 | +0.7 |
| 11-10 h | 40.7 | -0.8 | +2.3 | +5.2 | +3.3 | +0.4 | -1.1 | +2.1 |
| 11-11 h | 40.6 | -0.7 | +1.6 | +5.4 | +2.9 | -4.0 | -0.8 | +1.1 |
| 11-12 h | 43.4 | +0.9 | -0.3 | +1.0 | +1.8 | -1.1 | -1.9 | +0.2 |
| 11-13 h | 32.3 | -0.5 | -1.2 | +0.8 | -0.4 | -1.9 | -0.5 | -0.2 |
| 11-14 h | 34.4 | +2.9 | +0.5 | +3.5 | +0.6 | +1.1 | -1.5 | +0.8 |
| 11-15 h | 38.6 | +0.1 | -1.4 | +0.3 | -0.4 | -1.4 | -3.0 | +0.7 |
| 11-16 h | 36.0 | +0.7 | +0.3 | +2.1 | +1.7 | +0.4 | +0.4 | +0.6 |
| 11-17 h | 36.0 | +1.9 | +3.0 | +3.0 | +1.4 | -2.2 | -2.6 | +0.7 |
| 11-18 h | 33.9 | +2.5 | +5.9 | +6.2 | +4.4 | -0.1 | -2.1 | +3.0 |
| 11-19 h | 31.0 | +3.8 | +8.1 | +10.1 | +5.9 | +2.9 | +0.9 | +4.3 |
| 11-20 h | 40.1 | +2.7 | +4.3 | +4.9 | +5.2 | +2.4 | +0.9 | +2.1 |
| 11-21 h | 34.8 | -2.4 | +3.3 | +9.3 | +5.4 | +2.7 | +2.7 | +2.4 |
| 11-22 h | 40.0 | -0.7 | +0.4 | +4.1 | +2.1 | +3.1 | +0.1 | +2.1 |
| 11-23 h | 29.3 | -1.5 | +2.7 | +3.8 | +1.1 | -0.6 | +1.5 | +0.3 |
| 11-24 h | 22.1 | +0.8 | +2.4 | +3.1 | +0.0 | -0.8 | +0.3 | +1.6 |
| 11-25 h | 21.5 | -0.2 | -1.2 | +4.2 | +1.1 | +0.2 | +3.1 | +0.7 |
| 11-26 h | 35.6 | +2.0 | +0.1 | +1.0 | +0.2 | +0.7 | +1.9 | +0.3 |
| 11-27 h | 37.3 | +3.2 | +0.9 | +2.3 | +2.2 | +2.8 | +1.2 | +2.7 |
| 11-28 h | 32.0 | +2.6 | +2.4 | +1.0 | -1.6 | -0.6 | +0.3 | -2.5 |
| 11-29 h | 37.8 | +2.9 | +3.9 | +2.8 | +1.9 | +0.7 | +0.0 | +0.9 |
| 11-30 h | 30.1 | +3.2 | +3.4 | +3.6 | +0.1 | +0.2 | +3.4 | +2.4 |

## Today so far (2026-12-01, through 2026-12-01T22:51Z)

This is the day in progress (not the target day), scored against the runs submitted before its deadline. Observed so far: high 44.1 °F, low 34.0 °F, max wind 8 kt, precip 0.00" (17 hourly obs).

Temp bias/MAE are over the hourly obs so far. High/low columns show the model's daily value and (in brackets) its difference from the observed extreme so far; "pending" means the model's expected time of that extreme hasn't passed, so the observed value can still change.

| Model | Run | Temp bias | Temp MAE | High (err) | Low (err) | Wind bias | Precip so far | Precip err |
| --- | --- | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 30/18Z | -3.1 | 3.1 | 38 (-6) | 35 (+1) | -0.5 | 0.00 | +0.00 |
| RRFS | 30/18Z | -1.5 | 2.0 | 40 (-4) | 34 (+0) pending | -1.0 | 0.00 | +0.00 |
| IFS | 30/12Z | +1.0 | 1.7 | 43 (-1) | 38 (+4) | -0.5 | 0.01 | +0.01 |
| IFS_HRES | 30/12Z | -1.9 | 2.0 | 43 (-2) | 32 (-2) | -1.4 | 0.00 | +0.00 |
| GFS | 30/18Z | +0.3 | 1.1 | 44 (+0) | 36 (+2) | +0.7 | 0.00 | +0.00 |
| GFS_MOS | 30/18Z | -0.7 | 1.6 | 46 (+2) | 32 (-2) | -0.1 | — | — |
| NBM | 30/22Z | -3.9 | 3.9 | 41 (-3) | 30 (-4) | -0.3 | — | — |
| USL | 30/22Z | -2.9 | 2.9 | 44 (+0) | 30 (-4) | +1.2 | 0.00 | +0.00 |
| ENS | 30/12Z | -1.2 | 1.4 | 44 (+0) | 32 (-2) | -1.5 | 0.00 | +0.00 |
| GEFS | 30/18Z | -1.1 | 1.2 | 42 (-2) | 35 (+1) | -0.1 | 0.00 | +0.00 |

## Clouds so far today (2026-12-01, observed vs forecast)

Cloud cover (%) each hour of the day in progress. GOES = satellite cloud fraction within 15 km of the station (GOES-19 Clear Sky Mask, the scan nearest the top of the hour); at night it relies on infrared and often misses low stratus and fog, so trust METAR then. METAR = the station's sky cover (highest layer: FEW 19, SCT 44, BKN 75, OVC 100; automated stations see only up to 12,000 ft), from the report nearest the hour. Model columns are the runs submitted for today (* = averaged over the preceding interval). Context only, not scored.

| UTC | Local (EST) | GOES | METAR | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 100 |  | 100 | 99 | 100 | 59 | 19 | 19 | 83 | 67 | 55 | 84 |
| 12-01 07Z | Tue 02:00 | 100 | 100 | 100 | 83 |  | 48 |  |  | 76 | 54 | 58 | 82 |
| 12-01 08Z | Tue 03:00 | 100 | 100 | 100 | 75 |  | 66 |  |  | 66 | 41 | 64 | 78 |
| 12-01 09Z | Tue 04:00 | 100 | 100 | 100 | 100 | 100 | 63 | 70 | 0 | 78 | 32 | 64 | 73 |
| 12-01 10Z | Tue 05:00 | 100 | 100 | 100 | 99 |  | 52 |  |  | 79 | 30 | 50 | 68 |
| 12-01 11Z | Tue 06:00 | 100 | 75 | 100 | 94 |  | 44 |  |  | 77 | 35 | 29 | 62 |
| 12-01 12Z | Tue 07:00 | 100 | 44 | 100 | 97 | 98 | 31 | 5 | 19 | 73 | 43 | 21 | 56 |
| 12-01 13Z | Tue 08:00 | 100 | 75 | 100 | 99 |  | 66 |  |  | 62 | 53 | 40 | 47 |
| 12-01 14Z | Tue 09:00 | 100 | 75 | 100 | 72 |  | 97 |  |  | 55 | 62 | 70 | 39 |
| 12-01 15Z | Tue 10:00 | 100 | 75 | 100 | 100 | 100 | 99 | 100 | 19 | 75 | 70 | 94 | 38 |
| 12-01 16Z | Tue 11:00 | 100 | 75 | 100 | 100 |  | 95 |  |  | 64 | 75 | 97 | 54 |
| 12-01 17Z | Tue 12:00 | 100 | 75 | 100 | 100 |  | 100 |  |  | 83 | 80 | 98 | 77 |
| 12-01 18Z | Tue 13:00 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 19 | 89 | 85 | 98 | 94 |
| 12-01 19Z | Tue 14:00 | 100 | 75 | 100 | 100 |  | 100 |  |  | 74 | 90 | 93 | 96 |
| 12-01 20Z | Tue 15:00 | 100 | 100 | 100 | 100 |  | 49 |  |  | 79 | 95 | 85 | 93 |
| 12-01 21Z | Tue 16:00 | 100 | 100 | 100 | 100 | 97 | 97 | 100 | 19 | 73 | 100 | 77 | 91 |
| 12-01 22Z | Tue 17:00 | 100 | 100 | 100 | 100 |  | 68 |  |  | 83 | 100 | 60 | 92 |
| 12-01 23Z | Tue 18:00 | 100 | 100 | 100 | 100 |  | 0 |  |  | 71 | 100 | 40 | 92 |

## Dewpoint so far today (2026-12-01, observed vs forecast)

Observed dewpoint (°F) and RH (%) from the METAR nearest each hour, against the dewpoint of the runs submitted for today. Bias so far = forecast - observed over the hours both have (positive = too moist). A model running too moist often runs its low too warm, too dry its low too cold. Context only, not scored.

| UTC | Local (EST) | Obs Td | Obs RH | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 07Z | Tue 02:00 | 32.0 | 79 | 34.7 | 32.5 |  | 31.4 |  |  |  | 30.0 | 31.7 | 28.7 |
| 12-01 08Z | Tue 03:00 | 30.9 | 76 | 34.4 | 32.8 |  | 31.6 |  |  |  | 29.0 | 31.6 | 28.6 |
| 12-01 09Z | Tue 04:00 | 30.9 | 76 | 34.8 | 34.0 | 34.5 | 31.1 | 29.3 | 27.0 | 28.0 | 29.0 | 31.3 | 28.5 |
| 12-01 10Z | Tue 05:00 | 30.9 | 76 | 33.6 | 34.8 |  | 30.4 |  |  |  | 28.0 | 30.7 | 28.4 |
| 12-01 11Z | Tue 06:00 | 30.0 | 76 | 33.1 | 33.6 |  | 29.8 |  |  |  | 27.0 | 29.9 | 28.4 |
| 12-01 12Z | Tue 07:00 | 30.0 | 81 | 32.9 | 33.1 | 34.1 | 29.2 | 28.8 | 28.0 | 27.0 | 27.0 | 29.4 | 28.4 |
| 12-01 13Z | Tue 08:00 | 28.9 | 78 | 31.5 | 34.5 |  | 29.0 |  |  |  | 27.0 | 29.5 | 28.5 |
| 12-01 14Z | Tue 09:00 | 30.0 | 76 | 31.8 | 31.4 |  | 30.4 |  |  |  | 28.0 | 29.7 | 28.8 |
| 12-01 15Z | Tue 10:00 | 28.9 | 65 | 31.6 | 30.2 | 32.9 | 30.2 | 28.7 | 30.0 | 30.0 | 29.0 | 29.6 | 28.9 |
| 12-01 16Z | Tue 11:00 | 28.0 | 60 | 31.8 | 31.1 |  | 29.1 |  |  |  | 29.0 | 29.5 | 29.0 |
| 12-01 17Z | Tue 12:00 | 28.0 | 57 | 32.0 | 31.0 |  | 28.2 |  |  |  | 30.0 | 29.5 | 29.0 |
| 12-01 18Z | Tue 13:00 | 28.9 | 59 | 32.6 | 31.3 | 29.7 | 28.3 | 28.7 | 30.0 | 29.0 | 30.0 | 29.7 | 29.0 |
| 12-01 19Z | Tue 14:00 | 30.0 | 57 | 33.4 | 31.7 |  | 28.6 |  |  |  | 30.0 | 30.1 | 29.3 |
| 12-01 20Z | Tue 15:00 | 30.0 | 57 | 33.7 | 32.1 |  | 29.2 |  |  |  | 31.0 | 30.7 | 29.8 |
| 12-01 21Z | Tue 16:00 | 30.9 | 62 | 33.7 | 32.5 | 30.3 | 30.3 | 29.8 | 30.0 | 29.0 | 31.0 | 31.2 | 30.3 |
| 12-01 22Z | Tue 17:00 | 28.9 | 62 | 34.6 | 33.9 |  | 31.4 |  |  |  | 31.0 | 31.8 | 30.7 |
| 12-01 23Z | Tue 18:00 | 30.0 | 65 | 35.4 | 34.2 |  | 31.2 |  |  |  | 31.0 | 31.9 | 30.9 |
| Bias so far |  |  |  | +3.4 | +2.8 | +2.4 | +0.1 | -0.9 | -0.9 | -1.3 | -0.6 | +0.6 | -0.7 |

## Newest runs vs obs so far today (2026-12-01)

The runs that have come out since today's deadline (HRRR, RRFS, IFS, GFS, GFS_MOS, NBM; fetched 2026-12-01 23:12Z), against the METAR nearest each hour since each run's first valid time. These runs are not scored for today; use them to judge whether the newest guidance has the current pattern right before trusting what it says for the target day. A run already a few degrees off a few hours in usually stays off. Compare its bias with the submitted run of the same model over the same hours: if the newest run is no better, its change for the target day deserves less weight. Text guidance (GFS_MOS, NBM) often starts after the last report, so it has no hours to compare yet.

How each run is doing so far (forecast - observed; Hours = hours compared). Cloud bias is in percentage points against the METAR sky cover. Precip = the run's total since its first valid time / what was observed over the same span:

| Model | Run | From | Hours | Temp bias | Temp MAE | Submitted run temp bias | Td bias | Wind bias | Cloud bias | Precip fcst / obs |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 01/18Z | 19Z | 5 | -1.5 | 1.5 | -5.2 | +3.5 | +0.4 | -15 | 0.00 / 0.00 |
| RRFS | 01/18Z | 19Z | 5 | -1.0 | 1.0 | -3.2 | +4.0 | +0.2 | -24 | 0.00 / 0.00 |
| IFS | 01/12Z | 15Z | 3 | +1.6 | 1.6 | -0.2 | +0.3 | -0.7 | +4 | 0.00 / 0.00 |
| GFS | 01/18Z | 21Z | 1 | +1.7 | 1.7 | +1.2 | -1.7 | +0.4 | +0 | 0.00 / 0.00 |
| GFS_MOS | 01/18Z | 00Z | 0 | — | — | — | — | — | — | — |
| NBM | 01/22Z | 03Z | 0 | — | — | — | — | — | — | — |

Rest of today (after the last report to 06Z; hourly values, so 3-hourly guidance can miss the true extreme). Day high/low = the run's extreme for the rest of the day combined with the observed high 44.1 / low 34.0 °F so far:

| Model | Run | Hours left | Max T | Min T | Max wind | Day high | Day low |
| --- | --- | --: | --: | --: | --: | --: | --: |
| HRRR | 01/18Z | 7 | 36.6 | 33.7 | 4.5 | 44.1 | 33.7 |
| RRFS | 01/18Z | 7 | 37.4 | 33.4 | 3.7 | 44.1 | 33.4 |
| IFS | 01/12Z | 3 | 41.9 | 38.3 | 5.8 | 44.1 | 34.0 |
| GFS | 01/18Z | 3 | 43.2 | 40.0 | 6.6 | 44.1 | 34.0 |
| GFS_MOS | 01/18Z | 3 | 41.0 | 38.0 | 5.0 | 44.1 | 34.0 |
| NBM | 01/22Z | 2 | 34.0 | 32.0 | 5.0 | 44.1 | 32.0 |

Hour by hour (°F, kt; obs blank after the last report):

| UTC | Local (EST) | Obs T | Obs Td | Obs wind | HRRR T | HRRR Td | HRRR wind | RRFS T | RRFS Td | RRFS wind | IFS T | IFS Td | IFS wind | GFS T | GFS Td | GFS wind | GFS_MOS T | GFS_MOS Td | GFS_MOS wind | NBM T | NBM Td | NBM wind |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 15Z | Tue 10:00 | 39.9 | 28.9 | 7 |  |  |  |  |  |  | 41.3 | 30.9 | 7 |  |  |  |  |  |  |  |  |  |
| 12-01 16Z | Tue 11:00 | 41.0 | 28.0 | 8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 17Z | Tue 12:00 | 42.1 | 28.0 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 18Z | Tue 13:00 | 42.1 | 28.9 | 4 |  |  |  |  |  |  | 43.9 | 28.5 | 4 |  |  |  |  |  |  |  |  |  |
| 12-01 19Z | Tue 14:00 | 44.1 | 30.0 | 4 | 42.7 | 31.1 | 4 | 43.4 | 32.7 | 3 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 20Z | Tue 15:00 | 44.1 | 30.0 | 3 | 43.1 | 32.7 | 4 | 43.6 | 32.4 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 21Z | Tue 16:00 | 43.0 | 30.9 | 3 | 42.2 | 34.2 | 4 | 42.8 | 33.7 | 3 | 44.7 | 30.1 | 2 | 44.7 | 29.2 | 3 |  |  |  |  |  |  |
| 12-01 22Z | Tue 17:00 | 41.0 | 28.9 | 4 | 39.7 | 34.7 | 3 | 40.0 | 35.5 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 23Z | Tue 18:00 | 41.0 | 30.0 | 3 | 38.2 | 34.7 | 4 | 38.3 | 35.6 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-02 00Z | Tue 19:00 |  |  |  | 36.3 | 34.5 | 4 | 37.4 | 35.3 | 4 | 41.9 | 35.7 | 5 | 43.2 | 30.4 | 5 | 41.0 | 31.0 | 4 |  |  |  |
| 12-02 01Z | Tue 20:00 |  |  |  | 35.2 | 33.6 | 4 | 37.1 | 34.9 | 3 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-02 02Z | Tue 21:00 |  |  |  | 35.2 | 33.5 | 4 | 35.9 | 34.1 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-02 03Z | Tue 22:00 |  |  |  | 36.5 | 34.6 | 4 | 36.2 | 34.2 | 3 | 39.7 | 34.9 | 5 | 41.6 | 30.7 | 6 | 39.0 | 31.0 | 5 | 34.0 | 29.0 | 5 |
| 12-02 04Z | Tue 23:00 |  |  |  | 36.6 | 34.7 | 4 | 35.5 | 33.9 | 2 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-02 05Z | Wed 00:00 |  |  |  | 34.9 | 33.4 | 4 | 34.4 | 33.0 | 3 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-02 06Z | Wed 01:00 |  |  |  | 33.7 | 32.3 | 4 | 33.4 | 32.2 | 4 | 38.3 | 34.0 | 6 | 40.0 | 31.3 | 7 | 38.0 | 30.0 | 5 | 32.0 | 28.0 | 5 |

## Raw data

- Forecast (all models, ensemble members, consensus weights): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/forecast.json
- Verification (every day, every model, observations, PoP calibration): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/verification.json
- Today so far: https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/today.json
- Cloud forecast vs observed per scored run (not scored): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/cloud_context.json
- NWS Area Forecast Discussion (CLE): https://forecast.weather.gov/product.php?site=cle&issuedby=cle&product=afd&format=ci&version=1&glossary=1
- Human page: https://jameslarsonclimate.github.io/website/weather-forecasts/wxchallenge/
