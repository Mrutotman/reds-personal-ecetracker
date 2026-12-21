// PRC Board of Electronics Engineering — Enhanced Table of Specifications (Res. 2022-10)
// Source: https://www.prc.gov.ph/sites/default/files/EE2022-10%20TOS.pdf
// Each subject = 100 items. Line = [id, topic, items].
// Passing (RA 9292 Sec. 18): general average >= 70%, no subject below 60%.
window.TOS = [
  { id: "MATH", name: "Mathematics", weight: 20, courses: [
    { no: 1, name: "Differential Calculus", lines: [
      ["MATH-1.1", "Functions, continuity and limits", 2],
      ["MATH-1.2", "Derivatives and applications", 3],
      ["MATH-1.3", "Higher-order derivatives", 3],
      ["MATH-1.4", "Parametric equations", 4],
      ["MATH-1.5", "Partial differentiation", 3]]},
    { no: 2, name: "Integral Calculus", lines: [
      ["MATH-2.1", "Integration concepts / formulas", 2],
      ["MATH-2.2", "Integration techniques", 4],
      ["MATH-2.3", "Improper integrals", 3],
      ["MATH-2.4", "Applications of integrals", 4],
      ["MATH-2.5", "Multiple integration and applications", 2]]},
    { no: 3, name: "Differential Equations", lines: [
      ["MATH-3.1", "First-order, first-degree ODE and applications", 6],
      ["MATH-3.2", "Higher-order ODE and applications", 4],
      ["MATH-3.3", "Laplace transforms, inverses and applications", 5]]},
    { no: 4, name: "Advanced Engineering Mathematics for ECE", lines: [
      ["MATH-4.1", "Complex numbers and applications", 2],
      ["MATH-4.2", "Series and transforms", 4],
      ["MATH-4.3", "Ordinary and partial differential equations", 3],
      ["MATH-4.4", "Simultaneous linear and non-linear equations", 3],
      ["MATH-4.5", "Numerical differentiation, integration and optimization", 3]]},
    { no: 5, name: "Engineering Data Analysis", lines: [
      ["MATH-5.1", "Obtaining data", 2],
      ["MATH-5.2", "Statistical sampling, distributions and intervals", 5],
      ["MATH-5.3", "Test of hypothesis", 2],
      ["MATH-5.4", "Regression and correlation", 2],
      ["MATH-5.5", "Design of experiments", 4]]},
    { no: 6, name: "Electromagnetics (math part)", lines: [
      ["MATH-6.1", "Vector analysis", 3],
      ["MATH-6.2", "Directional derivative, gradient, divergence, curl", 3],
      ["MATH-6.3", "Integral theorems: Green, divergence, Stokes", 3]]},
    { no: 7, name: "Signals, Spectra & Signal Processing (math part)", lines: [
      ["MATH-7.1", "Z-transforms", 2],
      ["MATH-7.2", "Convolution", 3],
      ["MATH-7.3", "Correlation", 3]]},
    { no: 8, name: "Feedback and Control Systems (math part)", lines: [
      ["MATH-8.1", "Pole and zero determination", 2],
      ["MATH-8.2", "Transient response", 3],
      ["MATH-8.3", "Block diagram and signal flow", 3]]}
  ]},
  { id: "GEAS", name: "General Engineering & Applied Sciences", weight: 20, courses: [
    { no: 1, name: "Chemistry for Engineers", lines: [
      ["GEAS-1.1", "Energy (electrochemistry, fuels, nuclear)", 3],
      ["GEAS-1.2", "Chemistry of engineering materials", 3],
      ["GEAS-1.3", "Chemistry of nanomaterials", 2],
      ["GEAS-1.4", "Chemistry of the environment; special topics", 2]]},
    { no: 2, name: "Physics for Engineers", lines: [
      ["GEAS-2.1", "Kinematics, dynamics, work-energy-power, impulse-momentum, rotation", 5],
      ["GEAS-2.2", "Dynamics of rotation, elasticity, oscillations / waves", 4],
      ["GEAS-2.3", "Fluids, heat transfer", 2],
      ["GEAS-2.4", "Electrostatics, electricity, magnetism, optics", 4]]},
    { no: 3, name: "Engineering Economics", lines: [
      ["GEAS-3.1", "Introduction and terms", 1],
      ["GEAS-3.2", "Money-time relationships, equivalence, basic economy studies", 2],
      ["GEAS-3.3", "Decisions under certainty", 1],
      ["GEAS-3.4", "Decisions recognizing risk / admitting uncertainty", 2]]},
    { no: 4, name: "Engineering Management", lines: [
      ["GEAS-4.1", "Evolution of management theory; management functions", 2],
      ["GEAS-4.2", "Planning, leading, organizing, controlling", 4],
      ["GEAS-4.3", "Managing product and service operations", 1],
      ["GEAS-4.4", "Managing marketing and finance functions", 2]]},
    { no: 5, name: "Technopreneurship 101", lines: [
      ["GEAS-5.1", "Intro, customers, value proposition; ethics, CSR, globalization", 3],
      ["GEAS-5.2", "Market identification; competitive advantage", 2],
      ["GEAS-5.3", "Business models; intellectual property", 2],
      ["GEAS-5.4", "Business plan, financial analysis, accounting, raising capital", 3]]},
    { no: 6, name: "Physics 2", lines: [
      ["GEAS-6.1", "Thermodynamics, condensed matter, atomic / nuclear", 4],
      ["GEAS-6.2", "Electricity, magnetism, EM induction", 3],
      ["GEAS-6.3", "Inductance / AC", 2],
      ["GEAS-6.4", "Optics", 1]]},
    { no: 7, name: "Materials Science and Engineering", lines: [
      ["GEAS-7.1", "Atomic structure, bonding, crystalline vs non-crystalline", 2],
      ["GEAS-7.2", "Imperfections, diffusion, mechanical properties, alloy processing", 2],
      ["GEAS-7.3", "Ceramics, polymers, composites", 2],
      ["GEAS-7.4", "Electrical, dielectric, magnetic, optical, thermal properties", 2]]},
    { no: 8, name: "Computer Programming", lines: [
      ["GEAS-8.1", "OOP, UML, object-oriented analysis and design", 4],
      ["GEAS-8.2", "Programming language fundamentals (basic + advanced)", 3],
      ["GEAS-8.3", "Exception handling", 1],
      ["GEAS-8.4", "GUI programming", 2]]},
    { no: 9, name: "Environmental Science and Engineering", lines: [
      ["GEAS-9.1", "Nature, ecology, natural systems and resources", 4],
      ["GEAS-9.2", "Environmental concerns and crises", 2],
      ["GEAS-9.3", "Environmental impact assessment", 2],
      ["GEAS-9.4", "Sustainable development", 2]]},
    { no: 10, name: "ECE Laws, Contracts, Ethics, Standards & Safety", lines: [
      ["GEAS-10.1", "Laws, obligations and contracts", 2],
      ["GEAS-10.2", "ECE pledge, CSC guidelines, board exam, PRC regulation", 3],
      ["GEAS-10.3", "Practicing the ECE profession", 1],
      ["GEAS-10.4", "Other ECE statutes, safety standards, PEC codes", 4]]},
    { no: 11, name: "Computer-Aided Drafting", lines: [
      ["GEAS-11.1", "CAD environment, snapping, dimensioning, plotting", 2]]}
  ]},
  { id: "ELEX", name: "Electronics Engineering", weight: 30, courses: [
    { no: 1, name: "DC Electrical Circuits", lines: [
      ["ELEX-1.1", "Resistive networks", 2],
      ["ELEX-1.2", "Mesh and node equations", 3],
      ["ELEX-1.3", "Network theorems", 3],
      ["ELEX-1.4", "Transient analysis", 1],
      ["ELEX-1.5", "DC network problems", 3]]},
    { no: 2, name: "AC Electrical Circuits", lines: [
      ["ELEX-2.1", "AC network problems", 3],
      ["ELEX-2.2", "Impedance and admittance", 2],
      ["ELEX-2.3", "Resonance", 2],
      ["ELEX-2.4", "Power in AC circuits", 2],
      ["ELEX-2.5", "Two-port parameters and transfer functions", 3]]},
    { no: 3, name: "Electromagnetics", lines: [
      ["ELEX-3.1", "Steady electric and magnetic fields", 2],
      ["ELEX-3.2", "Dielectric and magnetic materials", 2],
      ["ELEX-3.3", "Coupled and magnetic circuits", 2],
      ["ELEX-3.4", "Time-varying fields, Maxwell's equations", 2]]},
    { no: 4, name: "Electronic Devices and Circuits", lines: [
      ["ELEX-4.1", "Diode wave shaping; special diodes", 3],
      ["ELEX-4.2", "BJT and FET small-signal analysis", 4],
      ["ELEX-4.3", "Diode equivalent circuits", 1],
      ["ELEX-4.4", "Voltage multipliers, power supply, regulation", 2],
      ["ELEX-4.5", "BJT and FET (dc / biasing)", 4]]},
    { no: 5, name: "Electronic Circuit Analysis and Design", lines: [
      ["ELEX-5.1", "BJT and FET frequency response", 4],
      ["ELEX-5.2", "Cascade and cascode connections", 2],
      ["ELEX-5.3", "Current mirrors and current sources", 1],
      ["ELEX-5.4", "Differential and operational amplifiers", 2],
      ["ELEX-5.5", "Feedback, oscillators, filters", 5]]},
    { no: 6, name: "Electronic Systems and Design", lines: [
      ["ELEX-6.1", "SCR, UJT, PUT, TRIAC, DIAC, thyristors", 2],
      ["ELEX-6.2", "Optoelectronic devices and sensors", 1],
      ["ELEX-6.3", "Transducers, data acquisition, interfacing", 1],
      ["ELEX-6.4", "Programmable logic controllers", 1],
      ["ELEX-6.5", "BMS, HVAC, security, AV and lighting controls", 3]]},
    { no: 7, name: "Logic Circuits and Switching Theory", lines: [
      ["ELEX-7.1", "Boolean algebra and logic gates", 3],
      ["ELEX-7.2", "Minimization of combinational logic", 4],
      ["ELEX-7.3", "Sequential logic circuits", 3],
      ["ELEX-7.4", "Algorithmic state machines (ASM)", 1],
      ["ELEX-7.5", "Asynchronous sequential logic", 1]]},
    { no: 8, name: "Microprocessor & Microcontroller Systems", lines: [
      ["ELEX-8.1", "Microprocessor unit", 3],
      ["ELEX-8.2", "Memory subsystem", 2],
      ["ELEX-8.3", "I/O subsystem", 2],
      ["ELEX-8.4", "ISA and assembly programming", 2],
      ["ELEX-8.5", "Microcontrollers", 3]]},
    { no: 9, name: "Feedback and Control Systems", lines: [
      ["ELEX-9.1", "Block diagrams and signal-flow graphs", 1],
      ["ELEX-9.2", "LTI systems and transient analysis", 1],
      ["ELEX-9.3", "System modeling and transfer functions", 2],
      ["ELEX-9.4", "Poles / zeros, root locus, stability", 2],
      ["ELEX-9.5", "Steady state and frequency response", 2]]}
  ]},
  { id: "EST", name: "Electronic Systems & Technologies", weight: 30, courses: [
    { no: 1, name: "Signals, Spectra, Signal Processing", lines: [
      ["EST-1.1", "Classification and characteristics of signals", 2],
      ["EST-1.2", "Sampling theorem and aliasing", 2],
      ["EST-1.3", "Difference equations for FIR and IIR filters", 3],
      ["EST-1.4", "Convolution, correlation, Z / Fourier transforms, filtering", 3]]},
    { no: 2, name: "Principles of Communications", lines: [
      ["EST-2.1", "Introduction to communication systems", 4],
      ["EST-2.2", "Noise", 5],
      ["EST-2.3", "AM, SSB, FM", 6],
      ["EST-2.4", "Radio receivers", 3],
      ["EST-2.5", "Pulse / digital modulation, broadband systems", 7]]},
    { no: 3, name: "Digital Communications", lines: [
      ["EST-3.1", "Intro to digital communication systems", 2],
      ["EST-3.2", "PAM, PWM, PPM, PCM", 3],
      ["EST-3.3", "ASK, FSK, PSK, QAM", 4],
      ["EST-3.4", "Information theory, error detection", 2],
      ["EST-3.5", "FDM, TDM, WDM, FDMA, CDMA, TDMA", 4]]},
    { no: 4, name: "Transmission and Antenna Systems", lines: [
      ["EST-4.1", "Transmission lines, matching, Smith chart", 5],
      ["EST-4.2", "Radio wave propagation, power density, field strength", 8],
      ["EST-4.3", "Antenna systems", 6],
      ["EST-4.4", "Waveguides, fiber optics", 4]]},
    { no: 5, name: "Electronics 3: Electronic Systems and Design", lines: [
      ["EST-5.1", "Optoelectronics, sensors, transducers", 2],
      ["EST-5.2", "Interfacing, PLCs", 2],
      ["EST-5.3", "BMS, HVAC, security, AV, lighting, SCADA, fire safety", 3]]},
    { no: 6, name: "Data Communications", lines: [
      ["EST-6.1", "Intro, categories, configurations, topology", 5],
      ["EST-6.2", "Transmission modes, 2-wire vs 4-wire", 4],
      ["EST-6.3", "Synchronization, network components, security, cryptography", 3],
      ["EST-6.4", "OSI, SNA, TCP/IP, character / bit-oriented protocols", 5],
      ["EST-6.5", "LAN / MAN / WAN / GAN, ISDN / B-ISDN", 3]]}
  ]}
];
