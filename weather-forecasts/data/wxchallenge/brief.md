# WxChallenge forecast brief: Cleveland, OH (KCLE)

- Station: **KCLE**
- Target day: **2026-12-01**, scored over 2026-12-01T06Z to 2026-12-02T06Z (UTC, 06Z to 06Z)
- Submission deadline: 2026-12-01T00Z (forecasts for a day are due at 00Z that day)
- Generated: 2026-11-30T23:51:11+00:00 (refreshed several times an hour while the forecast job runs)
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
| HRRR | 30/18Z | 37.6 | 35.0 | 5.6 | 0.00 |
| RRFS | 30/18Z | 40.1 | 33.8 | 5.3 | 0.00 |
| IFS | 30/12Z | 43.2 | 38.1 | 8.2 | 0.00 |
| IFS_HRES | 30/12Z | 42.6 | 32.3 | 5.6 | 0.00 |
| GFS | 30/18Z | 44.5 | 36.1 | 7.4 | 0.00 |
| GFS_MOS | 30/18Z | 46.0 | 32.0 | 6.0 | 0.00 |
| NBM | 30/22Z | 41.0 | 30.0 | 5.0 | 0.00 |
| USL | 30/22Z | 44.0 | 30.0 | 10.0 | 0.00 |
| ENS | 30/12Z | 43.9 | 31.9 | 5.7 | -0.00 |
| GEFS | 30/18Z | 42.5 | 35.0 | 7.0 | 0.00 |
| HRRRCAST (precip only) | 30/12Z | — | — | — | 0.00 |
| REFS (precip only) | 30/18Z | — | — | — | 0.00 |
| NBM_QMD (precip only) | 30/12Z | — | — | — | 0.00 |
| **CONSENSUS** |  | **42.9** | **31.4** | **8.9** | **0.00** |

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

- High °F weights: RRFS 0.14, NBM 0.14, IFS_HRES 0.13, HRRR 0.13, USL 0.13, GFS 0.12, GFS_MOS 0.11, ENS 0.10 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Low °F weights: RRFS 0.18, IFS_HRES 0.17, HRRR 0.16, NBM 0.14, USL 0.14, GFS_MOS 0.13, ENS 0.05, GFS 0.04 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Wind kt weights: GFS 0.21, IFS 0.14, ENS 0.14, GFS_MOS 0.11, USL 0.11, NBM 0.10, HRRR 0.10, RRFS 0.08 (no track record yet: USL) (using parent's track record: ENS from IFS)
- Precip in weights: NBM 0.16, IFS_HRES 0.14, GFS 0.13, USL 0.13, ENS 0.13, GFS_MOS 0.12, RRFS 0.10, HRRR 0.09 (no track record yet: USL) (using parent's track record: ENS from IFS)

## Ensemble spread (target day)

| Ensemble | Members | Variable | p10 | p25 | Median | p75 | p90 | Mean |
| --- | --- | --- | --: | --: | --: | --: | --: | --: |
| ENS | 51 | High °F | 43.2 | 43.5 | 44.0 | 44.2 | 44.5 | 43.9 |
| ENS | 51 | Low °F | 30.7 | 31.3 | 32.0 | 32.5 | 33.2 | 31.9 |
| ENS | 51 | Wind kt | 4.7 | 5.2 | 5.7 | 6.2 | 6.9 | 5.7 |
| ENS | 51 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 |
| GEFS | 31 | High °F | 41.5 | 42.1 | 42.5 | 43.0 | 43.2 | 42.5 |
| GEFS | 31 | Low °F | 34.4 | 34.6 | 34.9 | 35.3 | 35.7 | 35.0 |
| GEFS | 31 | Wind kt | 6.4 | 6.6 | 6.8 | 7.3 | 7.6 | 7.0 |
| GEFS | 31 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| HRRRCAST | 18 | Precip in | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 |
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
| GFS_MOS | GFS MOS P06 | 1% | 1% | 2% | 0% | 2% to 4% | — |
| NBM | NBS P06 | 2% | 1% | 1% | 2% | 2% to 6% | — |
| ENS | member fraction | 0% | 0% | 0% | 0% | 0% | — |
| GEFS | member fraction | 0% | 0% | 0% | 0% | 0% | — |
| HRRRCAST | member fraction | — | — | — | — | 6% | — |
| REFS | member fraction | — | — | — | — | 0% | — |
| NBM_QMD | NBM QMD | 0% | 0% | 0% | 0% | 1% | — |

## Hourly guidance through the target day

Each model's values at each valid time (UTC; local time alongside). HRRR, RRFS, IFS_HRES, USL and the ensembles are hourly, IFS, GFS, GFS_MOS and NBM 3-hourly; ENS and GEFS are ensemble means. Blank = no value at that hour. Hourly temperatures can miss the true high/low between output times; the guidance table's daily values (which also use interval max/min fields where available) are what get scored.

Dewpoint and relative humidity (context, not scored): the models' 2 m dewpoint (GFS_MOS, NBM and USL from their own guidance; ENS and GEFS the mean of their members). Moist air (a high dewpoint) slows the overnight cooling, and the low rarely falls far below the evening dewpoint on a calm night; RH near 100% means fog or low cloud is possible.

Cloud cover (context, not scored): total cloud cover from each model's own output; GFS_MOS gives categories (clear 0, few 19, scattered 44, broken 75, overcast 100) and the ensembles the mean of their members. * = averaged over the preceding interval rather than instantaneous. Clouds overnight hold the low up; clouds by day hold the high down.

Temperature (°F):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 36.4 | 37.2 | 41.0 | 37.4 | 39.6 | 35.0 | 34.0 | 36.0 | 37.7 | 38.1 |
| 12-01 07Z | Tue 02:00 | 36.4 | 36.9 |  | 36.6 |  |  |  | 35.0 | 36.9 | 37.6 |
| 12-01 08Z | Tue 03:00 | 36.4 | 36.4 |  | 36.0 |  |  |  | 35.0 | 36.0 | 37.1 |
| 12-01 09Z | Tue 04:00 | 36.5 | 37.0 | 40.1 | 35.6 | 37.7 | 34.0 | 32.0 | 34.0 | 35.0 | 36.6 |
| 12-01 10Z | Tue 05:00 | 35.9 | 37.2 |  | 34.5 |  |  |  | 33.0 | 33.7 | 36.0 |
| 12-01 11Z | Tue 06:00 | 35.6 | 37.1 |  | 33.6 |  |  |  | 32.0 | 32.3 | 35.3 |
| 12-01 12Z | Tue 07:00 | 35.5 | 36.9 | 38.5 | 32.5 | 36.3 | 34.0 | 30.0 | 31.0 | 32.1 | 35.0 |
| 12-01 13Z | Tue 08:00 | 35.2 | 37.1 |  | 32.3 |  |  |  | 31.0 | 33.9 | 35.4 |
| 12-01 14Z | Tue 09:00 | 35.7 | 37.5 |  | 34.4 |  |  |  | 33.0 | 37.0 | 36.2 |
| 12-01 15Z | Tue 10:00 | 36.6 | 38.0 | 39.3 | 38.0 | 38.2 | 40.0 | 36.0 | 36.0 | 39.6 | 37.2 |
| 12-01 16Z | Tue 11:00 | 36.8 | 38.6 |  | 40.6 |  |  |  | 39.0 | 41.3 | 38.6 |
| 12-01 17Z | Tue 12:00 | 37.1 | 39.1 |  | 41.9 |  |  |  | 40.0 | 42.7 | 40.2 |
| 12-01 18Z | Tue 13:00 | 37.3 | 39.2 | 42.1 | 42.5 | 42.6 | 44.0 | 41.0 | 41.0 | 43.5 | 41.5 |
| 12-01 19Z | Tue 14:00 | 37.2 | 39.4 |  | 42.6 |  |  |  | 42.0 | 43.9 | 42.1 |
| 12-01 20Z | Tue 15:00 | 37.4 | 39.8 |  | 42.5 |  |  |  | 43.0 | 43.7 | 42.4 |
| 12-01 21Z | Tue 16:00 | 37.5 | 40.0 | 43.1 | 42.3 | 44.2 | 44.0 | 41.0 | 42.0 | 42.8 | 42.4 |
| 12-01 22Z | Tue 17:00 | 37.6 | 39.2 |  | 38.8 |  |  |  | 40.0 | 40.9 | 41.8 |
| 12-01 23Z | Tue 18:00 | 37.6 | 38.9 |  | 36.8 |  |  |  | 39.0 | 38.3 | 40.9 |
| 12-02 00Z | Tue 19:00 | 36.9 | 38.5 | 41.0 | 35.1 | 42.3 | 41.0 | 35.0 | 38.0 | 36.3 | 40.2 |
| 12-02 01Z | Tue 20:00 | 36.8 | 36.8 |  | 34.3 |  |  |  | 36.0 | 35.4 | 39.6 |
| 12-02 02Z | Tue 21:00 | 36.9 | 35.4 |  | 33.9 |  |  |  | 35.0 | 35.0 | 39.3 |
| 12-02 03Z | Tue 22:00 | 36.3 | 33.8 | 38.7 | 33.8 | 40.2 | 40.0 | 33.0 | 34.0 | 34.7 | 38.9 |
| 12-02 04Z | Tue 23:00 | 35.8 | 35.3 |  | 33.4 |  |  |  | 33.0 | 34.3 | 38.4 |
| 12-02 05Z | Wed 00:00 | 35.0 | 36.5 |  | 33.8 |  |  |  | 34.0 | 33.9 | 37.9 |
| 12-02 06Z | Wed 01:00 | 35.6 | 37.0 | 38.2 | 33.4 | 39.3 | 38.0 | 32.0 | 34.0 | 33.6 | 37.5 |

Dewpoint (°F):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 34.1 | 32.8 | 33.7 | 30.2 | 29.9 | 28.0 | 29.0 | 30.0 | 31.7 | 28.8 |
| 12-01 07Z | Tue 02:00 | 34.7 | 32.5 |  | 31.4 |  |  |  | 30.0 | 31.7 | 28.7 |
| 12-01 08Z | Tue 03:00 | 34.4 | 32.8 |  | 31.6 |  |  |  | 29.0 | 31.6 | 28.6 |
| 12-01 09Z | Tue 04:00 | 34.8 | 34.0 | 34.5 | 31.1 | 29.3 | 27.0 | 28.0 | 29.0 | 31.3 | 28.5 |
| 12-01 10Z | Tue 05:00 | 33.6 | 34.8 |  | 30.4 |  |  |  | 28.0 | 30.7 | 28.4 |
| 12-01 11Z | Tue 06:00 | 33.1 | 33.6 |  | 29.8 |  |  |  | 27.0 | 29.9 | 28.4 |
| 12-01 12Z | Tue 07:00 | 32.9 | 33.1 | 34.1 | 29.2 | 28.8 | 28.0 | 27.0 | 27.0 | 29.4 | 28.4 |
| 12-01 13Z | Tue 08:00 | 31.5 | 34.5 |  | 29.0 |  |  |  | 27.0 | 29.5 | 28.5 |
| 12-01 14Z | Tue 09:00 | 31.8 | 31.4 |  | 30.4 |  |  |  | 28.0 | 29.7 | 28.8 |
| 12-01 15Z | Tue 10:00 | 31.6 | 30.2 | 32.9 | 30.2 | 28.7 | 30.0 | 30.0 | 29.0 | 29.6 | 28.9 |
| 12-01 16Z | Tue 11:00 | 31.8 | 31.1 |  | 29.1 |  |  |  | 29.0 | 29.5 | 29.0 |
| 12-01 17Z | Tue 12:00 | 32.0 | 31.0 |  | 28.2 |  |  |  | 30.0 | 29.5 | 29.0 |
| 12-01 18Z | Tue 13:00 | 32.6 | 31.3 | 29.7 | 28.3 | 28.7 | 30.0 | 29.0 | 30.0 | 29.7 | 29.0 |
| 12-01 19Z | Tue 14:00 | 33.4 | 31.7 |  | 28.6 |  |  |  | 30.0 | 30.1 | 29.3 |
| 12-01 20Z | Tue 15:00 | 33.7 | 32.1 |  | 29.2 |  |  |  | 31.0 | 30.7 | 29.8 |
| 12-01 21Z | Tue 16:00 | 33.7 | 32.5 | 30.3 | 30.3 | 29.8 | 30.0 | 29.0 | 31.0 | 31.2 | 30.3 |
| 12-01 22Z | Tue 17:00 | 34.6 | 33.9 |  | 31.4 |  |  |  | 31.0 | 31.8 | 30.7 |
| 12-01 23Z | Tue 18:00 | 35.4 | 34.2 |  | 31.2 |  |  |  | 31.0 | 31.9 | 30.9 |
| 12-02 00Z | Tue 19:00 | 35.5 | 34.1 | 34.8 | 30.8 | 31.3 | 31.0 | 30.0 | 31.0 | 31.8 | 31.2 |
| 12-02 01Z | Tue 20:00 | 34.2 | 33.6 |  | 30.6 |  |  |  | 30.0 | 31.5 | 31.4 |
| 12-02 02Z | Tue 21:00 | 35.0 | 33.2 |  | 30.3 |  |  |  | 29.0 | 31.3 | 31.5 |
| 12-02 03Z | Tue 22:00 | 35.0 | 32.6 | 34.6 | 30.3 | 31.9 | 30.0 | 29.0 | 29.0 | 31.1 | 31.6 |
| 12-02 04Z | Tue 23:00 | 34.6 | 33.2 |  | 30.1 |  |  |  | 28.0 | 30.9 | 31.7 |
| 12-02 05Z | Wed 00:00 | 33.7 | 33.7 |  | 30.6 |  |  |  | 29.0 | 30.8 | 31.6 |
| 12-02 06Z | Wed 01:00 | 33.9 | 34.1 | 34.0 | 30.2 | 32.4 | 30.0 | 29.0 | 29.0 | 30.6 | 31.6 |

Relative humidity (%), from each model's temperature and dewpoint (ensembles: the mean of their members' RH):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 91 | 84 | 75 | 75 | 68 | 75 | 82 | 79 | 79 | 69 |
| 12-01 07Z | Tue 02:00 | 93 | 84 |  | 81 |  |  |  | 82 | 81 | 70 |
| 12-01 08Z | Tue 03:00 | 92 | 87 |  | 84 |  |  |  | 79 | 84 | 71 |
| 12-01 09Z | Tue 04:00 | 93 | 89 | 80 | 84 | 71 | 75 | 85 | 82 | 86 | 72 |
| 12-01 10Z | Tue 05:00 | 91 | 91 |  | 85 |  |  |  | 82 | 89 | 74 |
| 12-01 11Z | Tue 06:00 | 91 | 87 |  | 86 |  |  |  | 82 | 91 | 76 |
| 12-01 12Z | Tue 07:00 | 90 | 86 | 84 | 87 | 74 | 78 | 88 | 85 | 90 | 77 |
| 12-01 13Z | Tue 08:00 | 86 | 90 |  | 87 |  |  |  | 85 | 84 | 76 |
| 12-01 14Z | Tue 09:00 | 86 | 78 |  | 85 |  |  |  | 82 | 75 | 74 |
| 12-01 15Z | Tue 10:00 | 82 | 73 | 78 | 73 | 68 | 67 | 79 | 75 | 67 | 72 |
| 12-01 16Z | Tue 11:00 | 82 | 74 |  | 63 |  |  |  | 67 | 63 | 68 |
| 12-01 17Z | Tue 12:00 | 82 | 72 |  | 58 |  |  |  | 67 | 59 | 64 |
| 12-01 18Z | Tue 13:00 | 83 | 73 | 61 | 57 | 58 | 58 | 62 | 65 | 58 | 61 |
| 12-01 19Z | Tue 14:00 | 86 | 74 |  | 57 |  |  |  | 62 | 58 | 60 |
| 12-01 20Z | Tue 15:00 | 86 | 74 |  | 59 |  |  |  | 62 | 60 | 61 |
| 12-01 21Z | Tue 16:00 | 86 | 74 | 60 | 62 | 57 | 58 | 62 | 65 | 63 | 62 |
| 12-01 22Z | Tue 17:00 | 89 | 81 |  | 75 |  |  |  | 70 | 70 | 64 |
| 12-01 23Z | Tue 18:00 | 92 | 83 |  | 80 |  |  |  | 73 | 78 | 67 |
| 12-02 00Z | Tue 19:00 | 95 | 84 | 78 | 84 | 65 | 67 | 82 | 76 | 84 | 70 |
| 12-02 01Z | Tue 20:00 | 90 | 88 |  | 86 |  |  |  | 79 | 86 | 72 |
| 12-02 02Z | Tue 21:00 | 93 | 92 |  | 87 |  |  |  | 79 | 86 | 74 |
| 12-02 03Z | Tue 22:00 | 95 | 95 | 85 | 87 | 72 | 67 | 85 | 82 | 86 | 75 |
| 12-02 04Z | Tue 23:00 | 95 | 92 |  | 88 |  |  |  | 82 | 87 | 77 |
| 12-02 05Z | Wed 00:00 | 95 | 89 |  | 88 |  |  |  | 82 | 88 | 78 |
| 12-02 06Z | Wed 01:00 | 93 | 89 | 85 | 88 | 76 | 73 | 89 | 82 | 89 | 79 |

Wind speed (kt) at the hour:

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 5.6 | 5.2 | 8.2 | 4.8 | 7.4 | 5.0 | 5.0 | 7.0 | 5.1 | 6.4 |
| 12-01 07Z | Tue 02:00 | 4.9 | 5.2 |  | 4.8 |  |  |  | 7.0 | 4.7 | 6.0 |
| 12-01 08Z | Tue 03:00 | 4.7 | 2.7 |  | 5.4 |  |  |  | 7.0 | 4.2 | 5.5 |
| 12-01 09Z | Tue 04:00 | 4.4 | 2.6 | 6.0 | 4.5 | 5.7 | 4.0 | 5.0 | 6.0 | 3.7 | 5.1 |
| 12-01 10Z | Tue 05:00 | 5.3 | 2.8 |  | 5.2 |  |  |  | 6.0 | 3.5 | 4.8 |
| 12-01 11Z | Tue 06:00 | 4.8 | 4.2 |  | 4.9 |  |  |  | 6.0 | 3.4 | 4.9 |
| 12-01 12Z | Tue 07:00 | 4.6 | 4.8 | 6.4 | 4.5 | 5.6 | 4.0 | 4.0 | 6.0 | 3.3 | 5.1 |
| 12-01 13Z | Tue 08:00 | 5.1 | 2.7 |  | 4.6 |  |  |  | 6.0 | 3.1 | 5.2 |
| 12-01 14Z | Tue 09:00 | 4.5 | 4.5 |  | 4.2 |  |  |  | 6.0 | 2.9 | 5.4 |
| 12-01 15Z | Tue 10:00 | 4.6 | 4.8 | 5.7 | 2.6 | 5.6 | 5.0 | 4.0 | 6.0 | 2.8 | 5.4 |
| 12-01 16Z | Tue 11:00 | 5.5 | 5.3 |  | 2.2 |  |  |  | 6.0 | 2.9 | 5.2 |
| 12-01 17Z | Tue 12:00 | 5.4 | 5.1 |  | 2.1 |  |  |  | 6.0 | 3.2 | 4.9 |
| 12-01 18Z | Tue 13:00 | 3.9 | 4.9 | 1.2 | 2.3 | 5.6 | 6.0 | 5.0 | 7.0 | 3.4 | 4.6 |
| 12-01 19Z | Tue 14:00 | 4.0 | 4.6 |  | 2.2 |  |  |  | 6.0 | 3.3 | 4.1 |
| 12-01 20Z | Tue 15:00 | 4.0 | 3.4 |  | 2.3 |  |  |  | 6.0 | 3.2 | 3.8 |
| 12-01 21Z | Tue 16:00 | 3.6 | 2.5 | 1.5 | 2.5 | 4.7 | 5.0 | 5.0 | 6.0 | 3.2 | 3.7 |
| 12-01 22Z | Tue 17:00 | 3.6 | 3.0 |  | 2.1 |  |  |  | 6.0 | 3.3 | 4.1 |
| 12-01 23Z | Tue 18:00 | 1.1 | 3.6 |  | 3.2 |  |  |  | 6.0 | 3.6 | 4.5 |
| 12-02 00Z | Tue 19:00 | 2.7 | 3.8 | 4.7 | 3.6 | 6.0 | 5.0 | 5.0 | 6.0 | 4.0 | 5.0 |
| 12-02 01Z | Tue 20:00 | 5.4 | 3.3 |  | 4.5 |  |  |  | 6.0 | 4.3 | 5.4 |
| 12-02 02Z | Tue 21:00 | 5.0 | 2.9 |  | 4.8 |  |  |  | 6.0 | 4.6 | 5.8 |
| 12-02 03Z | Tue 22:00 | 3.6 | 3.0 | 5.2 | 4.9 | 6.4 | 5.0 | 5.0 | 6.0 | 4.9 | 6.2 |
| 12-02 04Z | Tue 23:00 | 3.0 | 2.2 |  | 5.3 |  |  |  | 6.0 | 5.1 | 6.4 |
| 12-02 05Z | Wed 00:00 | 3.6 | 2.6 |  | 5.6 |  |  |  | 7.0 | 5.2 | 6.4 |
| 12-02 06Z | Wed 01:00 | 4.1 | 2.5 | 6.1 | 5.4 | 7.1 | 5.0 | 6.0 | 7.0 | 5.3 | 6.5 |

Precipitation (in), accumulated since the start of the day (06Z):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 12-01 07Z | Tue 02:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 08Z | Tue 03:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 09Z | Tue 04:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-01 10Z | Tue 05:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 11Z | Tue 06:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 12Z | Tue 07:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 12-01 13Z | Tue 08:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 14Z | Tue 09:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 15Z | Tue 10:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-01 16Z | Tue 11:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 17Z | Tue 12:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 18Z | Tue 13:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-01 19Z | Tue 14:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 20Z | Tue 15:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 21Z | Tue 16:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-01 22Z | Tue 17:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-01 23Z | Tue 18:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-02 00Z | Tue 19:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-02 01Z | Tue 20:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-02 02Z | Tue 21:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-02 03Z | Tue 22:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |
| 12-02 04Z | Tue 23:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-02 05Z | Wed 00:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | -0.00 | 0.00 |
| 12-02 06Z | Wed 01:00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 |

Total cloud cover (%):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-01 06Z | Tue 01:00 | 100 | 99 | 100 | 59 | 19 | 19 | 83 | 67 | 55 | 84 |
| 12-01 07Z | Tue 02:00 | 100 | 83 |  | 48 |  |  | 76 | 54 | 58 | 82 |
| 12-01 08Z | Tue 03:00 | 100 | 75 |  | 66 |  |  | 66 | 41 | 64 | 78 |
| 12-01 09Z | Tue 04:00 | 100 | 100 | 100 | 63 | 70 | 0 | 78 | 32 | 64 | 73 |
| 12-01 10Z | Tue 05:00 | 100 | 99 |  | 52 |  |  | 79 | 30 | 50 | 68 |
| 12-01 11Z | Tue 06:00 | 100 | 94 |  | 44 |  |  | 77 | 35 | 29 | 62 |
| 12-01 12Z | Tue 07:00 | 100 | 97 | 98 | 31 | 5 | 19 | 73 | 43 | 21 | 56 |
| 12-01 13Z | Tue 08:00 | 100 | 99 |  | 66 |  |  | 62 | 53 | 40 | 47 |
| 12-01 14Z | Tue 09:00 | 100 | 72 |  | 97 |  |  | 55 | 62 | 70 | 39 |
| 12-01 15Z | Tue 10:00 | 100 | 100 | 100 | 99 | 100 | 19 | 75 | 70 | 94 | 38 |
| 12-01 16Z | Tue 11:00 | 100 | 100 |  | 95 |  |  | 64 | 75 | 97 | 54 |
| 12-01 17Z | Tue 12:00 | 100 | 100 |  | 100 |  |  | 83 | 80 | 98 | 77 |
| 12-01 18Z | Tue 13:00 | 100 | 100 | 100 | 100 | 100 | 19 | 89 | 85 | 98 | 94 |
| 12-01 19Z | Tue 14:00 | 100 | 100 |  | 100 |  |  | 74 | 90 | 93 | 96 |
| 12-01 20Z | Tue 15:00 | 100 | 100 |  | 49 |  |  | 79 | 95 | 85 | 93 |
| 12-01 21Z | Tue 16:00 | 100 | 100 | 97 | 97 | 100 | 19 | 73 | 100 | 77 | 91 |
| 12-01 22Z | Tue 17:00 | 100 | 100 |  | 68 |  |  | 83 | 100 | 60 | 92 |
| 12-01 23Z | Tue 18:00 | 100 | 100 |  | 0 |  |  | 71 | 100 | 40 | 92 |
| 12-02 00Z | Tue 19:00 | 65 | 100 | 0 | 0 | 79 | 75 | 63 | 100 | 27 | 91 |
| 12-02 01Z | Tue 20:00 | 100 | 62 |  | 10 |  |  |  | 86 | 27 | 88 |
| 12-02 02Z | Tue 21:00 | 100 | 24 |  | 95 |  |  |  | 63 | 33 | 83 |
| 12-02 03Z | Tue 22:00 | 100 | 44 | 69 | 12 | 100 | 75 | 48 | 47 | 35 | 77 |
| 12-02 04Z | Tue 23:00 | 100 | 60 |  | 20 |  |  |  | 47 | 27 | 65 |
| 12-02 05Z | Wed 00:00 | 100 | 91 |  | 2 |  |  |  | 56 | 16 | 50 |
| 12-02 06Z | Wed 01:00 | 97 | 100 | 0 | 0 | 5 | 0 | 59 | 59 | 7 | 36 |

## Track record this period

Since 2026-11-08 at KCLE (forecast - observed, so negative bias = too cold / too light / too dry). Bias and MAE are decay-weighted toward recent days (half-lives: High °F 9 d, Low °F 9 d, Wind kt 18 d, Precip in 12 d). Days before 2026-12-01 are hindcasts (model runs from 23Z the evening before, as they would have been submitted). Sorted best first by mean error points per day.

| Model | Days | Pts/day | Bias high | Bias low | Bias wind | Bias precip | MAE high | MAE low | MAE wind | MAE precip |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| CONSENSUS | 22 | 7.0 | +0.0 | -0.4 | -0.5 | +0.03 | 1.8 | 2.7 | 1.6 | 0.08 |
| NBM | 22 | 8.4 | -0.5 | -0.8 | -3.9 | -0.03 | 2.2 | 3.0 | 4.0 | 0.07 |
| IFS_HRES | 22 | 9.5 | -2.2 | +1.3 | -5.5 | +0.04 | 2.3 | 2.6 | 5.5 | 0.07 |
| RRFS | 22 | 9.7 | -1.8 | +0.8 | -4.7 | +0.03 | 2.2 | 2.6 | 5.0 | 0.11 |
| HRRR | 22 | 9.8 | -1.5 | +0.7 | -3.7 | +0.07 | 2.3 | 2.7 | 4.1 | 0.12 |
| GFS_MOS | 22 | 9.8 | +2.9 | +1.8 | -3.3 | +0.01 | 2.9 | 3.0 | 3.8 | 0.09 |
| GFS | 22 | 11.8 | -0.8 | +6.1 | -1.4 | +0.02 | 2.7 | 6.1 | 1.7 | 0.08 |
| IFS | 22 | 12.4 | -1.7 | +5.3 | -2.0 | +0.04 | 3.1 | 5.3 | 2.7 | 0.09 |

## Daily verification (all 22 days this period)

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

## Clouds (context only, not scored)

Each scored run's total cloud cover vs the observed cloud cover, in percentage points (forecast - observed: negative = too clear, positive = too cloudy). Night = the dark hours from 06Z to sunrise, which drive the low; day = sun up, which drives the high. Observed = METAR sky cover (highest layer: FEW 19%, SCT 44%, BKN 75%, OVC 100%); automated stations see clouds only up to 12,000 ft. GOES = the satellite's cloud fraction within 15 km over the same hours (GOES Clear Sky Mask). Day errors are against the METAR value; night observed (and its errors) = 70% METAR + 30% GOES, since the two often disagree at night. At night the satellite mask relies on infrared and often misses low stratus and fog. — = no data (e.g. a station outage, or a model without a cloud forecast). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 22 | +8 | 24 | +4 | 9 |
| RRFS | 22 | +0 | 18 | -12 | 17 |
| IFS | 22 | +5 | 18 | +0 | 8 |
| IFS_HRES | 22 | +6 | 15 | -3 | 10 |
| GFS | 22 | +8 | 16 | -4 | 17 |
| GFS_MOS | 22 | -10 | 18 | -13 | 19 |
| NBM | 22 | -1 | 14 | -14 | 15 |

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

## Dewpoint (context only, not scored)

Each scored run's 2 m dewpoint vs the observed dewpoint, in °F (forecast - observed: positive = too moist, negative = too dry), averaged over the same night (06Z to sunrise, drives the low) and day (sun up, drives the high) hours as the cloud section. Observed = the METAR nearest each hour; models are interpolated to every hour. A model that runs too moist at night tends to hold its low too warm, too dry to drop it too far. — = no data (the ensembles and USL only from when their dewpoints were kept). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 22 | +1.9 | 1.9 | +1.2 | 1.8 |
| RRFS | 22 | +1.9 | 2.3 | +2.0 | 2.3 |
| IFS | 22 | +4.4 | 4.4 | +3.5 | 3.5 |
| IFS_HRES | 22 | +1.7 | 2.1 | +1.7 | 2.0 |
| GFS | 22 | +1.8 | 1.9 | +0.5 | 1.4 |
| GFS_MOS | 22 | +0.4 | 1.5 | +0.4 | 1.2 |
| NBM | 22 | +0.3 | 1.3 | +1.1 | 1.5 |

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

## Today so far (2026-11-30, through 2026-11-30T22:51Z)

This is the day in progress (not the target day), scored against the runs submitted before its deadline. Observed so far: high 46.9 °F, low 39.0 °F, max wind 20 kt, precip 0.28" (17 hourly obs).

Temp bias/MAE are over the hourly obs so far. High/low columns show the model's daily value and (in brackets) its difference from the observed extreme so far; "pending" means the model's expected time of that extreme hasn't passed, so the observed value can still change.

| Model | Run | Temp bias | Temp MAE | High (err) | Low (err) | Wind bias | Precip so far | Precip err |
| --- | --- | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 29/18Z | -0.6 | 0.7 | 47 (+0) | 36 (-3) pending | +0.2 | 0.25 | -0.03 |
| RRFS | 29/18Z | +0.0 | 0.6 | 47 (+0) | 37 (-2) pending | -1.5 | 0.24 | -0.04 |
| IFS | 29/12Z | +2.3 | 2.3 | 48 (+2) | 41 (+2) | +2.5 | 0.15 | -0.13 |
| IFS_HRES | 29/12Z | +0.3 | 0.8 | 46 (-1) | 36 (-3) pending | -1.6 | 0.17 | -0.12 |
| GFS | 29/18Z | +1.1 | 1.1 | 48 (+1) | 39 (+0) | +2.0 | 0.14 | -0.14 |
| GFS_MOS | 29/18Z | +1.9 | 2.0 | 49 (+2) | 35 (-4) pending | +1.1 | — | — |
| NBM | 29/23Z | -0.6 | 1.1 | 46 (-1) | 34 (-5) pending | +0.8 | — | — |

## Clouds so far today (2026-11-30, observed vs forecast)

Cloud cover (%) each hour of the day in progress. GOES = satellite cloud fraction within 15 km of the station (GOES-19 Clear Sky Mask, the scan nearest the top of the hour); at night it relies on infrared and often misses low stratus and fog, so trust METAR then. METAR = the station's sky cover (highest layer: FEW 19, SCT 44, BKN 75, OVC 100; automated stations see only up to 12,000 ft), from the report nearest the hour. Model columns are the runs submitted for today (* = averaged over the preceding interval). Context only, not scored.

| UTC | Local (EST) | GOES | METAR | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-30 06Z | Mon 01:00 | 100 |  | 100 | 100 | 100 | 100 | 100 | 100 | 93 |
| 11-30 07Z | Mon 02:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 93 |
| 11-30 08Z | Mon 03:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 94 |
| 11-30 09Z | Mon 04:00 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 94 |
| 11-30 10Z | Mon 05:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 93 |
| 11-30 11Z | Mon 06:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 94 |
| 11-30 12Z | Mon 07:00 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 93 |
| 11-30 13Z | Mon 08:00 | 100 | 100 | 100 | 100 |  | 99 |  |  | 92 |
| 11-30 14Z | Mon 09:00 | 100 | 100 | 100 | 99 |  | 72 |  |  | 91 |
| 11-30 15Z | Mon 10:00 | 100 | 100 | 37 | 70 | 6 | 20 | 100 | 100 | 65 |
| 11-30 16Z | Mon 11:00 | 100 | 100 | 13 | 33 |  | 43 |  |  | 60 |
| 11-30 17Z | Mon 12:00 | 100 | 100 | 26 | 27 |  | 98 |  |  | 60 |
| 11-30 18Z | Mon 13:00 | 100 | 100 | 30 | 67 | 100 | 100 | 98 | 100 | 77 |
| 11-30 19Z | Mon 14:00 | 100 | 100 | 100 | 71 |  | 100 |  |  | 81 |
| 11-30 20Z | Mon 15:00 | 100 | 100 | 100 | 73 |  | 100 |  |  | 79 |
| 11-30 21Z | Mon 16:00 | 100 | 100 | 100 | 41 | 100 | 100 | 63 | 75 | 68 |
| 11-30 22Z | Mon 17:00 | 100 | 100 | 100 | 70 |  | 100 |  |  | 72 |
| 11-30 23Z | Mon 18:00 | 100 | 100 | 100 | 68 |  | 98 |  |  | 71 |

## Dewpoint so far today (2026-11-30, observed vs forecast)

Observed dewpoint (°F) and RH (%) from the METAR nearest each hour, against the dewpoint of the runs submitted for today. Bias so far = forecast - observed over the hours both have (positive = too moist). A model running too moist often runs its low too warm, too dry its low too cold. Context only, not scored.

| UTC | Local (EST) | Obs Td | Obs RH | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-30 07Z | Mon 02:00 | 45.0 | 93 | 46.2 | 46.4 |  | 45.6 |  |  |  |
| 11-30 08Z | Mon 03:00 | 44.1 | 93 | 44.9 | 45.8 |  | 44.6 |  |  |  |
| 11-30 09Z | Mon 04:00 | 42.1 | 90 | 43.0 | 43.2 | 43.1 | 43.3 | 41.4 | 42.0 | 43.0 |
| 11-30 10Z | Mon 05:00 | 41.0 | 89 | 42.6 | 41.5 |  | 42.2 |  |  |  |
| 11-30 11Z | Mon 06:00 | 37.9 | 82 | 41.3 | 40.5 |  | 40.6 |  |  |  |
| 11-30 12Z | Mon 07:00 | 35.1 | 76 | 38.8 | 39.1 | 40.6 | 38.8 | 39.2 | 37.0 | 39.0 |
| 11-30 13Z | Mon 08:00 | 36.0 | 79 | 35.7 | 37.2 |  | 36.1 |  |  |  |
| 11-30 14Z | Mon 09:00 | 34.0 | 82 | 34.7 | 35.1 |  | 31.6 |  |  |  |
| 11-30 15Z | Mon 10:00 | 28.9 | 65 | 33.2 | 33.2 | 34.0 | 30.4 | 29.8 | 35.0 | 34.0 |
| 11-30 16Z | Mon 11:00 | 30.0 | 65 | 32.4 | 32.0 |  | 29.2 |  |  |  |
| 11-30 17Z | Mon 12:00 | 28.9 | 62 | 32.1 | 31.9 |  | 28.9 |  |  |  |
| 11-30 18Z | Mon 13:00 | 28.9 | 62 | 31.8 | 33.4 | 32.4 | 29.3 | 28.7 | 33.0 | 31.0 |
| 11-30 19Z | Mon 14:00 | 28.0 | 60 | 32.2 | 32.9 |  | 29.6 |  |  |  |
| 11-30 20Z | Mon 15:00 | 28.0 | 60 | 33.6 | 33.2 |  | 28.9 |  |  |  |
| 11-30 21Z | Mon 16:00 | 28.0 | 62 | 34.1 | 32.3 | 31.8 | 28.0 | 29.0 | 30.0 | 29.0 |
| 11-30 22Z | Mon 17:00 | 28.0 | 64 | 34.7 | 33.1 |  | 28.9 |  |  |  |
| 11-30 23Z | Mon 18:00 | 28.0 | 64 | 34.7 | 32.0 |  | 29.1 |  |  |  |
| Bias so far |  |  |  | +3.2 | +3.0 | +3.8 | +0.8 | +1.0 | +2.8 | +2.6 |

## Newest runs vs obs so far today (2026-11-30)

The runs that have come out since today's deadline (HRRR, RRFS, IFS, GFS, GFS_MOS, NBM; fetched 2026-11-30 23:51Z), against the METAR nearest each hour since each run's first valid time. These runs are not scored for today; use them to judge whether the newest guidance has the current pattern right before trusting what it says for the target day. A run already a few degrees off a few hours in usually stays off. Compare its bias with the submitted run of the same model over the same hours: if the newest run is no better, its change for the target day deserves less weight. Text guidance (GFS_MOS, NBM) often starts after the last report, so it has no hours to compare yet.

How each run is doing so far (forecast - observed; Hours = hours compared). Cloud bias is in percentage points against the METAR sky cover. Precip = the run's total since its first valid time / what was observed over the same span:

| Model | Run | From | Hours | Temp bias | Temp MAE | Submitted run temp bias | Td bias | Wind bias | Cloud bias | Precip fcst / obs |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 30/18Z | 19Z | 5 | -0.7 | 0.7 | -0.9 | +4.7 | -1.4 | +0 | 0.00 / 0.00 |
| RRFS | 30/18Z | 19Z | 5 | -0.6 | 0.6 | -0.7 | +3.0 | -1.7 | -35 | 0.00 / 0.00 |
| IFS | 30/12Z | 15Z | 3 | +2.2 | 2.2 | +2.3 | +3.9 | +3.7 | -4 | 0.00 / 0.00 |
| GFS | 30/18Z | 21Z | 1 | +2.0 | 2.0 | +2.2 | +1.0 | +2.4 | -32 | 0.00 / 0.00 |
| GFS_MOS | 30/18Z | 00Z | 0 | — | — | — | — | — | — | — |
| NBM | 30/22Z | 03Z | 0 | — | — | — | — | — | — | — |

Rest of today (after the last report to 06Z; hourly values, so 3-hourly guidance can miss the true extreme). Day high/low = the run's extreme for the rest of the day combined with the observed high 46.9 / low 39.0 °F so far:

| Model | Run | Hours left | Max T | Min T | Max wind | Day high | Day low |
| --- | --- | --: | --: | --: | --: | --: | --: |
| HRRR | 30/18Z | 7 | 37.0 | 36.4 | 7.6 | 46.9 | 36.4 |
| RRFS | 30/18Z | 7 | 37.9 | 37.0 | 5.7 | 46.9 | 37.0 |
| IFS | 30/12Z | 3 | 43.2 | 41.0 | 10.3 | 46.9 | 39.0 |
| GFS | 30/18Z | 3 | 41.7 | 39.6 | 9.4 | 46.9 | 39.0 |
| GFS_MOS | 30/18Z | 3 | 39.0 | 35.0 | 7.0 | 46.9 | 35.0 |
| NBM | 30/22Z | 2 | 36.0 | 34.0 | 5.0 | 46.9 | 34.0 |

Hour by hour (°F, kt; obs blank after the last report):

| UTC | Local (EST) | Obs T | Obs Td | Obs wind | HRRR T | HRRR Td | HRRR wind | RRFS T | RRFS Td | RRFS wind | IFS T | IFS Td | IFS wind | GFS T | GFS Td | GFS wind | GFS_MOS T | GFS_MOS Td | GFS_MOS wind | NBM T | NBM Td | NBM wind |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-30 15Z | Mon 10:00 | 39.9 | 28.9 | 12 |  |  |  |  |  |  | 42.9 | 32.9 | 16 |  |  |  |  |  |  |  |  |  |
| 11-30 16Z | Mon 11:00 | 41.0 | 30.0 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 11-30 17Z | Mon 12:00 | 41.0 | 28.9 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 11-30 18Z | Mon 13:00 | 41.0 | 28.9 | 9 |  |  |  |  |  |  | 42.2 | 32.0 | 14 |  |  |  |  |  |  |  |  |  |
| 11-30 19Z | Mon 14:00 | 41.0 | 28.0 | 14 | 40.9 | 31.7 | 9 | 40.9 | 30.0 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |
| 11-30 20Z | Mon 15:00 | 41.0 | 28.0 | 9 | 40.6 | 31.8 | 9 | 40.6 | 31.2 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |
| 11-30 21Z | Mon 16:00 | 39.9 | 28.0 | 9 | 39.3 | 33.2 | 8 | 39.4 | 30.8 | 8 | 42.2 | 32.5 | 12 | 41.9 | 29.0 | 11 |  |  |  |  |  |  |
| 11-30 22Z | Mon 17:00 | 39.0 | 28.0 | 7 | 38.2 | 33.9 | 7 | 38.3 | 31.1 | 7 |  |  |  |  |  |  |  |  |  |  |  |  |
| 11-30 23Z | Mon 18:00 | 39.0 | 28.0 | 9 | 37.2 | 33.0 | 7 | 37.7 | 31.9 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 00Z | Mon 19:00 |  |  |  | 36.5 | 33.0 | 8 | 37.9 | 32.8 | 5 | 43.2 | 31.9 | 10 | 41.7 | 29.1 | 9 | 39.0 | 29.0 | 7 |  |  |  |
| 12-01 01Z | Mon 20:00 |  |  |  | 37.0 | 33.4 | 6 | 37.9 | 32.6 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 02Z | Mon 21:00 |  |  |  | 36.8 | 33.5 | 6 | 37.7 | 32.5 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 03Z | Mon 22:00 |  |  |  | 36.5 | 32.4 | 7 | 37.7 | 33.0 | 5 | 42.4 | 33.1 | 8 | 41.4 | 30.2 | 8 | 37.0 | 29.0 | 6 | 36.0 | 30.0 | 5 |
| 12-01 04Z | Mon 23:00 |  |  |  | 36.8 | 33.9 | 6 | 37.5 | 33.0 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 05Z | Tue 00:00 |  |  |  | 36.9 | 33.2 | 5 | 37.0 | 32.3 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-01 06Z | Tue 01:00 |  |  |  | 36.4 | 34.1 | 6 | 37.2 | 32.8 | 5 | 41.0 | 33.7 | 8 | 39.6 | 29.9 | 7 | 35.0 | 28.0 | 5 | 34.0 | 29.0 | 5 |

## Raw data

- Forecast (all models, ensemble members, consensus weights): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/forecast.json
- Verification (every day, every model, observations, PoP calibration): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/verification.json
- Today so far: https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/today.json
- Cloud forecast vs observed per scored run (not scored): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/cloud_context.json
- NWS Area Forecast Discussion (CLE): https://forecast.weather.gov/product.php?site=cle&issuedby=cle&product=afd&format=ci&version=1&glossary=1
- Human page: https://jameslarsonclimate.github.io/website/weather-forecasts/wxchallenge/
