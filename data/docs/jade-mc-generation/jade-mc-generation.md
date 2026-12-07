This document describes the production and analysis of simulated (Monte Carlo, MC) event samples for JADE.

1. ["Stages of simulation"](#stages)
2. ["Which generators to use"](#generators)
3. ["Most important settings"](#settings)
4. ["Detector simulation"](#simulation)
5. ["The complete chain"](#chain)

## <a name="stages">"Stages of simulation"</a>

The simulation of the events observed in the JADE detector can be split into two large stages: the simulation of
the final state of the e<sup>+</sup>e<sup>-</sup> collision and the simulation of the detector response to it.

The first step of the simulation of the final state is the production of partons, i.e. quarks, gluons or other
elementary particles. This step is described by the MC event generators precisely up to some fixed order of
perturbation theory. In the next step the radiation of the produced particles is simulated with the so-called
parton shower algorithm, which improves the description of the final state. Then the hadronisation process is
simulated: the coloured partons (quarks and gluons) are recombined and/or split to form colourless particles,
hadrons. Finally the decays of unstable particles are simulated. The result is a set of stable or relatively
long-lived particles: typically pions, electrons, muons, photons, protons, neutrons, kaons and a tiny fraction of
undecayed heavier hadrons.

## <a name="generators">"Which generators to use?"</a>

The most common processes in $e^+e^-$ collisions can be simulated by many modern MC event generators,
e.g. $e^+e^-\rightarrow q\bar{q}$ can be simulated by Pythia8, SHERPA, Herwig7 or WHIZARD.
For more complicated final states, higher order corrections or physics beyond the Standard Model,
specialised generators can be used.

The JADE software repository also contains the generators of the historic JADE productions
(JETSET 6.3/7.4, PYTHIA 5.7, HERWIG 5.8/5.9, ARIADNE 4.08 and COJETS 6.23), which can be used, e.g., to
reproduce old results.

## <a name="settings">"Most important settings"</a>

The most important general settings are the energy of the beams and the initial and final state radiation.
The energy of the beams should match the energy of the JADE beams in the simulated data-taking period; the run
periods and their beam energies are listed in `jadesoft/info/jaderuns.dat` of the JADE software, see also
[About JADE](/docs/jade-about). The output of the MC event generators should be written in a format that
`convert_hepmc_to_jade` reads, e.g. HepMC2, HepMC3, HEPEVT or LHEF.

## <a name="simulation">"Detector simulation"</a>

The detector response is simulated by the JADE program `mcjade`. It tracks the generated particles through the
detector and simulates its response with a fast, parametrised description of many effects: the smearing of the
energies of photons and electrons, the photon conversions in the material in front of the calorimeter, the absorption
losses and the shower profiles in the lead glass calorimeter. The parameters are chosen to give the best match to the
data observed in the JADE detector. The result is written in the `BOS` format and is then reconstructed by `superv`
in the same way as the real data.

The detector configuration of the simulated period is selected in the steering card of `mcjade` with the date
(`YEAR`, `MONTH`, `DAY`); e.g. the vertex chamber is simulated from May 1984 on, the old beam pipe geometry before.
A toy simulation of the muon chambers can be switched on with the card `MUMC ON`.

## <a name="chain">"The complete chain"</a>

The events from a modern generator must first be converted into the `CPROD` format accepted by the
JADE software with the `convert_hepmc_to_jade` utility:

```
convert_hepmc_to_jade -i hepmc3 -o jade events.hepmc3 events.cprod -e Mode=0
```

The complete processing chain is then:

1. event generation, e.g. Pythia8 → HepMC3 file;
2. `convert_hepmc_to_jade` → `CPROD` file;
3. `mcjade` → simulated detector response (BOS);
4. `superv` → reconstructed events (BOS);
5. `ze4v`, `jzread`, `jtjob` → HBOOK ntuple, converted to ROOT with `jade_h2root`;
6. the physics analysis.

The test suite of the [JADE software](/docs/jade-getting-started) runs this chain for several samples
(hadronic events at 34.6 and 43.8 GeV, the latter with the detector configuration of 1985,
$e^+e^-\rightarrow\mu^+\mu^-$ at 34.6 GeV, simple two-particle samples) and also the chain with the old generator
PYTHIA 5.7. It contains the Pythia8 main program (`test/src/pythia8_JADE.cc`) and the steering cards (`test/cards`)
that can be used as a starting point.
