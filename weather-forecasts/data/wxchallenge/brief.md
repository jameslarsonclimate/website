# WxChallenge forecast brief: Cleveland, OH (KCLE)

- Station: **KCLE**
- Target day: **2026-12-05**, scored over 2026-12-05T06Z to 2026-12-06T06Z (UTC, 06Z to 06Z)
- Submission deadline: 2026-12-05T00Z (forecasts for a day are due at 00Z that day)
- Generated: 2026-12-04T14:30:17+00:00 (refreshed several times an hour while the forecast job runs)
- Units: temperature °F, wind kt (max sustained), precipitation inches (liquid)
- **Warning: this brief is 7 h old; the models below may be superseded.**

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
| HRRR | 04/00Z | 54.8 | 45.4 | 9.7 | 0.09 |
| RRFS | 04/06Z | 54.6 | 42.6 | 8.8 | 0.06 |
| IFS | 04/06Z | 54.3 | 50.7 | 8.5 | 0.01 |
| IFS_HRES | 04/12Z | 55.9 | 48.9 | 7.6 | 0.03 |
| GFS | 04/12Z | 52.7 | 48.9 | 8.0 | 0.01 |
| GFS_MOS | 04/12Z | 61.0 | 49.0 | 9.0 | 0.00 |
| NBM | 04/11Z | 56.0 | 46.0 | 8.0 | 0.00 |
| USL | 04/12Z | 56.0 | 48.0 | 13.0 | 0.05 |
| ENS | 04/06Z | 57.2 | 48.7 | 8.9 | 0.04 |
| GEFS | 04/12Z | 53.7 | 47.9 | 9.5 | 0.01 |
| HRRRCAST (precip only) | 04/06Z | — | — | — | 0.00 |
| REFS (precip only) | 04/18Z | — | — | — | 0.01 |
| NBM_QMD (precip only) | 04/12Z | — | — | — | 0.00 |
| **CONSENSUS** |  | **56.8** | **46.6** | **11.8** | **0.04** |

Notes:
- HRRR: 00Z HRRR stops at f48: window truncated; newest cycle unavailable, used previous
- GFS: TMAX/TMIN unavailable (RuntimeError: Processing failed: HTTPSConnectionPool(host='noaa-gfs-bdp-pds.s3.amazonaws.com', port=443): Read timed out.)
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

- High °F weights: USL 0.26, ENS 0.12, IFS_HRES 0.12, NBM 0.11, GFS_MOS 0.10, RRFS 0.10, GFS 0.10, HRRR 0.09
- Low °F weights: USL 0.24, ENS 0.18, IFS_HRES 0.13, RRFS 0.13, NBM 0.10, HRRR 0.10, GFS_MOS 0.09, GFS 0.03
- Wind kt weights: USL 0.28, GFS 0.16, IFS 0.12, GFS_MOS 0.10, HRRR 0.09, NBM 0.09, ENS 0.08, RRFS 0.08
- Precip in weights: USL 0.36, ENS 0.36, NBM 0.06, IFS_HRES 0.05, GFS 0.04, GFS_MOS 0.04, RRFS 0.04, HRRR 0.04

## Ensemble spread (target day)

| Ensemble | Members | Variable | p10 | p25 | Median | p75 | p90 | Mean |
| --- | --- | --- | --: | --: | --: | --: | --: | --: |
| ENS | 51 | High °F | 55.2 | 55.9 | 57.0 | 58.4 | 59.2 | 57.2 |
| ENS | 51 | Low °F | 45.0 | 47.0 | 49.2 | 50.3 | 51.2 | 48.7 |
| ENS | 51 | Wind kt | 7.7 | 8.1 | 9.0 | 9.7 | 10.2 | 8.9 |
| ENS | 51 | Precip in | 0.01 | 0.02 | 0.03 | 0.06 | 0.10 | 0.04 |
| GEFS | 31 | High °F | 52.8 | 53.2 | 53.6 | 54.1 | 54.5 | 53.7 |
| GEFS | 31 | Low °F | 46.0 | 47.1 | 47.7 | 48.9 | 50.3 | 47.9 |
| GEFS | 31 | Wind kt | 8.5 | 9.1 | 9.4 | 9.8 | 10.4 | 9.5 |
| GEFS | 31 | Precip in | 0.00 | 0.00 | 0.01 | 0.01 | 0.02 | 0.01 |
| HRRRCAST | 18 | Precip in | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 0.00 |
| REFS | 14 | Precip in | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 |

Share of members reaching each 24-h precip amount:

| Ensemble | ≥0.01" | ≥0.10" | ≥0.25" | ≥0.50" |
| --- | --: | --: | --: | --: |
| ENS | 88% | 10% | 0% | 0% |
| GEFS | 48% | 0% | 0% | 0% |
| HRRRCAST | 17% | 0% | 0% | 0% |
| REFS | 29% | 0% | 0% | 0% |

NBM QMD calibrated 24-h precip percentiles: p10 0.00", p25 0.00", p50 0.00", p75 0.00", p90 0.03"

## Chance of measurable precip (≥0.01") on the target day

6-hour blocks in UTC. Brier 6h = this period's Brier score of the 6-hour chances (lower is better; number of blocks verified in brackets).

| Source | Basis | 06-12 | 12-18 | 18-00 | 00-06 | 24 h | Brier 6h (n) |
| --- | --- | --: | --: | --: | --: | --: | --: |
| GFS_MOS | GFS MOS P06 | 5% | 10% | 2% | 4% | 10% to 20% | 0.00 (12) |
| NBM | NBS P06 | 9% | 37% | 6% | 0% | 37% to 46% | 0.00 (12) |
| ENS | member fraction | 41% | 53% | 18% | 4% | 88% | 0.00 (12) |
| GEFS | member fraction | 26% | 13% | 0% | 0% | 48% | 0.00 (12) |
| HRRRCAST | member fraction | — | — | — | — | 17% | — |
| REFS | member fraction | — | — | — | — | 29% | — |
| NBM_QMD | NBM QMD | 8% | 4% | 4% | 0% | 22% | 0.00 (12) |

For reference, always forecasting the period's observed frequency (0% of 6-h blocks wet) scores Brier 0.00.

## Hourly guidance through the target day

Each model's values at each valid time (UTC; local time alongside). HRRR, RRFS, IFS_HRES, USL and the ensembles are hourly, IFS, GFS, GFS_MOS and NBM 3-hourly; ENS and GEFS are ensemble means. Blank = no value at that hour. Hourly temperatures can miss the true high/low between output times; the guidance table's daily values (which also use interval max/min fields where available) are what get scored.

Dewpoint and relative humidity (context, not scored): the models' 2 m dewpoint (GFS_MOS, NBM and USL from their own guidance; ENS and GEFS the mean of their members). Moist air (a high dewpoint) slows the overnight cooling, and the low rarely falls far below the evening dewpoint on a calm night; RH near 100% means fog or low cloud is possible.

Cloud cover (context, not scored): total cloud cover from each model's own output; GFS_MOS gives categories (clear 0, few 19, scattered 44, broken 75, overcast 100) and the ensembles the mean of their members. * = averaged over the preceding interval rather than instantaneous. Clouds overnight hold the low up; clouds by day hold the high down.

Temperature (°F):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 54.5 | 54.6 | 52.8 | 55.6 | 52.7 | 54.0 | 55.0 | 56.0 | 55.9 | 53.2 |
| 12-05 07Z | Sat 02:00 | 54.1 | 54.4 |  | 55.9 |  |  |  | 56.0 | 55.4 | 52.9 |
| 12-05 08Z | Sat 03:00 | 53.7 | 53.8 |  | 55.8 |  |  |  | 56.0 | 54.7 | 52.5 |
| 12-05 09Z | Sat 04:00 | 53.6 | 53.0 | 53.6 | 55.3 | 52.1 | 53.0 | 54.0 | 55.0 | 54.2 | 52.2 |
| 12-05 10Z | Sat 05:00 | 54.2 | 51.5 |  | 55.3 |  |  |  | 55.0 | 53.8 | 51.9 |
| 12-05 11Z | Sat 06:00 | 52.9 | 52.7 |  | 53.5 |  |  |  | 54.0 | 53.5 | 51.6 |
| 12-05 12Z | Sat 07:00 | 52.9 | 52.7 | 52.3 | 51.5 | 52.3 | 53.0 | 52.0 | 54.0 | 53.5 | 51.5 |
| 12-05 13Z | Sat 08:00 | 53.4 | 52.8 |  | 51.5 |  |  |  | 54.0 | 53.9 | 51.7 |
| 12-05 14Z | Sat 09:00 | 53.9 | 53.5 |  | 53.6 |  |  |  | 55.0 | 54.6 | 52.0 |
| 12-05 15Z | Sat 10:00 | 54.8 | 53.0 | 52.3 | 55.3 | 52.5 | 57.0 | 55.0 | 55.0 | 55.2 | 52.2 |
| 12-05 16Z | Sat 11:00 | 54.6 | 53.3 |  | 55.6 |  |  |  | 56.0 | 55.9 | 52.3 |
| 12-05 17Z | Sat 12:00 | 50.3 | 54.3 |  | 55.4 |  |  |  | 55.0 | 56.5 | 52.4 |
| 12-05 18Z | Sat 13:00 | 48.7 | 50.6 | 51.7 | 54.7 | 50.6 | 59.0 | 54.0 | 55.0 | 56.6 | 52.3 |
| 12-05 19Z | Sat 14:00 | 47.5 | 48.4 |  | 53.3 |  |  |  | 54.0 | 56.1 | 51.9 |
| 12-05 20Z | Sat 15:00 | 47.0 | 47.4 |  | 52.3 |  |  |  | 53.0 | 55.0 | 51.5 |
| 12-05 21Z | Sat 16:00 | 47.1 | 46.7 | 51.0 | 51.7 | 49.9 | 56.0 | 52.0 | 52.0 | 53.9 | 51.0 |
| 12-05 22Z | Sat 17:00 | 46.5 | 46.6 |  | 51.2 |  |  |  | 51.0 | 52.8 | 50.5 |
| 12-05 23Z | Sat 18:00 | 45.5 | 46.3 |  | 50.6 |  |  |  | 51.0 | 51.7 | 50.0 |
| 12-06 00Z | Sat 19:00 | 45.4 | 46.2 | 52.1 | 50.2 | 50.1 | 52.0 | 49.0 | 51.0 | 50.7 | 49.5 |
| 12-06 01Z | Sat 20:00 |  | 45.8 |  | 49.4 |  |  |  | 51.0 | 50.1 | 49.2 |
| 12-06 02Z | Sat 21:00 |  | 45.0 |  | 49.5 |  |  |  | 50.0 | 49.8 | 48.8 |
| 12-06 03Z | Sat 22:00 |  | 44.3 | 51.9 | 49.2 | 49.9 | 50.0 | 48.0 | 50.0 | 49.5 | 48.6 |
| 12-06 04Z | Sat 23:00 |  | 43.4 |  | 49.1 |  |  |  | 50.0 | 49.2 | 48.3 |
| 12-06 05Z | Sun 00:00 |  | 43.0 |  | 48.9 |  |  |  | 49.0 | 48.9 | 48.1 |
| 12-06 06Z | Sun 01:00 |  | 42.6 | 51.6 | 49.3 | 48.9 | 49.0 | 46.0 | 49.0 | 48.9 | 48.0 |

Dewpoint (°F):

| UTC | Local (EST) | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 53.3 | 51.3 | 54.9 | 51.3 | 51.0 | 52.0 | 55.4 | 51.8 |
| 12-05 07Z | Sat 02:00 | 53.0 |  | 55.1 |  |  | 52.0 | 54.9 | 51.5 |
| 12-05 08Z | Sat 03:00 | 52.8 |  | 54.8 |  |  | 52.0 | 54.3 | 51.1 |
| 12-05 09Z | Sat 04:00 | 52.2 | 52.6 | 54.7 | 50.1 | 50.0 | 51.0 | 53.8 | 50.6 |
| 12-05 10Z | Sat 05:00 | 51.3 |  | 54.6 |  |  | 51.0 | 53.4 | 50.2 |
| 12-05 11Z | Sat 06:00 | 52.3 |  | 53.1 |  |  | 51.0 | 53.2 | 49.9 |
| 12-05 12Z | Sat 07:00 | 52.3 | 51.5 | 51.4 | 49.3 | 50.0 | 50.0 | 53.2 | 49.7 |
| 12-05 13Z | Sat 08:00 | 52.3 |  | 51.2 |  |  | 50.0 | 53.5 | 49.5 |
| 12-05 14Z | Sat 09:00 | 52.6 |  | 53.0 |  |  | 50.0 | 53.9 | 49.5 |
| 12-05 15Z | Sat 10:00 | 52.4 | 51.5 | 53.7 | 49.8 | 51.0 | 51.0 | 54.2 | 49.5 |
| 12-05 16Z | Sat 11:00 | 52.6 |  | 53.6 |  |  | 50.0 | 53.9 | 49.3 |
| 12-05 17Z | Sat 12:00 | 53.1 |  | 52.9 |  |  | 50.0 | 53.2 | 49.1 |
| 12-05 18Z | Sat 13:00 | 50.1 | 50.4 | 52.1 | 49.0 | 50.0 | 49.0 | 52.6 | 48.7 |
| 12-05 19Z | Sat 14:00 | 46.1 |  | 51.4 |  |  | 48.0 | 52.1 | 48.3 |
| 12-05 20Z | Sat 15:00 | 45.2 |  | 51.1 |  |  | 47.0 | 51.6 | 47.8 |
| 12-05 21Z | Sat 16:00 | 44.7 | 50.4 | 50.8 | 47.0 | 49.0 | 46.0 | 51.2 | 47.3 |
| 12-05 22Z | Sat 17:00 | 44.5 |  | 50.6 |  |  | 46.0 | 50.7 | 46.9 |
| 12-05 23Z | Sat 18:00 | 44.1 |  | 50.0 |  |  | 45.0 | 50.2 | 46.5 |
| 12-06 00Z | Sat 19:00 | 44.0 | 51.1 | 48.9 | 45.2 | 47.0 | 45.0 | 49.7 | 46.2 |
| 12-06 01Z | Sat 20:00 | 43.9 |  | 48.2 |  |  | 45.0 | 49.2 | 45.8 |
| 12-06 02Z | Sat 21:00 | 43.5 |  | 48.1 |  |  | 45.0 | 48.9 | 45.5 |
| 12-06 03Z | Sat 22:00 | 42.7 | 50.4 | 48.0 | 45.4 | 46.0 | 45.0 | 48.6 | 45.2 |
| 12-06 04Z | Sat 23:00 | 42.2 |  | 47.9 |  |  | 45.0 | 48.3 | 45.0 |
| 12-06 05Z | Sun 00:00 | 42.0 |  | 47.9 |  |  | 45.0 | 48.1 | 44.8 |
| 12-06 06Z | Sun 01:00 | 41.7 | 49.6 | 48.4 | 45.7 | 45.0 | 45.0 | 48.1 | 44.8 |

Relative humidity (%), from each model's temperature and dewpoint (ensembles: the mean of their members' RH):

| UTC | Local (EST) | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 95 | 95 | 97 | 95 | 90 | 86 | 98 | 95 |
| 12-05 07Z | Sat 02:00 | 95 |  | 97 |  |  | 86 | 98 | 95 |
| 12-05 08Z | Sat 03:00 | 96 |  | 96 |  |  | 86 | 98 | 95 |
| 12-05 09Z | Sat 04:00 | 97 | 96 | 98 | 93 | 90 | 86 | 99 | 94 |
| 12-05 10Z | Sat 05:00 | 99 |  | 97 |  |  | 86 | 99 | 94 |
| 12-05 11Z | Sat 06:00 | 99 |  | 99 |  |  | 90 | 99 | 94 |
| 12-05 12Z | Sat 07:00 | 99 | 97 | 100 | 89 | 90 | 86 | 99 | 93 |
| 12-05 13Z | Sat 08:00 | 98 |  | 99 |  |  | 86 | 98 | 93 |
| 12-05 14Z | Sat 09:00 | 97 |  | 98 |  |  | 83 | 98 | 91 |
| 12-05 15Z | Sat 10:00 | 98 | 97 | 94 | 90 | 80 | 86 | 96 | 90 |
| 12-05 16Z | Sat 11:00 | 97 |  | 93 |  |  | 80 | 93 | 89 |
| 12-05 17Z | Sat 12:00 | 96 |  | 91 |  |  | 83 | 89 | 89 |
| 12-05 18Z | Sat 13:00 | 98 | 95 | 91 | 94 | 72 | 80 | 87 | 88 |
| 12-05 19Z | Sat 14:00 | 92 |  | 93 |  |  | 80 | 87 | 87 |
| 12-05 20Z | Sat 15:00 | 92 |  | 96 |  |  | 80 | 89 | 87 |
| 12-05 21Z | Sat 16:00 | 93 | 98 | 97 | 90 | 77 | 80 | 90 | 87 |
| 12-05 22Z | Sat 17:00 | 92 |  | 98 |  |  | 83 | 92 | 87 |
| 12-05 23Z | Sat 18:00 | 92 |  | 98 |  |  | 80 | 95 | 88 |
| 12-06 00Z | Sat 19:00 | 92 | 96 | 95 | 83 | 83 | 80 | 96 | 88 |
| 12-06 01Z | Sat 20:00 | 93 |  | 96 |  |  | 80 | 97 | 88 |
| 12-06 02Z | Sat 21:00 | 94 |  | 95 |  |  | 83 | 97 | 88 |
| 12-06 03Z | Sat 22:00 | 94 | 95 | 96 | 84 | 86 | 83 | 97 | 88 |
| 12-06 04Z | Sat 23:00 | 95 |  | 96 |  |  | 83 | 97 | 88 |
| 12-06 05Z | Sun 00:00 | 96 |  | 96 |  |  | 86 | 97 | 88 |
| 12-06 06Z | Sun 01:00 | 97 | 93 | 97 | 89 | 86 | 86 | 97 | 89 |

Wind speed (kt) at the hour:

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 9.0 | 7.3 | 7.3 | 5.7 | 8.0 | 9.0 | 8.0 | 8.0 | 8.3 | 8.7 |
| 12-05 07Z | Sat 02:00 | 8.9 | 6.8 |  | 7.6 |  |  |  | 7.0 | 8.0 | 8.1 |
| 12-05 08Z | Sat 03:00 | 6.5 | 6.0 |  | 6.5 |  |  |  | 7.0 | 7.4 | 7.5 |
| 12-05 09Z | Sat 04:00 | 5.9 | 5.2 | 8.5 | 5.6 | 7.3 | 6.0 | 7.0 | 7.0 | 7.0 | 7.0 |
| 12-05 10Z | Sat 05:00 | 8.0 | 4.3 |  | 7.6 |  |  |  | 7.0 | 6.6 | 6.6 |
| 12-05 11Z | Sat 06:00 | 7.8 | 5.0 |  | 6.2 |  |  |  | 7.0 | 6.2 | 6.3 |
| 12-05 12Z | Sat 07:00 | 6.3 | 4.6 | 6.5 | 5.4 | 6.3 | 5.0 | 6.0 | 7.0 | 5.9 | 6.0 |
| 12-05 13Z | Sat 08:00 | 6.6 | 4.9 |  | 4.9 |  |  |  | 6.0 | 5.8 | 5.8 |
| 12-05 14Z | Sat 09:00 | 7.1 | 3.9 |  | 5.3 |  |  |  | 6.0 | 5.9 | 5.8 |
| 12-05 15Z | Sat 10:00 | 7.1 | 3.9 | 5.4 | 5.4 | 4.5 | 6.0 | 7.0 | 6.0 | 5.9 | 5.8 |
| 12-05 16Z | Sat 11:00 | 5.9 | 5.3 |  | 4.8 |  |  |  | 6.0 | 5.8 | 5.3 |
| 12-05 17Z | Sat 12:00 | 9.7 | 5.1 |  | 5.5 |  |  |  | 7.0 | 5.8 | 5.0 |
| 12-05 18Z | Sat 13:00 | 8.9 | 7.6 | 3.7 | 4.6 | 4.1 | 7.0 | 7.0 | 7.0 | 5.9 | 5.1 |
| 12-05 19Z | Sat 14:00 | 8.8 | 7.9 |  | 4.1 |  |  |  | 7.0 | 5.5 | 4.9 |
| 12-05 20Z | Sat 15:00 | 8.5 | 7.9 |  | 4.2 |  |  |  | 8.0 | 4.8 | 4.6 |
| 12-05 21Z | Sat 16:00 | 7.6 | 7.1 | 2.0 | 4.5 | 6.7 | 6.0 | 7.0 | 8.0 | 4.4 | 4.6 |
| 12-05 22Z | Sat 17:00 | 7.2 | 6.5 |  | 4.9 |  |  |  | 8.0 | 4.2 | 4.8 |
| 12-05 23Z | Sat 18:00 | 8.3 | 5.9 |  | 5.5 |  |  |  | 6.0 | 4.1 | 5.0 |
| 12-06 00Z | Sat 19:00 | 8.0 | 5.3 | 4.3 | 5.4 | 5.5 | 6.0 | 5.0 | 6.0 | 4.0 | 5.3 |
| 12-06 01Z | Sat 20:00 |  | 6.0 |  | 3.9 |  |  |  | 6.0 | 3.9 | 5.6 |
| 12-06 02Z | Sat 21:00 |  | 4.9 |  | 3.5 |  |  |  | 6.0 | 4.1 | 5.9 |
| 12-06 03Z | Sat 22:00 |  | 4.8 | 4.1 | 3.5 | 6.6 | 7.0 | 4.0 | 6.0 | 4.4 | 6.2 |
| 12-06 04Z | Sat 23:00 |  | 4.3 |  | 3.4 |  |  |  | 6.0 | 4.9 | 6.4 |
| 12-06 05Z | Sun 00:00 |  | 4.4 |  | 3.8 |  |  |  | 6.0 | 5.4 | 6.4 |
| 12-06 06Z | Sun 01:00 |  | 4.1 | 4.9 | 3.6 | 6.0 | 7.0 | 4.0 | 6.0 | 5.8 | 6.4 |

Precipitation (in), accumulated since the start of the day (06Z):

| UTC | Local (EST) | HRRR | RRFS | IFS | IFS_HRES | GFS | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 12-05 07Z | Sat 02:00 | 0.00 | 0.00 |  | 0.00 |  | 0.00 | 0.00 | 0.00 |
| 12-05 08Z | Sat 03:00 | 0.00 | 0.01 |  | 0.00 |  | 0.00 | 0.01 | 0.00 |
| 12-05 09Z | Sat 04:00 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 |
| 12-05 10Z | Sat 05:00 | 0.05 | 0.01 |  | 0.01 |  | 0.00 | 0.01 | 0.00 |
| 12-05 11Z | Sat 06:00 | 0.05 | 0.01 |  | 0.01 |  | 0.00 | 0.01 | 0.00 |
| 12-05 12Z | Sat 07:00 | 0.05 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | 0.02 | 0.01 |
| 12-05 13Z | Sat 08:00 | 0.05 | 0.01 |  | 0.01 |  | 0.00 | 0.02 | 0.01 |
| 12-05 14Z | Sat 09:00 | 0.05 | 0.01 |  | 0.01 |  | 0.00 | 0.02 | 0.01 |
| 12-05 15Z | Sat 10:00 | 0.05 | 0.02 | 0.01 | 0.01 | 0.00 | 0.00 | 0.02 | 0.01 |
| 12-05 16Z | Sat 11:00 | 0.06 | 0.05 |  | 0.01 |  | 0.00 | 0.03 | 0.01 |
| 12-05 17Z | Sat 12:00 | 0.08 | 0.05 |  | 0.01 |  | 0.00 | 0.03 | 0.01 |
| 12-05 18Z | Sat 13:00 | 0.08 | 0.05 | 0.01 | 0.01 | 0.01 | 0.00 | 0.03 | 0.01 |
| 12-05 19Z | Sat 14:00 | 0.08 | 0.05 |  | 0.01 |  | 0.00 | 0.04 | 0.01 |
| 12-05 20Z | Sat 15:00 | 0.09 | 0.05 |  | 0.02 |  | 0.00 | 0.04 | 0.01 |
| 12-05 21Z | Sat 16:00 | 0.09 | 0.05 | 0.01 | 0.02 | 0.01 | 0.00 | 0.04 | 0.01 |
| 12-05 22Z | Sat 17:00 | 0.09 | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-05 23Z | Sat 18:00 | 0.09 | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-06 00Z | Sat 19:00 | 0.09 | 0.06 | 0.01 | 0.03 | 0.01 | 0.00 | 0.04 | 0.01 |
| 12-06 01Z | Sat 20:00 |  | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-06 02Z | Sat 21:00 |  | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-06 03Z | Sat 22:00 |  | 0.06 | 0.01 | 0.03 | 0.01 | 0.00 | 0.04 | 0.01 |
| 12-06 04Z | Sat 23:00 |  | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-06 05Z | Sun 00:00 |  | 0.06 |  | 0.03 |  | 0.00 | 0.04 | 0.01 |
| 12-06 06Z | Sun 01:00 |  | 0.06 | 0.01 | 0.03 | 0.01 | 0.00 | 0.04 | 0.01 |

Total cloud cover (%):

| UTC | Local (EST) | HRRR | RRFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-05 06Z | Sat 01:00 | 100 | 95 | 100 | 44 | 100 | 65 | 55 | 92 | 58 |
| 12-05 07Z | Sat 02:00 | 100 | 94 | 100 |  |  | 63 | 56 | 88 | 60 |
| 12-05 08Z | Sat 03:00 | 100 | 100 | 100 |  |  | 77 | 62 | 83 | 64 |
| 12-05 09Z | Sat 04:00 | 100 | 71 | 100 | 100 | 100 | 68 | 69 | 80 | 66 |
| 12-05 10Z | Sat 05:00 | 100 | 28 | 99 |  |  | 58 | 74 | 82 | 68 |
| 12-05 11Z | Sat 06:00 | 100 | 90 | 8 |  |  | 87 | 80 | 86 | 70 |
| 12-05 12Z | Sat 07:00 | 100 | 91 | 77 | 100 | 100 | 77 | 85 | 91 | 73 |
| 12-05 13Z | Sat 08:00 | 100 | 99 | 93 |  |  |  | 91 | 93 | 78 |
| 12-05 14Z | Sat 09:00 | 100 | 95 | 100 |  |  |  | 97 | 96 | 84 |
| 12-05 15Z | Sat 10:00 | 100 | 100 | 100 | 100 | 100 | 88 | 100 | 98 | 90 |
| 12-05 16Z | Sat 11:00 | 100 | 92 | 100 |  |  |  | 100 | 98 | 93 |
| 12-05 17Z | Sat 12:00 | 100 | 100 | 100 |  |  |  | 100 | 99 | 96 |
| 12-05 18Z | Sat 13:00 | 100 | 100 | 100 | 100 | 100 | 93 | 100 | 100 | 98 |
| 12-05 19Z | Sat 14:00 | 100 | 100 | 100 |  |  |  | 100 | 100 | 99 |
| 12-05 20Z | Sat 15:00 | 100 | 100 | 100 |  |  |  | 100 | 100 | 99 |
| 12-05 21Z | Sat 16:00 | 100 | 100 | 100 | 100 | 100 | 89 | 100 | 100 | 100 |
| 12-05 22Z | Sat 17:00 | 100 | 100 | 100 |  |  |  | 100 | 99 | 100 |
| 12-05 23Z | Sat 18:00 | 100 | 100 | 100 |  |  |  | 100 | 98 | 100 |
| 12-06 00Z | Sat 19:00 | 100 | 100 | 100 | 100 | 100 | 89 | 100 | 98 | 100 |
| 12-06 01Z | Sat 20:00 |  | 100 | 100 |  |  |  | 100 | 98 | 100 |
| 12-06 02Z | Sat 21:00 |  | 100 | 100 |  |  |  | 100 | 98 | 100 |
| 12-06 03Z | Sat 22:00 |  | 100 | 100 | 100 | 100 | 73 | 100 | 98 | 100 |
| 12-06 04Z | Sat 23:00 |  | 100 | 100 |  |  |  | 100 | 98 | 99 |
| 12-06 05Z | Sun 00:00 |  | 100 | 100 |  |  |  | 100 | 98 | 99 |
| 12-06 06Z | Sun 01:00 |  | 100 | 100 | 100 | 100 | 77 | 100 | 99 | 99 |

## Track record this period

Since 2026-11-08 at KCLE (forecast - observed, so negative bias = too cold / too light / too dry). Bias and MAE are decay-weighted toward recent days (half-lives: High °F 9 d, Low °F 9 d, Wind kt 18 d, Precip in 12 d). Days before 2026-12-01 are hindcasts (model runs from 23Z the evening before, as they would have been submitted). Sorted best first by mean error points per day.

| Model | Days | Pts/day | Bias high | Bias low | Bias wind | Bias precip | MAE high | MAE low | MAE wind | MAE precip |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| USL | 3 | 2.8 | -0.7 | +0.3 | +1.0 | +0.00 | 0.7 | 1.7 | 1.0 | 0.00 |
| ENS | 3 | 6.3 | -2.1 | +0.6 | -4.7 | +0.00 | 2.1 | 2.0 | 4.7 | 0.00 |
| CONSENSUS | 26 | 6.8 | -0.3 | -0.5 | -0.8 | +0.01 | 1.7 | 2.6 | 1.7 | 0.06 |
| NBM | 26 | 8.3 | -1.0 | -1.2 | -4.3 | -0.02 | 2.2 | 2.8 | 4.4 | 0.06 |
| IFS_HRES | 26 | 9.2 | -2.1 | +1.1 | -5.6 | +0.02 | 2.2 | 2.4 | 5.6 | 0.06 |
| RRFS | 26 | 9.4 | -2.2 | +0.9 | -4.9 | +0.02 | 2.5 | 2.5 | 5.1 | 0.08 |
| GFS_MOS | 26 | 9.5 | +2.3 | +1.4 | -3.7 | +0.00 | 2.4 | 3.0 | 4.1 | 0.07 |
| HRRR | 26 | 9.8 | -2.2 | +0.7 | -4.1 | +0.05 | 2.8 | 2.9 | 4.4 | 0.09 |
| GEFS | 3 | 9.8 | -4.1 | +4.3 | -3.0 | +0.00 | 4.1 | 4.3 | 3.0 | 0.00 |
| GFS | 26 | 11.5 | -1.0 | +5.7 | -2.0 | +0.01 | 2.6 | 5.7 | 2.2 | 0.07 |
| IFS | 26 | 12.0 | -1.8 | +5.1 | -2.5 | +0.02 | 2.9 | 5.1 | 3.0 | 0.07 |

## Daily verification (all 26 days this period)

One row per day; "h" = hindcast day (before the first forecast day for this city). On hindcast days the CONSENSUS is reconstructed: what the current method would have submitted using only the earlier days' track record.

Error points (lower is better):

| Date | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS | CONSENSUS | Best |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 6.0 | 9.0 | 10.9 | 8.4 | 6.5 | 7.5 | 7.5 | — | — | — | 5.5 | CONSENSUS |
| 11-09 h | 8.5 | 9.0 | 9.8 | 10.5 | 10.0 | 9.0 | 5.5 | — | — | — | 6.5 | NBM |
| 11-10 h | 8.5 | 11.0 | 18.5 | 14.5 | 17.5 | 8.5 | 8.0 | — | — | — | 7.5 | CONSENSUS |
| 11-11 h | 15.3 | 16.8 | 16.6 | 11.3 | 15.9 | 18.1 | 5.8 | — | — | — | 11.4 | NBM |
| 11-12 h | 17.2 | 18.6 | 11.0 | 14.0 | 11.8 | 22.0 | 16.5 | — | — | — | 15.0 | IFS |
| 11-13 h | 11.1 | 10.0 | 10.1 | 7.8 | 5.4 | 7.7 | 8.7 | — | — | — | 3.9 | CONSENSUS |
| 11-14 h | 7.3 | 6.1 | 16.2 | 8.8 | 9.1 | 6.5 | 10.7 | — | — | — | 7.4 | RRFS |
| 11-15 h | 12.2 | 5.7 | 10.1 | 8.6 | 10.1 | 7.5 | 9.8 | — | — | — | 5.3 | CONSENSUS |
| 11-16 h | 10.4 | 9.0 | 12.4 | 7.0 | 16.5 | 12.0 | 7.5 | — | — | — | 5.0 | CONSENSUS |
| 11-17 h | 8.0 | 8.0 | 13.0 | 6.5 | 12.0 | 9.0 | 3.5 | — | — | — | 5.0 | NBM |
| 11-18 h | 9.0 | 12.5 | 15.5 | 9.5 | 17.0 | 12.0 | 7.5 | — | — | — | 7.5 | NBM |
| 11-19 h | 10.5 | 14.5 | 18.5 | 14.0 | 19.5 | 13.0 | 10.5 | — | — | — | 8.5 | CONSENSUS |
| 11-20 h | 8.5 | 9.0 | 16.5 | 7.0 | 14.5 | 6.5 | 7.0 | — | — | — | 6.0 | CONSENSUS |
| 11-21 h | 12.0 | 15.5 | 22.0 | 17.5 | 24.0 | 16.5 | 14.0 | — | — | — | 11.0 | CONSENSUS |
| 11-22 h | 9.9 | 8.2 | 14.0 | 8.8 | 15.6 | 6.9 | 6.1 | — | — | — | 3.4 | CONSENSUS |
| 11-23 h | 15.0 | 6.7 | 5.1 | 8.1 | 4.2 | 9.0 | 6.9 | — | — | — | 9.5 | GFS |
| 11-24 h | 6.2 | 6.5 | 6.5 | 6.5 | 5.5 | 5.0 | 8.0 | — | — | — | 5.0 | GFS_MOS |
| 11-25 h | 4.5 | 4.0 | 5.5 | 4.5 | 8.0 | 2.0 | 5.0 | — | — | — | 2.5 | GFS_MOS |
| 11-26 h | 10.7 | 6.4 | 6.5 | 6.1 | 5.1 | 9.9 | 9.8 | — | — | — | 9.7 | GFS |
| 11-27 h | 9.4 | 4.9 | 7.2 | 3.5 | 6.3 | 8.0 | 8.8 | — | — | — | 2.5 | CONSENSUS |
| 11-28 h | 7.1 | 5.5 | 7.5 | 12.1 | 6.8 | 8.0 | 7.4 | — | — | — | 4.6 | CONSENSUS |
| 11-29 h | 7.6 | 15.3 | 19.1 | 14.7 | 17.7 | 11.3 | 10.8 | — | — | — | 11.3 | HRRR |
| 11-30 h | 6.1 | 6.1 | 10.1 | 11.0 | 9.4 | 12.0 | 10.8 | — | — | — | 8.9 | HRRR |
| 12-01 | 12.0 | 9.5 | 9.0 | 4.0 | 7.5 | 5.0 | 6.5 | 1.0 | 3.0 | 6.5 | 1.5 | USL |
| 12-02 | 12.0 | 11.0 | 12.5 | 8.5 | 14.5 | 9.0 | 5.5 | 4.5 | 8.5 | 14.5 | 5.5 | USL |
| 12-03 | 9.5 | 6.5 | 8.5 | 6.5 | 8.5 | 5.0 | 8.5 | 3.0 | 7.5 | 8.5 | 5.5 | USL |

High °F: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 58 | -3 | -4 | -4 | -3 | +0 | +3 | -1 | — | — | — | -2 |
| 11-09 h | 53 | -4 | -2 | +0 | -3 | +0 | +2 | +1 | — | — | — | +0 |
| 11-10 h | 64 | -5 | -5 | -7 | -6 | -6 | +1 | -5 | — | — | — | -5 |
| 11-11 h | 57 | +5 | +3 | -1 | +1 | +1 | +6 | +1 | — | — | — | +4 |
| 11-12 h | 51 | -2 | -1 | +2 | -3 | +2 | +3 | -1 | — | — | — | +1 |
| 11-13 h | 44 | -3 | -1 | +2 | -2 | +1 | +1 | +0 | — | — | — | +1 |
| 11-14 h | 43 | -1 | +0 | +4 | +0 | +2 | +1 | +2 | — | — | — | +2 |
| 11-15 h | 45 | -2 | -1 | +1 | -1 | +2 | +2 | +2 | — | — | — | +1 |
| 11-16 h | 47 | -5 | -4 | +1 | +1 | +3 | +5 | +3 | — | — | — | +1 |
| 11-17 h | 54 | -4 | -4 | -3 | -2 | +0 | +2 | -1 | — | — | — | -1 |
| 11-18 h | 61 | -4 | -6 | -4 | -3 | -3 | +3 | -4 | — | — | — | -3 |
| 11-19 h | 64 | -3 | -5 | -4 | -3 | -4 | +4 | -3 | — | — | — | -2 |
| 11-20 h | 66 | -4 | -4 | -11 | -6 | -8 | +3 | -5 | — | — | — | -3 |
| 11-21 h | 68 | -1 | -4 | -7 | -4 | -6 | +3 | -4 | — | — | — | -2 |
| 11-22 h | 66 | +2 | -1 | -6 | -2 | -4 | +2 | +0 | — | — | — | +1 |
| 11-23 h | 51 | +0 | +0 | +1 | -1 | +1 | +2 | -1 | — | — | — | +1 |
| 11-24 h | 40 | +0 | +1 | +1 | -1 | +1 | +0 | +1 | — | — | — | +1 |
| 11-25 h | 46 | +1 | -1 | +0 | -1 | +2 | +1 | +0 | — | — | — | +1 |
| 11-26 h | 42 | +1 | +1 | +2 | -1 | +2 | +7 | +4 | — | — | — | +3 |
| 11-27 h | 42 | +1 | +0 | +2 | +0 | +2 | +4 | +3 | — | — | — | +2 |
| 11-28 h | 45 | -2 | -1 | -1 | -3 | +1 | +6 | -2 | — | — | — | +0 |
| 11-29 h | 54 | -5 | -4 | -5 | -5 | -5 | +0 | -3 | — | — | — | -3 |
| 11-30 h | 47 | +0 | +0 | +1 | -1 | +1 | +2 | -1 | — | — | — | +1 |
| 12-01 | 44 | -6 | -4 | -1 | -1 | +1 | +2 | -3 | +0 | +0 | -1 | -1 |
| 12-02 | 54 | -5 | -5 | -2 | -2 | -3 | -1 | -2 | -1 | -3 | -5 | -2 |
| 12-03 | 60 | -4 | -3 | -5 | -3 | -4 | +1 | -2 | -1 | -3 | -6 | -2 |

Low °F: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 37 | +0 | +1 | +4 | +0 | +5 | +2 | -4 | — | — | — | +1 |
| 11-09 h | 39 | +2 | +4 | +9 | +4 | +10 | +5 | +2 | — | — | — | +5 |
| 11-10 h | 38 | +1 | +3 | +10 | +6 | +11 | +6 | +1 | — | — | — | +2 |
| 11-11 h | 37 | +2 | +2 | +9 | +2 | +11 | +5 | +0 | — | — | — | +1 |
| 11-12 h | 43 | -6 | -3 | +3 | -1 | +1 | +0 | -5 | — | — | — | -5 |
| 11-13 h | 37 | +1 | +1 | +3 | +0 | +3 | +0 | -2 | — | — | — | -1 |
| 11-14 h | 39 | +0 | -2 | +2 | -3 | +3 | -4 | -6 | — | — | — | -3 |
| 11-15 h | 41 | -1 | +0 | +4 | +1 | +4 | -3 | -4 | — | — | — | -1 |
| 11-16 h | 32 | +4 | +4 | +10 | +4 | +13 | +6 | +3 | — | — | — | +4 |
| 11-17 h | 29 | +3 | +3 | +10 | +4 | +12 | +7 | +2 | — | — | — | +3 |
| 11-18 h | 29 | +4 | +5 | +11 | +6 | +14 | +8 | +3 | — | — | — | +4 |
| 11-19 h | 33 | +5 | +6 | +12 | +8 | +13 | +7 | +5 | — | — | — | +5 |
| 11-20 h | 43 | -3 | -3 | +5 | +0 | +6 | +2 | -1 | — | — | — | -3 |
| 11-21 h | 33 | +9 | +9 | +13 | +11 | +16 | +11 | +8 | — | — | — | +8 |
| 11-22 h | 44 | +3 | +3 | +4 | +2 | +7 | +1 | +1 | — | — | — | +0 |
| 11-23 h | 39 | -6 | -3 | +1 | -2 | +1 | -5 | -3 | — | — | — | -6 |
| 11-24 h | 32 | -1 | -1 | +4 | -1 | +4 | -2 | -3 | — | — | — | -3 |
| 11-25 h | 29 | +2 | +1 | +4 | -1 | +6 | +1 | -3 | — | — | — | -1 |
| 11-26 h | 39 | -2 | -2 | +1 | -2 | +1 | +0 | -4 | — | — | — | -3 |
| 11-27 h | 37 | +3 | +1 | +4 | +0 | +2 | +2 | +1 | — | — | — | +0 |
| 11-28 h | 36 | -1 | -2 | +2 | -2 | +3 | +0 | -3 | — | — | — | -3 |
| 11-29 h | 36 | -1 | -1 | +5 | +2 | +5 | +1 | -2 | — | — | — | -1 |
| 11-30 h | 38 | -2 | -1 | +3 | -2 | +1 | -3 | -4 | — | — | — | -3 |
| 12-01 | 31 | +4 | +3 | +7 | +1 | +5 | +1 | -1 | -1 | +1 | +4 | +0 |
| 12-02 | 28 | +4 | +4 | +8 | +4 | +10 | +6 | +1 | +3 | +3 | +8 | +3 |
| 12-03 | 44 | -3 | -1 | +1 | -1 | +3 | -2 | -4 | -1 | -2 | +1 | -3 |

Wind kt: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 22 | -6 | -8 | -5 | -10 | -3 | -5 | -5 | — | — | — | -5 |
| 11-09 h | 17 | -5 | -6 | +0 | -7 | +0 | -4 | -5 | — | — | — | -3 |
| 11-10 h | 14 | -5 | -6 | -3 | -5 | -1 | -3 | -4 | — | — | — | -1 |
| 11-11 h | 10 | +2 | -1 | -1 | -5 | -3 | -2 | -4 | — | — | — | +0 |
| 11-12 h | 19 | -5 | -3 | -1 | -8 | -2 | -6 | -4 | — | — | — | -1 |
| 11-13 h | 18 | -7 | -8 | -2 | -8 | -1 | -7 | -7 | — | — | — | -2 |
| 11-14 h | 17 | -4 | -5 | +1 | -6 | -1 | -3 | -3 | — | — | — | +0 |
| 11-15 h | 16 | -8 | -7 | -1 | -6 | -1 | -5 | -6 | — | — | — | -1 |
| 11-16 h | 9 | -2 | -2 | -2 | -4 | -1 | -2 | -3 | — | — | — | +0 |
| 11-17 h | 7 | -2 | -2 | +0 | -1 | +0 | +0 | -1 | — | — | — | +2 |
| 11-18 h | 9 | -2 | -3 | -1 | -1 | +0 | -2 | -1 | — | — | — | +1 |
| 11-19 h | 14 | -5 | -7 | -5 | -6 | -5 | -4 | -5 | — | — | — | -3 |
| 11-20 h | 10 | -3 | -4 | -1 | -2 | -1 | -3 | -2 | — | — | — | +0 |
| 11-21 h | 13 | -4 | -5 | -4 | -5 | -4 | -5 | -4 | — | — | — | -2 |
| 11-22 h | 17 | -5 | -6 | -8 | -8 | -6 | -7 | -7 | — | — | — | -4 |
| 11-23 h | 17 | -4 | -5 | -3 | -7 | -2 | -4 | -5 | — | — | — | -1 |
| 11-24 h | 18 | -8 | -9 | -3 | -9 | -1 | -6 | -8 | — | — | — | -2 |
| 11-25 h | 14 | -3 | -4 | -3 | -5 | +0 | +0 | -4 | — | — | — | +1 |
| 11-26 h | 19 | +0 | -5 | +5 | -2 | +2 | +4 | +1 | — | — | — | +5 |
| 11-27 h | 18 | -6 | -7 | +0 | -7 | -2 | -4 | -4 | — | — | — | -1 |
| 11-28 h | 17 | -5 | -5 | -1 | -7 | +0 | -4 | -4 | — | — | — | +0 |
| 11-29 h | 15 | +2 | +2 | -6 | -4 | -1 | -4 | -3 | — | — | — | +1 |
| 11-30 h | 24 | -7 | -9 | -5 | -10 | -7 | -8 | -8 | — | — | — | -5 |
| 12-01 | 10 | -4 | -5 | -2 | -4 | -3 | -4 | -5 | +0 | -4 | -3 | -1 |
| 12-02 | 13 | -6 | -4 | -5 | -5 | -3 | -4 | -5 | +1 | -5 | -3 | -1 |
| 12-03 | 15 | -5 | -5 | -5 | -5 | -3 | -4 | -5 | +2 | -5 | -3 | -1 |

Precip in: observed (~ = still preliminary) and each model's error (forecast - observed, as submitted):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS | CONSENSUS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 0.00 | +0.00 | +0.00 | +0.01 | +0.01 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-09 h | 0.00 | +0.00 | +0.00 | +0.02 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-10 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-11 h | 0.00 | +0.21 | +0.39 | +0.17 | +0.16 | +0.06 | +0.17 | +0.07 | — | — | — | +0.18 |
| 11-12 h | 1.45 | -0.67 | -1.13 | -0.55 | -0.60 | -0.78 | -1.25 | -0.85 | — | — | — | -0.85 |
| 11-13 h | 0.14 | -0.10 | -0.11 | +0.15 | +0.06 | -0.03 | -0.09 | -0.09 | — | — | — | -0.03 |
| 11-14 h | 0.00 | +0.11 | +0.04 | +0.31 | +0.07 | +0.09 | +0.00 | +0.03 | — | — | — | +0.06 |
| 11-15 h | 0.00 | +0.14 | +0.03 | +0.12 | +0.09 | +0.09 | +0.00 | +0.02 | — | — | — | +0.07 |
| 11-16 h | 0.00 | +0.01 | +0.00 | +0.01 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-17 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-18 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-19 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-20 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-21 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-22 h | 0.04 | +0.06 | -0.03 | +0.00 | +0.02 | +0.04 | +0.01 | -0.04 | — | — | — | +0.01 |
| 11-23 h | 0.00 | +0.20 | +0.03 | +0.04 | +0.04 | +0.03 | +0.00 | +0.01 | — | — | — | +0.05 |
| 11-24 h | 0.00 | +0.03 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-25 h | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | — | — | — | +0.00 |
| 11-26 h | 1.50 | +0.77 | +0.09 | +0.10 | +0.21 | -0.11 | +0.09 | -0.13 | — | — | — | +0.12 |
| 11-27 h | 0.44 | +0.18 | -0.02 | -0.06 | +0.00 | +0.07 | +0.00 | -0.14 | — | — | — | +0.00 |
| 11-28 h | 0.00 | +0.04 | +0.00 | +0.10 | +0.09 | +0.07 | +0.00 | +0.01 | — | — | — | +0.04 |
| 11-29 h | 0.22 | +0.02 | +0.62 | +0.30 | +0.27 | +0.41 | +0.52 | +0.20 | — | — | — | +0.37 |
| 11-30 h | 0.28 | -0.03 | -0.03 | -0.13 | -0.11 | -0.14 | -0.11 | -0.07 | — | — | — | -0.09 |
| 12-01 | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 12-02 | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |
| 12-03 | 0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 |

## Clouds (context only, not scored)

Each scored run's total cloud cover vs the observed cloud cover, in percentage points (forecast - observed: negative = too clear, positive = too cloudy). Night = the dark hours from 06Z to sunrise, which drive the low; day = sun up, which drives the high. Observed = METAR sky cover (highest layer: FEW 19%, SCT 44%, BKN 75%, OVC 100%); automated stations see clouds only up to 12,000 ft. GOES = the satellite's cloud fraction within 15 km over the same hours (GOES Clear Sky Mask). Day errors are against the METAR value; night observed (and its errors) = 70% METAR + 30% GOES, since the two often disagree at night. At night the satellite mask relies on infrared and often misses low stratus and fog. — = no data (e.g. a station outage, or a model without a cloud forecast). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 26 | +7 | 19 | +5 | 13 |
| RRFS | 26 | +1 | 15 | -7 | 18 |
| IFS | 26 | +6 | 15 | +2 | 12 |
| IFS_HRES | 26 | +2 | 15 | +0 | 11 |
| GFS | 26 | +3 | 17 | +0 | 16 |
| GFS_MOS | 26 | -21 | 26 | -20 | 23 |
| NBM | 26 | -2 | 11 | -12 | 14 |
| USL | 3 | -4 | 26 | +9 | 14 |
| ENS | 3 | -9 | 18 | +13 | 13 |
| GEFS | 3 | +0 | 12 | +6 | 16 |

Night clouds: observed and each model's error (forecast - observed, percentage points):

| Date | Obs | GOES | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 30% | — | +15 | -16 | +1 | -18 | -11 | -30 | -4 | — | — | — |
| 11-09 h | 42% | — | +10 | -28 | +11 | +10 | +4 | +0 | +8 | — | — | — |
| 11-10 h | 55% | — | -35 | -32 | -13 | -10 | -24 | -55 | -33 | — | — | — |
| 11-11 h | 38% | — | +31 | +3 | +32 | +20 | +34 | -32 | +3 | — | — | — |
| 11-12 h | 100% | — | +0 | +0 | +0 | +0 | -1 | +0 | -6 | — | — | — |
| 11-13 h | 85% | — | +13 | +2 | +8 | +10 | +15 | +15 | +2 | — | — | — |
| 11-14 h | 75% | — | +25 | +1 | +7 | +3 | +22 | +25 | +7 | — | — | — |
| 11-15 h | 96% | — | +4 | +4 | +3 | +4 | +4 | +4 | -3 | — | — | — |
| 11-16 h | 100% | — | +0 | +0 | +0 | +0 | -13 | -7 | -8 | — | — | — |
| 11-17 h | 23% | — | +24 | +32 | -21 | -17 | +11 | -23 | +14 | — | — | — |
| 11-18 h | 5% | — | -4 | +12 | -2 | -4 | -2 | -5 | +11 | — | — | — |
| 11-19 h | 8% | — | -8 | -2 | +0 | -5 | +5 | -8 | +3 | — | — | — |
| 11-20 h | 0% | — | +0 | +0 | +0 | +0 | +0 | +0 | +3 | — | — | — |
| 11-21 h | 14% | — | -14 | -11 | -14 | -14 | -11 | -14 | -7 | — | — | — |
| 11-22 h | 26% | — | -26 | -26 | -7 | -12 | +23 | -21 | -19 | — | — | — |
| 11-23 h | 100% | — | +0 | -24 | +0 | -1 | -33 | -23 | -14 | — | — | — |
| 11-24 h | 79% | — | -77 | -72 | -69 | -29 | +9 | -61 | -59 | — | — | — |
| 11-25 h | 46% | — | +54 | +28 | +27 | +19 | +51 | -46 | +19 | — | — | — |
| 11-26 h | 74% | — | +26 | +26 | +26 | +26 | +26 | +8 | +19 | — | — | — |
| 11-27 h | 96% | — | +4 | +4 | +4 | +4 | +4 | +4 | -2 | — | — | — |
| 11-28 h | 77% | — | +23 | +11 | +21 | +14 | +15 | +16 | -2 | — | — | — |
| 11-29 h | 27% | 47% | +51 | +24 | +48 | +50 | +8 | +1 | +22 | — | — | — |
| 11-30 h | 100% | 100% | +0 | +0 | +0 | +0 | +0 | +0 | -7 | — | — | — |
| 12-01 | 92% | 100% | +8 | +0 | +8 | -40 | -55 | -81 | -16 | -49 | -43 | -20 |
| 12-02 | 9% | 30% | -7 | -6 | +3 | -5 | -8 | -9 | +2 | +13 | +0 | +10 |
| 12-03 | 82% | 98% | +18 | +18 | +17 | +15 | +18 | -82 | +0 | +18 | +13 | +8 |

Day clouds: observed and each model's error (forecast - observed, percentage points):

| Date | Obs | GOES | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 33% | — | -13 | -13 | -17 | -10 | -18 | -21 | -20 | — | — | — |
| 11-09 h | 76% | — | -14 | -41 | +22 | +16 | -3 | -21 | -40 | — | — | — |
| 11-10 h | 10% | — | -6 | -10 | -7 | -9 | -8 | -4 | -6 | — | — | — |
| 11-11 h | 90% | — | +10 | +10 | -2 | +1 | +10 | -15 | -7 | — | — | — |
| 11-12 h | 100% | — | +0 | -10 | +0 | +0 | -5 | +0 | -16 | — | — | — |
| 11-13 h | 92% | — | +4 | -11 | -14 | -13 | +7 | +8 | -16 | — | — | — |
| 11-14 h | 92% | — | +8 | -2 | +7 | +6 | +8 | +8 | -10 | — | — | — |
| 11-15 h | 98% | — | +2 | +2 | +2 | +2 | +2 | +2 | -9 | — | — | — |
| 11-16 h | 86% | — | +14 | +10 | +6 | -3 | -62 | -47 | -32 | — | — | — |
| 11-17 h | 8% | — | +11 | -1 | -6 | -7 | +0 | -8 | +2 | — | — | — |
| 11-18 h | 8% | — | -6 | -5 | -4 | -7 | +0 | -8 | +2 | — | — | — |
| 11-19 h | 41% | — | -1 | -20 | +7 | +15 | +18 | -30 | -20 | — | — | — |
| 11-20 h | 6% | — | -1 | -6 | -6 | -6 | -4 | -6 | -2 | — | — | — |
| 11-21 h | 19% | — | -19 | +0 | -19 | -17 | +2 | -13 | -13 | — | — | — |
| 11-22 h | 39% | — | +6 | -31 | -13 | -22 | +50 | -21 | -20 | — | — | — |
| 11-23 h | 83% | — | +0 | -66 | -14 | -11 | -75 | -64 | -44 | — | — | — |
| 11-24 h | 80% | — | -11 | -67 | +1 | -19 | -47 | -54 | -47 | — | — | — |
| 11-25 h | 38% | — | +30 | -30 | -1 | -15 | +19 | -38 | -13 | — | — | — |
| 11-26 h | 100% | — | +0 | +0 | +0 | +0 | +0 | +0 | -8 | — | — | — |
| 11-27 h | 100% | — | +0 | +0 | +0 | +0 | +0 | +0 | -8 | — | — | — |
| 11-28 h | 79% | — | +15 | +10 | +15 | +10 | -3 | +10 | -10 | — | — | — |
| 11-29 h | 85% | 100% | +15 | +13 | +15 | +14 | +15 | +15 | +4 | — | — | — |
| 11-30 h | 100% | 100% | -33 | -35 | -31 | -19 | -9 | -6 | -24 | — | — | — |
| 12-01 | 83% | 100% | +17 | +14 | +16 | +6 | +6 | -64 | -11 | -4 | +0 | -13 |
| 12-02 | 8% | 4% | +9 | -2 | +8 | +3 | +0 | -8 | +5 | -5 | +9 | -3 |
| 12-03 | 68% | 100% | +32 | +32 | +27 | +29 | +32 | -52 | +5 | +32 | +27 | +30 |

## Dewpoint (context only, not scored)

Each scored run's 2 m dewpoint vs the observed dewpoint, in °F (forecast - observed: positive = too moist, negative = too dry), averaged over the same night (06Z to sunrise, drives the low) and day (sun up, drives the high) hours as the cloud section. Observed = the METAR nearest each hour; models are interpolated to every hour. A model that runs too moist at night tends to hold its low too warm, too dry to drop it too far. — = no data (the ensembles and USL only from when their dewpoints were kept). Bias / MAE are decay-weighted like the low (night) and high (day).

| Model | Days | Night bias | Night MAE | Day bias | Day MAE |
| --- | --: | --: | --: | --: | --: |
| HRRR | 26 | +2.1 | 2.1 | +1.9 | 2.3 |
| RRFS | 26 | +2.3 | 2.5 | +2.5 | 2.8 |
| IFS | 26 | +4.1 | 4.1 | +3.2 | 3.2 |
| IFS_HRES | 26 | +1.5 | 1.9 | +1.3 | 1.6 |
| GFS | 26 | +1.6 | 1.9 | +0.3 | 1.1 |
| GFS_MOS | 26 | +0.1 | 1.7 | +0.4 | 1.3 |
| NBM | 26 | +0.1 | 1.3 | +0.9 | 1.3 |
| USL | 3 | -0.8 | 1.1 | -0.5 | 0.5 |
| ENS | 3 | +1.1 | 1.1 | +1.1 | 1.1 |
| GEFS | 3 | +0.3 | 2.1 | -0.5 | 0.5 |

Night dewpoint: observed mean (°F) and each model's error (forecast - observed, °F):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 34.4 | +2.8 | +2.4 | +5.2 | +1.1 | +1.0 | -0.1 | +0.3 | — | — | — |
| 11-09 h | 40.6 | -0.4 | +1.0 | +2.6 | +1.8 | -1.3 | -2.9 | +0.1 | — | — | — |
| 11-10 h | 37.3 | +0.9 | +2.6 | +4.7 | +1.5 | +0.2 | -0.3 | -0.3 | — | — | — |
| 11-11 h | 36.6 | +1.9 | +2.5 | +9.4 | +2.7 | +1.8 | -0.1 | +0.1 | — | — | — |
| 11-12 h | 43.5 | +2.6 | +1.7 | +2.0 | +0.7 | +0.5 | +0.2 | +0.2 | — | — | — |
| 11-13 h | 33.4 | +1.4 | +0.5 | +3.9 | +2.0 | -0.1 | +0.9 | -0.1 | — | — | — |
| 11-14 h | 32.8 | +3.3 | +1.4 | +3.4 | +1.8 | +0.5 | -1.1 | -0.2 | — | — | — |
| 11-15 h | 36.2 | +1.5 | +1.1 | +3.0 | +1.0 | +1.5 | -0.9 | +1.8 | — | — | — |
| 11-16 h | 36.7 | +1.5 | +1.1 | +2.1 | +2.1 | -0.5 | -1.4 | -0.4 | — | — | — |
| 11-17 h | 29.8 | +2.5 | +3.9 | +7.6 | +2.5 | +3.8 | +2.5 | +1.5 | — | — | — |
| 11-18 h | 30.2 | +2.9 | +4.8 | +8.0 | +3.6 | +2.2 | +0.7 | +1.1 | — | — | — |
| 11-19 h | 28.3 | +4.5 | +7.7 | +10.2 | +5.8 | +4.8 | +2.0 | +4.0 | — | — | — |
| 11-20 h | 29.4 | +3.9 | +8.0 | +11.7 | +8.5 | +8.1 | +5.3 | +4.8 | — | — | — |
| 11-21 h | 36.0 | +3.5 | +5.7 | +6.7 | +3.8 | +4.8 | +2.6 | +2.0 | — | — | — |
| 11-22 h | 32.2 | +0.5 | +0.4 | +3.2 | -1.0 | +3.4 | +2.1 | -0.6 | — | — | — |
| 11-23 h | 40.3 | +1.0 | +0.5 | +2.5 | +1.2 | +0.8 | -0.9 | +0.1 | — | — | — |
| 11-24 h | 24.5 | +1.6 | +2.7 | +4.4 | +2.0 | +0.5 | -0.8 | +1.3 | — | — | — |
| 11-25 h | 21.6 | +3.4 | -0.4 | +5.3 | +1.4 | +1.6 | +1.4 | -1.0 | — | — | — |
| 11-26 h | 31.4 | +0.2 | -1.3 | +1.2 | -1.6 | +1.7 | +0.3 | -1.9 | — | — | — |
| 11-27 h | 39.8 | +1.3 | -0.6 | +0.4 | -0.6 | +0.3 | +1.7 | +0.5 | — | — | — |
| 11-28 h | 35.5 | +0.6 | -0.1 | +2.2 | +0.2 | +0.2 | -2.5 | -2.4 | — | — | — |
| 11-29 h | 32.3 | +1.7 | +2.7 | +4.4 | +1.9 | +1.7 | -0.8 | -0.3 | — | — | — |
| 11-30 h | 40.9 | +2.5 | +2.4 | +2.4 | +2.1 | +1.4 | +0.6 | +1.8 | — | — | — |
| 12-01 | 30.8 | +3.2 | +2.6 | +3.4 | -0.3 | -1.5 | -3.2 | -2.8 | -2.2 | +0.1 | -2.2 |
| 12-02 | 27.3 | +4.3 | +4.7 | +5.9 | +2.6 | +4.2 | +2.7 | +0.2 | +0.5 | +2.5 | +3.7 |
| 12-03 | 38.8 | +0.5 | +2.8 | +2.5 | +0.5 | +0.1 | -2.5 | -0.8 | -0.8 | +0.7 | -0.6 |

Day dewpoint: observed mean (°F) and each model's error (forecast - observed, °F):

| Date | Obs | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 11-08 h | 34.6 | +0.0 | +1.8 | +4.2 | +1.0 | -1.8 | -0.8 | +1.0 | — | — | — |
| 11-09 h | 37.5 | -1.2 | -0.3 | +2.9 | +1.2 | +0.2 | +0.4 | +0.7 | — | — | — |
| 11-10 h | 40.7 | -0.8 | +2.3 | +5.2 | +3.3 | +0.4 | -1.1 | +2.1 | — | — | — |
| 11-11 h | 40.6 | -0.7 | +1.6 | +5.4 | +2.9 | -4.0 | -0.8 | +1.1 | — | — | — |
| 11-12 h | 43.4 | +0.9 | -0.3 | +1.0 | +1.8 | -1.1 | -1.9 | +0.2 | — | — | — |
| 11-13 h | 32.3 | -0.5 | -1.2 | +0.8 | -0.4 | -1.9 | -0.5 | -0.2 | — | — | — |
| 11-14 h | 34.4 | +2.9 | +0.5 | +3.5 | +0.6 | +1.1 | -1.5 | +0.8 | — | — | — |
| 11-15 h | 38.6 | +0.1 | -1.4 | +0.3 | -0.4 | -1.4 | -3.0 | +0.7 | — | — | — |
| 11-16 h | 36.0 | +0.7 | +0.3 | +2.1 | +1.7 | +0.4 | +0.4 | +0.6 | — | — | — |
| 11-17 h | 36.0 | +1.9 | +3.0 | +3.0 | +1.4 | -2.2 | -2.6 | +0.7 | — | — | — |
| 11-18 h | 33.9 | +2.5 | +5.9 | +6.2 | +4.4 | -0.1 | -2.1 | +3.0 | — | — | — |
| 11-19 h | 31.0 | +3.8 | +8.1 | +10.1 | +5.9 | +2.9 | +0.9 | +4.3 | — | — | — |
| 11-20 h | 40.1 | +2.7 | +4.3 | +4.9 | +5.2 | +2.4 | +0.9 | +2.1 | — | — | — |
| 11-21 h | 34.8 | -2.4 | +3.3 | +9.3 | +5.4 | +2.7 | +2.7 | +2.4 | — | — | — |
| 11-22 h | 40.0 | -0.7 | +0.4 | +4.1 | +2.1 | +3.1 | +0.1 | +2.1 | — | — | — |
| 11-23 h | 29.3 | -1.5 | +2.7 | +3.8 | +1.1 | -0.6 | +1.5 | +0.3 | — | — | — |
| 11-24 h | 22.1 | +0.8 | +2.4 | +3.1 | +0.0 | -0.8 | +0.3 | +1.6 | — | — | — |
| 11-25 h | 21.5 | -0.2 | -1.2 | +4.2 | +1.1 | +0.2 | +3.1 | +0.7 | — | — | — |
| 11-26 h | 35.6 | +2.0 | +0.1 | +1.0 | +0.2 | +0.7 | +1.9 | +0.3 | — | — | — |
| 11-27 h | 37.3 | +3.2 | +0.9 | +2.3 | +2.2 | +2.8 | +1.2 | +2.7 | — | — | — |
| 11-28 h | 32.0 | +2.6 | +2.4 | +1.0 | -1.6 | -0.6 | +0.3 | -2.5 | — | — | — |
| 11-29 h | 37.8 | +2.9 | +3.9 | +2.8 | +1.9 | +0.7 | +0.0 | +0.9 | — | — | — |
| 11-30 h | 30.1 | +3.2 | +3.4 | +3.6 | +0.1 | +0.2 | +3.4 | +2.4 | — | — | — |
| 12-01 | 29.3 | +3.2 | +2.5 | +2.1 | +0.0 | -0.3 | +0.5 | -0.2 | +0.2 | +0.7 | -0.1 |
| 12-02 | 34.9 | +3.5 | +4.2 | +2.2 | +0.9 | -0.8 | -1.4 | +0.2 | -0.8 | +1.3 | -0.4 |
| 12-03 | 42.2 | +3.7 | +4.9 | +2.1 | +0.8 | +0.1 | -0.6 | -0.2 | -0.7 | +1.3 | -0.8 |

## Daily verification of precip chances

Chance (%) of ≥0.01" in each 6-hour block, 06-12/12-18/18-00/00-06 UTC, against the observed precip and which blocks were wet.

| Date | Observed | GFS_MOS | NBM | ENS | GEFS | HRRRCAST | REFS | NBM_QMD |
| --- | --- | --: | --: | --: | --: | --: | --: | --: |
| 12-01 | 0.00" (dry) | 1/1/2/0 | 2/1/1/2 | 0/0/0/0 | 0/0/0/0 | 24h 6% | 24h 0% | 0/0/0/0 |
| 12-02 | 0.00" (dry) | 0/0/1/2 | 1/1/1/1 | 0/0/0/0 | 0/0/0/0 | 24h 6% | 24h 0% | 0/0/0/0 |
| 12-03 | 0.00" (dry) | 1/0/2/3 | 0/1/0/0 | 0/0/0/0 | 0/0/0/0 | 24h 6% | 24h 0% | 0/0/0/0 |

## Today so far (2026-12-04, through 2026-12-04T13:51Z)

This is the day in progress (not the target day), scored against the runs submitted before its deadline. Observed so far: high 51.1 °F, low 42.1 °F, max wind 10 kt, precip 0.00" (8 hourly obs).

Temp bias/MAE are over the hourly obs so far. High/low columns show the model's daily value and (in brackets) its difference from the observed extreme so far; "pending" means the model's expected time of that extreme hasn't passed, so the observed value can still change.

| Model | Run | Temp bias | Temp MAE | High (err) | Low (err) | Wind bias | Precip so far | Precip err |
| --- | --- | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 03/18Z | -2.2 | 2.2 | 54 (+3) pending | 44 (+2) | -0.2 | 0.01 | +0.01 |
| RRFS | 03/18Z | -1.6 | 1.7 | 57 (+6) pending | 44 (+2) | -2.1 | 0.00 | +0.00 |
| IFS | 03/12Z | -0.9 | 1.9 | 55 (+4) pending | 46 (+4) | +0.1 | 0.01 | +0.01 |
| IFS_HRES | 03/12Z | -2.8 | 2.8 | 56 (+5) pending | 44 (+2) | -0.6 | 0.01 | +0.01 |
| GFS | 03/12Z | +0.7 | 1.4 | 57 (+6) pending | 48 (+6) | +0.0 | 0.00 | +0.00 |
| GFS_MOS | 03/12Z | -1.9 | 3.0 | 60 (+9) pending | 43 (+1) | -1.2 | — | — |
| NBM | 03/20Z | -3.3 | 3.3 | 59 (+8) pending | 43 (+1) | -0.1 | — | — |
| USL | 03/12Z | -2.3 | 2.3 | 59 (+8) pending | 44 (+2) | +0.4 | 0.00 | +0.00 |
| ENS | 03/06Z | -3.6 | 3.6 | 56 (+4) pending | 43 (+1) | -0.2 | 0.01 | +0.01 |
| GEFS | 03/12Z | -0.9 | 2.1 | 56 (+5) pending | 47 (+5) | -0.7 | 0.01 | +0.01 |

## Clouds so far today (2026-12-04, observed vs forecast)

Cloud cover (%) each hour of the day in progress. GOES = satellite cloud fraction within 15 km of the station (GOES-19 Clear Sky Mask, the scan nearest the top of the hour); at night it relies on infrared and often misses low stratus and fog, so trust METAR then. METAR = the station's sky cover (highest layer: FEW 19, SCT 44, BKN 75, OVC 100; automated stations see only up to 12,000 ft), from the report nearest the hour. Model columns are the runs submitted for today (* = averaged over the preceding interval). Context only, not scored.

| UTC | Local (EST) | GOES | METAR | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-04 06Z | Fri 01:00 | 100 |  | 98 | 100 | 94 | 98 | 100 | 19 | 79 | 100 | 98 | 100 |
| 12-04 07Z | Fri 02:00 | 100 | 75 | 100 | 100 |  | 99 |  |  | 80 | 100 | 98 | 100 |
| 12-04 08Z | Fri 03:00 | 100 | 75 | 100 | 100 |  | 100 |  |  | 88 | 100 | 98 | 100 |
| 12-04 09Z | Fri 04:00 | 100 | 75 | 100 | 100 | 100 | 100 | 100 | 19 | 86 | 100 | 98 | 100 |
| 12-04 10Z | Fri 05:00 | 100 | 75 | 100 | 100 |  | 100 |  |  | 88 | 100 | 98 | 100 |
| 12-04 11Z | Fri 06:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 92 | 100 | 99 | 100 |
| 12-04 12Z | Fri 07:00 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 75 | 93 | 100 | 100 | 100 |
| 12-04 13Z | Fri 08:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 90 | 100 | 100 | 100 |
| 12-04 14Z | Fri 09:00 | 100 | 100 | 100 | 100 |  | 100 |  |  | 90 | 100 | 100 | 100 |

## Dewpoint so far today (2026-12-04, observed vs forecast)

Observed dewpoint (°F) and RH (%) from the METAR nearest each hour, against the dewpoint of the runs submitted for today. Bias so far = forecast - observed over the hours both have (positive = too moist). A model running too moist often runs its low too warm, too dry its low too cold. Context only, not scored.

| UTC | Local (EST) | Obs Td | Obs RH | HRRR | RRFS | IFS | IFS_HRES | GFS | GFS_MOS | NBM | USL | ENS | GEFS |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-04 07Z | Fri 02:00 | 42.1 | 90 | 42.9 | 44.4 |  | 42.0 |  |  |  | 41.0 | 41.9 | 42.9 |
| 12-04 08Z | Fri 03:00 | 42.1 | 93 | 42.8 | 44.5 |  | 42.2 |  |  |  | 40.0 | 41.8 | 42.8 |
| 12-04 09Z | Fri 04:00 | 42.1 | 80 | 43.2 | 45.2 | 43.2 | 42.4 | 42.7 | 39.0 | 41.0 | 40.0 | 41.7 | 42.7 |
| 12-04 10Z | Fri 05:00 | 42.1 | 80 | 44.4 | 45.9 |  | 42.5 |  |  |  | 40.0 | 41.8 | 42.4 |
| 12-04 11Z | Fri 06:00 | 42.1 | 77 | 45.1 | 46.0 |  | 42.8 |  |  |  | 40.0 | 41.9 | 42.0 |
| 12-04 12Z | Fri 07:00 | 42.1 | 77 | 45.3 | 45.7 | 44.0 | 43.2 | 41.8 | 38.0 | 41.0 | 40.0 | 42.1 | 41.7 |
| 12-04 13Z | Fri 08:00 | 42.1 | 74 | 45.1 | 45.1 |  | 43.9 |  |  |  | 40.0 | 42.5 | 41.2 |
| 12-04 14Z | Fri 09:00 | 42.1 | 71 | 45.7 | 45.2 |  | 44.2 |  |  |  | 40.0 | 43.0 | 40.6 |
| Bias so far |  |  |  | +2.2 | +3.1 | +1.5 | +0.8 | +0.1 | -3.6 | -1.1 | -2.0 | +0.0 | -0.1 |

## Newest runs vs obs so far today (2026-12-04)

The runs that have come out since today's deadline (HRRR, RRFS, IFS, GFS, GFS_MOS, NBM; fetched 2026-12-04 14:30Z), against the METAR nearest each hour since each run's first valid time. These runs are not scored for today; use them to judge whether the newest guidance has the current pattern right before trusting what it says for the target day. A run already a few degrees off a few hours in usually stays off. Compare its bias with the submitted run of the same model over the same hours: if the newest run is no better, its change for the target day deserves less weight. Text guidance (GFS_MOS, NBM) often starts after the last report, so it has no hours to compare yet.

How each run is doing so far (forecast - observed; Hours = hours compared). Cloud bias is in percentage points against the METAR sky cover. Precip = the run's total since its first valid time / what was observed over the same span:

| Model | Run | From | Hours | Temp bias | Temp MAE | Submitted run temp bias | Td bias | Wind bias | Cloud bias | Precip fcst / obs |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| HRRR | 04/06Z | 07Z | 8 | -3.0 | 3.0 | -2.1 | -0.3 | -0.6 | +12 | 0.01 / 0.00 |
| RRFS | 04/18Z | 19Z | 0 | — | — | — | — | — | — | — |
| IFS | 04/12Z | 15Z | 0 | — | — | — | — | — | — | — |
| GFS | 04/12Z | 15Z | 0 | — | — | — | — | — | — | — |
| GFS_MOS | 04/12Z | 18Z | 0 | — | — | — | — | — | — | — |
| NBM | 04/20Z | 00Z | 0 | — | — | — | — | — | — | — |

Rest of today (after the last report to 06Z; hourly values, so 3-hourly guidance can miss the true extreme). Day high/low = the run's extreme for the rest of the day combined with the observed high 51.1 / low 42.1 °F so far:

| Model | Run | Hours left | Max T | Min T | Max wind | Day high | Day low |
| --- | --- | --: | --: | --: | --: | --: | --: |
| HRRR | 04/06Z | 16 | 55.6 | 49.0 | 15.7 | 55.6 | 42.1 |
| RRFS | 04/18Z | 12 | 55.2 | 51.5 | 15.7 | 55.2 | 42.1 |
| IFS | 04/12Z | 6 | 54.1 | 51.0 | 16.1 | 54.1 | 42.1 |
| GFS | 04/12Z | 6 | 53.6 | 50.9 | 19.7 | 53.6 | 42.1 |
| GFS_MOS | 04/12Z | 5 | 55.0 | 53.0 | 15.0 | 55.0 | 42.1 |
| NBM | 04/20Z | 3 | 55.0 | 54.0 | 12.0 | 55.0 | 42.1 |

Hour by hour (°F, kt; obs blank after the last report):

| UTC | Local (EST) | Obs T | Obs Td | Obs wind | HRRR T | HRRR Td | HRRR wind | RRFS T | RRFS Td | RRFS wind | IFS T | IFS Td | IFS wind | GFS T | GFS Td | GFS wind | GFS_MOS T | GFS_MOS Td | GFS_MOS wind | NBM T | NBM Td | NBM wind |
| --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 12-04 07Z | Fri 02:00 | 45.0 | 42.1 | 4 | 43.4 | 42.0 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 08Z | Fri 03:00 | 44.1 | 42.1 | 5 | 43.0 | 41.7 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 09Z | Fri 04:00 | 48.0 | 42.1 | 9 | 43.5 | 41.4 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 10Z | Fri 05:00 | 48.0 | 42.1 | 7 | 44.1 | 40.9 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 11Z | Fri 06:00 | 48.9 | 42.1 | 7 | 45.3 | 40.8 | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 12Z | Fri 07:00 | 48.9 | 42.1 | 7 | 45.1 | 41.5 | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 13Z | Fri 08:00 | 50.0 | 42.1 | 8 | 46.9 | 42.2 | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 14Z | Fri 09:00 | 51.1 | 42.1 | 10 | 48.7 | 44.0 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 15Z | Fri 10:00 |  |  |  | 49.0 | 45.5 | 9 |  |  |  | 52.8 | 42.8 | 11 | 51.6 | 41.3 | 8 |  |  |  |  |  |  |
| 12-04 16Z | Fri 11:00 |  |  |  | 50.8 | 47.0 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 17Z | Fri 12:00 |  |  |  | 51.3 | 47.6 | 11 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 18Z | Fri 13:00 |  |  |  | 51.3 | 46.7 | 11 |  |  |  | 51.0 | 45.8 | 16 | 50.9 | 46.7 | 20 | 53.0 | 45.0 | 14 |  |  |  |
| 12-04 19Z | Fri 14:00 |  |  |  | 51.6 | 47.5 | 14 | 52.1 | 46.8 | 16 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 20Z | Fri 15:00 |  |  |  | 50.9 | 48.7 | 14 | 52.6 | 46.7 | 14 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 21Z | Fri 16:00 |  |  |  | 51.2 | 47.9 | 16 | 52.6 | 47.6 | 13 | 54.1 | 48.0 | 15 | 52.6 | 46.3 | 18 | 55.0 | 48.0 | 15 |  |  |  |
| 12-04 22Z | Fri 17:00 |  |  |  | 51.5 | 49.9 | 15 | 51.5 | 46.5 | 11 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-04 23Z | Fri 18:00 |  |  |  | 52.5 | 51.1 | 14 | 52.1 | 49.2 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-05 00Z | Fri 19:00 |  |  |  | 53.3 | 52.0 | 13 | 52.8 | 50.4 | 11 | 53.9 | 50.3 | 14 | 53.2 | 48.6 | 15 | 54.0 | 49.0 | 13 | 55.0 | 52.0 | 12 |
| 12-05 01Z | Fri 20:00 |  |  |  | 53.7 | 52.5 | 12 | 52.7 | 51.2 | 11 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-05 02Z | Fri 21:00 |  |  |  | 54.4 | 53.4 | 10 | 52.1 | 50.7 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-05 03Z | Fri 22:00 |  |  |  | 55.5 | 54.5 | 10 | 52.8 | 51.5 | 9 | 53.5 | 51.7 | 10 | 53.6 | 51.5 | 13 | 55.0 | 51.0 | 10 | 55.0 | 54.0 | 9 |
| 12-05 04Z | Fri 23:00 |  |  |  | 55.6 | 54.9 | 9 | 53.2 | 52.5 | 8 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-05 05Z | Sat 00:00 |  |  |  | 55.0 | 54.0 | 8 | 53.6 | 53.3 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |
| 12-05 06Z | Sat 01:00 |  |  |  | 54.3 | 53.4 | 8 | 55.2 | 54.8 | 5 | 53.8 | 53.0 | 7 | 52.7 | 51.3 | 8 | 54.0 | 51.0 | 9 | 54.0 | 54.0 | 8 |

## Raw data

- Forecast (all models, ensemble members, consensus weights): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/forecast.json
- Verification (every day, every model, observations, PoP calibration): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/verification.json
- Today so far: https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/today.json
- Cloud forecast vs observed per scored run (not scored): https://jameslarsonclimate.github.io/website/weather-forecasts/data/wxchallenge/cloud_context.json
- NWS Area Forecast Discussion (CLE): https://forecast.weather.gov/product.php?site=cle&issuedby=cle&product=afd&format=ci&version=1&glossary=1
- Human page: https://jameslarsonclimate.github.io/website/weather-forecasts/wxchallenge/
