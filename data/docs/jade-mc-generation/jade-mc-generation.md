This document describes the production of simulated (Monte Carlo) event samples for JADE.

1. ["Stages of the simulation"](#stages)
2. ["Which generators to use"](#generators)
3. ["Most important settings"](#settings)
4. ["Simulation of the detector"](#detector)
5. ["Examples"](#examples)

## <a name="stages">"Stages of the simulation"</a>

The simulation of the events observed in the JADE detector has two large stages: the simulation of the final state
of the e<sup>+</sup>e<sup>-</sup> collision, and the simulation of the response of the detector to the particles of
that final state.

The first step of the simulation of the final state is the production of partons, i.e. quarks, gluons or other
elementary particles. MC event generators describe this step precisely to some fixed order of perturbation theory.
The next step is the simulation of the radiation of the produced particles, the parton shower, which improves the
description of the final state. After the parton shower the hadronisation is simulated: the coloured partons (quarks
and gluons) are recombined and split to form colourless particles, hadrons. Finally the decays of the unstable
particles are simulated. The result is a set of stable or relatively long-lived particles, typically pions,
electrons, muons, photons, protons, neutrons, kaons and a small fraction of undecayed heavier hadrons.

## <a name="generators">"Which generators to use?"</a>

The most common processes of e<sup>+</sup>e<sup>-</sup> collisions can be simulated by many modern MC event
generators. For example, e<sup>+</sup>e<sup>-</sup> → q q̄ can be simulated with Pythia 8, Sherpa, Herwig 7 or
WHIZARD. For processes with more complicated final states, with higher order corrections, or beyond the Standard Model,
specific generators can be used.

The generators used for the historic JADE productions (JETSET 6.3 and 7.4, PYTHIA 5.7, HERWIG 5.8 and 5.9, ARIADNE
4.08, COJETS 6.23) are kept in the [JADE software](https://github.com/andriish/JADE) and can still be run.

## <a name="settings">"Most important settings"</a>

The most important general settings are the energy of the beams and the initial and final state radiation. The
energy of the beams should match the energy of the JADE beams in the simulated data taking period (see the
[run periods](/docs/jade-about)).

The output of the generator should be written in a format that the `convert` utility of the JADE software reads,
e.g. HepMC2, HepMC3 or LHEF.

## <a name="detector">"Simulation of the detector"</a>

The generated events are converted with `convert_hepmc_to_jade` (directory `convert/`) into the CPROD format, the input of the JADE detector simulation:

    convert_hepmc_to_jade -i hepmc3 -o jade events.hepmc3 events.cprod

The detector simulation `mcjade` of the JADE software tracks the particles through the detector and simulates its
response, with a fast, parametrised description of many effects (the smearing of the energies of photons and
electrons, gamma conversions, absorption losses, the shapes of the showers in the lead glass). The configuration of
the detector is chosen by a date (control cards `YEAR`, `MONTH`, `DAY`), which should be in the simulated data taking
period. The output of `mcjade` is reconstructed with `superv` and analysed in the same way as the data, see
[Understanding JADE software](/docs/jade-software).

## <a name="examples">"Examples"</a>

The test suite of the JADE software (directory `test/`, run with `jadetest.sh`) runs the whole chain: Pythia 8 →
HepMC3 → `convert` → `mcjade` → `superv` → `ze4v` → `jzread` → `jtjob` → ROOT, for example for e<sup>+</sup>e<sup>-</sup>
→ hadrons at 43.8 GeV with the detector configuration of 1985 and e<sup>+</sup>e<sup>-</sup> → μ<sup>+</sup>μ<sup>-</sup>
at 34.6 GeV, and also the chain with the old generator PYTHIA 5.7. The steering cards of all programs are in
`test/cards`, and they are a good starting point for a new production.
