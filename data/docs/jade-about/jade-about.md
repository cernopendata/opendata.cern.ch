The JADE experiment was one of the experiments at the PETRA e<sup>+</sup>e<sup>-</sup> storage ring at DESY in Hamburg,
Germany. Its scientific programme aimed at answering a series of fundamental questions such as:

*   What is the dynamics of the strong interaction that binds quarks inside ordinary matter?

You can find more information on the JADE detector and physics on the [JADE website](https://wwwjade.mpp.mpg.de/).

## About JADE History

The JADE experiment took data from June 1979 to November 1986 at centre-of-mass energies between 12 and 46.8 GeV,
most of them between 22 and 46.8 GeV. Since 1997 a group at the University of Aachen, now located at the MPI for
Physics in Munich, has re-analysed the data taken during that time. New theoretical calculations developed during and
after the running of the LEP experiments are applied to the data, which gives a unique access to this energy range.

## About JADE Data

The following are provided through this portal:

*   Primary datasets

    *   The [JADE data tapes](/record/26999): all 2863 files of the 166 archived JADE data tapes (about 620 GB), in the
        FPACK format in which they were written.
    *   The same tape files grouped into
        [datasets](/search?q=&f=experiment%3AJADE&f=type%3ADataset&l=list&order=desc&p=1&s=10&sort=mostrecent):
        one dataset per year and selection for the collision data (1979–1986), and one per year for the simulated
        events. Each dataset lists its numbers of events and runs, its centre-of-mass energies and its tapes.

*   Software tools

    *   The [JADE software](/docs/jade-software), maintained in the
        [JADE GitHub repository](https://github.com/andriish/JADE). It builds natively on Linux and macOS, and
        official containers provide the complete JADE software environment
        (see [Getting Started with JADE Open Data](/docs/jade-getting-started)).
    *   A test suite and [analysis examples](/docs/jade-getting-started#examples) that read the primary datasets,
        reconstruct the events and analyse them with Fortran or ROOT programs. The sources of the examples can be
        adapted and recompiled by the user to look at different features of JADE data. This requires a minimal
        understanding of the usage of the JADE software.
    *   Tools to simulate the response of the JADE detector to events produced by modern Monte Carlo event
        generators (see [Understanding JADE MC generation](/docs/jade-mc-generation)).
    *   The [JADE computing notes](/search?q=&f=experiment%3AJADE&f=type%3ASupplementaries&l=list&order=desc&p=1&s=10&sort=mostrecent)
        with the documentation of the original software.
    *   A legacy [Virtual Machine (VM)](/docs/jade-virtual-machine) image with an older version of the JADE
        software environment.

## The data tapes

Each tape `JADnnn` is a directory of files `fileNNN`. The files hold events in the FPACK format; the `fptobos` utility
of the JADE software converts them into the BOS format that the JADE software reads. An event consists of banks: the
`HEAD` bank with the run and event numbers, the date and the beam energy, the raw data of the detector components
(e.g. `JETC` for the jet chamber), and, after the reconstruction, banks with its results (e.g. `PATR` for the tracks,
`LGCL` for the lead glass clusters).

The reconstructed BOS files contain the information that is needed for the analysis: tracks with their hits,
calorimeter clusters, vertices, identified particles such as muons and electrons, and the information about the
event selection (triggers). A BOS file is not the final event interpretation with a simple list of particles, but the
best understanding of the event at the time of its reconstruction. For physics analyses the events are usually
further processed into ntuples with physics observables (HBOOK or ROOT format).

The content of the tapes was found by reading every file once with the `jadedatainfo` program of the JADE software:

*   The collision data are 24,597 runs (run numbers 2 to 30397). The simulated events (run number 0, about 5.2 million
    events) are on the tapes JAD001–JAD007.
*   The tapes contain the events at different stages of the data reduction: raw events, and events after the first
    (REDUC1) or the second (REDUC2) reduction, which carry the results of the reconstruction.
*   The tapes contain different selections of the same runs: a typical run is on about 13 tapes. The datasets of this
    portal therefore group the tapes into four selections by the median number of events per run of a tape (selection 1:
    3000 or more, selection 2: 300–3000, selection 3: 50–300, selection 4: fewer than 50). The sum of the events of all
    collision files, 78 million, counts many events several times; the number of distinct events is much smaller (an
    exact count needs a comparison of the event numbers on all tapes).
*   Most of the events are not e<sup>+</sup>e<sup>-</sup> annihilations but triggers on beam-gas and beam-wall
    interactions, cosmic muons, QED and two-photon processes and noise; the trigger was loose and the data acquisition
    removed online only events that were clearly not collisions. The integrated luminosity corresponds to about 45,000
    well reconstructed multihadronic events.

The tools of this catalogue, the programs and the SQLite database with the runs, events, energies and dates of every
tape file, are in the [datacatalog](https://github.com/andriish/JADE/tree/master/datacatalog) directory of the JADE
software.

## Run periods and luminosity

The table gives the integrated luminosity per year and the main centre-of-mass energies, from the JADE luminosity
file `jadesoft/info/lumi.dat` of the [JADE software](https://github.com/andriish/JADE) (luminosity per run period,
from the historic `TAKLUMI` printout). The same directory has the list of the run periods with their beam energies
(`jaderuns.dat`) and the shutdown periods of PETRA (`shutdown.dat`).

| Year | Integrated luminosity, pb<sup>-1</sup> | Main centre-of-mass energies, GeV |
|---|---|---|
| 1979 | 2.7 | 30–32 |
| 1980 | 7.5 | 33–37 |
| 1981 | 29.2 | 34, 35, 22, 14 |
| 1982 | 39.7 | 35 |
| 1983 | 11.2 | 40–45 (energy scan) |
| 1984 | 13.3 | 44, 46–47 |
| 1985 | 28.2 | 44, 38 |
| 1986 | 92.5 | 35 |
| Total | 224 | |

## Disclaimer

*   The open data are released under the [Creative Commons CC0 waiver](http://creativecommons.org/publicdomain/zero/1.0/).
*   Neither JADE nor CERN endorse any works, scientific or otherwise, produced using these data.
*   All released data samples will have a unique DOI that you are requested to cite in any applications or publications.
*   The primary datasets are complex: selection criteria need to be applied in order to analyse them, which requires
    some understanding of particle physics and of the functioning of the detector. The data cannot be viewed in simple
    data tables for spreadsheet-based analyses.
