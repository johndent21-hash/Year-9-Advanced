#!/usr/bin/env python3
"""NESA Stage 5 Core + Advanced-path dot points -> Numbat Year 9 Advanced skills, with a status.

Statuses
  Covered         practised by the listed skill(s)
  Partly covered  some of the dot point is practised; the note says what is not
  Year 10         not in NCM 9 Advanced (textbook scope chosen by the teacher), so left for Year 10
  Gap             in Year 9 scope (in the book or a Numbat Year 9 topic) but not practised in Numbat
  Class task      an investigation or tool-based task that auto-marked practice cannot replace

Mapping is by group (code AREA.g) with item overrides (code AREA.g.i). Built from the generators' actual
prompts (tools/sample_prompts.js -> verify/adv_prompts.json), not from skill titles.
Usage: python3 tools/nesa_map.py nesa/s5.json verify/adv_map.json OUT.json
"""
import json, sys

ADV_PATH = {'ALG-P-01', 'ALG-P-02', 'IND-P-01', 'IND-P-02', 'EQU-P-01', 'EQU-P-02', 'NLI-P-01', 'LIN-P-01', 'PRO-P-01', 'FNC-P-01',
            'LOG-P-01', 'TRG-P-02', 'VOL-P-01', 'ARE-P-01', 'DAT-P-01', 'RAT-P-01', 'RAT-P-02', 'TRG-P-01', 'POL-P-01'}
PATH_LABEL = {'ALG-P-01': 'Adv', 'ALG-P-02': 'Adv', 'IND-P-01': 'Adv', 'IND-P-02': 'Adv', 'EQU-P-01': 'Adv', 'EQU-P-02': 'Adv', 'NLI-P-01': 'Adv',
              'LIN-P-01': 'Adv', 'PRO-P-01': 'Adv', 'FNC-P-01': 'Adv', 'LOG-P-01': 'Adv', 'TRG-P-02': 'Adv', 'VOL-P-01': 'Stn+Adv', 'ARE-P-01': 'Stn+Adv',
              'DAT-P-01': 'Stn+Adv', 'RAT-P-01': 'Stn+Adv', 'RAT-P-02': 'Stn+Adv', 'TRG-P-01': 'Stn+Adv', 'POL-P-01': 'Adv+Ext'}
C, P, Y, G, T = 'Covered', 'Partly covered', 'Year 10', 'Gap', 'Class task'
NOT_BOOK = 'Not in NCM 9 Advanced; practised in Numbat topic '
M = {
 # ---------------- Core ----------------
 'ALG-C-01.0': (C, 'y9-alg-frac-addsub y9-alg-frac-muldiv', ''),
 'ALG-C-01.1.0': (C, 'y9a-alg-expand', ''), 'ALG-C-01.1.1': (C, 'y9a-alg-expand y9a-alg-addsub', ''), 'ALG-C-01.1.2': (C, 'y9-alg-binomial', ''),
 'ARE-C-01.0.0': (C, 'y9-mea-composite y9-mea-quads y9-mea-circles', ''),
 'ARE-C-01.0.1': (C, 'y9-mea-saprism', ''),
 'ARE-C-01.0.2': (G, '', 'The book (10.07) has students draw nets; Numbat has no net questions.'),
 'ARE-C-01.0.3': (G, '', 'The book (10.07) has students draw nets; Numbat has no net questions.'),
 'ARE-C-01.0.4': (P, 'y9-mea-saprism', 'Surface areas are found from 3D diagrams, not from nets.'),
 'ARE-C-01.0.5': (C, 'y9-mea-saprism y9a-pp10', ''),
 'ARE-C-01.1': (C, 'y9-mea-sacyl', ''),
 'ARE-C-01.2': (P, 'y9-mea-sacyl', 'Closed and open cylinders and practical problems; composite solids are not included.'),
 'DAT-C-01.0': (C, 'y9-box-sd', NOT_BOOK + '15 (Quartiles, box plots and standard deviation).'),
 'DAT-C-01.1.0': (C, 'y9-box-five', NOT_BOOK + '15.'), 'DAT-C-01.1.1': (P, 'y9-box-plots', 'From box plots only; not from histograms or dot plots. ' + NOT_BOOK + '15.'),
 'DAT-C-01.1.2': (C, 'y9-box-five', NOT_BOOK + '15.'), 'DAT-C-01.1.3': (P, 'y9-box-five', 'Range and IQR are calculated; their relative merits are not asked about. ' + NOT_BOOK + '15.'),
 'DAT-C-01.2.0': (P, 'y9-box-plots', 'Box plots are read and interpreted, not drawn. ' + NOT_BOOK + '15.'),
 'DAT-C-01.2.1': (C, 'y9-box-plots', 'Parallel box plots. ' + NOT_BOOK + '15.'),
 'DAT-C-01.2.2': (C, 'y9-box-plots y9-dat-compare', ''),
 'DAT-C-01.2.3': (G, '', 'Quartiles from histograms and dot plots are not asked.'),
 'DAT-C-01.2.4': (C, 'y9-dat-shape', 'Skewness in histograms and dot plots (9.03).'),
 'DAT-C-01.2.5': (C, 'y9-box-plots', NOT_BOOK + '15.'),
 'DAT-C-02.0': (C, 'y9-biv-vars', NOT_BOOK + '16 (Bivariate data).'),
 'DAT-C-02.1.0': (T, '', 'Gathering real data is a class investigation.'),
 'DAT-C-02.1.1': (P, 'y9-biv-scatter', 'Scatter plots are read, not drawn. ' + NOT_BOOK + '16.'),
 'DAT-C-02.1.2': (P, 'y9-biv-lobf', 'Lines of best fit are used, not drawn. ' + NOT_BOOK + '16.'),
 'DAT-C-02.2': (C, 'y9-biv-scatter y9-biv-lobf', NOT_BOOK + '16.'),
 'EQU-C-01.0.0': (C, 'y9-eq-bothsides y9-eq-brackets', ''), 'EQU-C-01.0.1': (C, 'y9-eq-bothsides', ''), 'EQU-C-01.0.2': (C, 'y9-eq-brackets', ''),
 'EQU-C-01.0.3': (P, 'y9-eq-bothsides', 'Worked solutions check by substitution; students are not asked to verify.'),
 'EQU-C-01.1': (C, 'y9a-eqfrac', ''),
 'EQU-C-01.2.0': (C, 'y9-eq-formula', ''), 'EQU-C-01.2.1': (C, 'y9-eq-problems', ''),
 'FIN-C-01.0.0': (C, 'y9-fin-wages y9-fin-overtime', ''), 'FIN-C-01.0.1': (C, 'y9-fin-commission', ''), 'FIN-C-01.0.2': (C, 'y9-fin-wages', ''),
 'FIN-C-01.0.3': (C, 'y9-fin-commission y9a-pp08', ''), 'FIN-C-01.0.4': (C, 'y9-fin-payg', 'Uses given tax tables; finding published tables is a class task.'),
 'FIN-C-01.0.5': (C, 'y9-fin-tax', ''), 'FIN-C-01.0.6': (C, 'y9-fin-payg', ''),
 'FIN-C-01.1.0': (C, 'y9-num-interest', ''), 'FIN-C-01.1.1': (P, 'y9-num-interest', 'Algebraic only; simple interest is not graphed.'),
 'FIN-C-01.2': (Y, '', 'Buying on terms, buy now pay later and short-term loans are not in NCM 9 Advanced.'),
 'FIN-C-02.0': (C, 'y9-cmp-repeat y9-cmp-formula y9-cmp-compare y9-cmp-deprec', NOT_BOOK + '14 (Compound interest and depreciation).'),
 'FIN-C-02.0.0': (C, 'y9-cmp-repeat', NOT_BOOK + '14.'), 'FIN-C-02.0.1': (C, 'y9-cmp-repeat', NOT_BOOK + '14.'), 'FIN-C-02.0.2': (C, 'y9-cmp-formula', NOT_BOOK + '14.'),
 'FIN-C-02.0.3': (C, 'y9-cmp-formula', NOT_BOOK + '14.'), 'FIN-C-02.0.4': (C, 'y9-cmp-compare', NOT_BOOK + '14.'), 'FIN-C-02.0.5': (C, 'y9-cmp-deprec', NOT_BOOK + '14.'), 'FIN-C-02.0.6': (C, 'y9-cmp-deprec', NOT_BOOK + '14.'),
 'GEO-C-01.0': (C, 'y9a-sim-figures y9a-sim-test', ''),
 'GEO-C-01.1.0': (C, 'y9a-sim-figures', ''), 'GEO-C-01.1.1': (P, 'y9a-sim-figures y9a-sim-sides', 'Polygons only; circles are not included.'),
 'GEO-C-01.1.2': (C, 'y9a-sim-sides', ''), 'GEO-C-01.1.3': (C, 'y9a-sim-sides y9a-pp13', ''), 'GEO-C-01.1.4': (C, 'y9-sim-scale', ''),
 'IND-C-01.0.0': (C, 'y9-ind-muldiv y9-ind-power y9-ind-products', ''), 'IND-C-01.0.1': (C, 'y9-ind-zero', ''), 'IND-C-01.0.2': (C, 'y9-ind-zero', ''),
 'IND-C-01.1': (C, 'y9-ind-muldiv y9-ind-products y9a-ind-summary', ''),
 'IND-C-01.2': (C, 'y9a-ind-neg', ''),
 'LIN-C-01.0.0': (C, 'y9a-cg-distance', ''), 'LIN-C-01.0.1': (C, 'y9-cg-gradient', ''), 'LIN-C-01.0.2': (C, 'y9-cg-gradient', ''),
 'LIN-C-01.0.3': (C, 'y9-cg-gradient', ''), 'LIN-C-01.0.4': (C, 'y9-cg-midpoint', ''), 'LIN-C-01.0.5': (C, 'y9-cg-midpoint', ''),
 'LIN-C-01.0.6': (T, 'y9-cg-midpoint y9-cg-gradient', 'Concept practised; the graphing-app activity is a class task.'),
 'LIN-C-01.1.0': (C, 'y9a-cg-distance', ''), 'LIN-C-01.1.1': (T, 'y9a-cg-distance', 'Concept practised; the graphing-app activity is a class task.'),
 'LIN-C-01.2': (C, 'y9-cg-graphing y9-cg-ymxc', ''),
 'LIN-C-01.3.0': (C, 'y9-cg-gradient', 'Parallel sides found from equal gradients.'),
 'LIN-C-01.3.1': (C, 'y9-cg-graphing', ''), 'LIN-C-01.3.2': (C, 'y9-cg-graphing', ''), 'LIN-C-01.3.3': (C, 'y9-cg-graphing', ''),
 'LIN-C-02.0.0': (C, 'y9-cg-ymxc', ''), 'LIN-C-02.0.1': (C, 'y9-cg-ymxc y9-cg-equation', ''), 'LIN-C-02.0.2': (C, 'y9-cg-ymxc', ''),
 'LIN-C-02.0.3': (C, 'y9-cg-equation', ''), 'LIN-C-02.0.4': (C, 'y9-cg-ymxc', ''), 'LIN-C-02.0.5': (C, 'y9-cg-apply', ''),
 'LIN-C-02.1': (Y, '', 'Perpendicular gradients are not in NCM 9 Advanced.'),
 'MAG-C-01.0': (C, 'y9-mea-units', ''),
 'MAG-C-01.1.0': (C, 'y9-mea-precision', ''), 'MAG-C-01.1.1': (C, 'y9-mea-precision', ''), 'MAG-C-01.1.2': (C, 'y9-mea-pcterror', ''),
 'MAG-C-01.2.0': (C, 'y9-num-sigfig', ''), 'MAG-C-01.2.1': (C, 'y9-num-sigfig', ''),
 'MAG-C-01.2.2': (G, '', 'The effect of rounding during a calculation is not asked.'),
 'MAG-C-01.3.0': (C, 'y9-num-sci', ''), 'MAG-C-01.3.1': (C, 'y9-num-sci', ''), 'MAG-C-01.3.2': (C, 'y9-num-sci', ''), 'MAG-C-01.3.3': (C, 'y9-num-sci', ''),
 'MAG-C-01.3.4': (G, '', 'Estimating with scientific notation is not asked.'),
 'MAG-C-01.3.5': (C, 'y9-num-scicalc', ''),
 'NLI-C-01.0.0': (T, 'y9-nl-table', 'Graphing apps are a class task; tables and graph features are practised.'),
 'NLI-C-01.0.1': (C, 'y9-nl-table y9-cg-parabola y9a-quadgraph', ''), 'NLI-C-01.0.2': (C, 'y9-cg-parabola', ''),
 'NLI-C-01.0.3': (C, 'y9-nl-identify', NOT_BOOK + '17 for exponentials.'), 'NLI-C-01.0.4': (C, 'y9-cg-quadapply y9-nl-table', ''),
 'NLI-C-02.0': (C, 'y9-cg-parabola y9-nl-features', ''),
 'NLI-C-02.1.0': (C, 'y9-nl-features y9-nl-table', NOT_BOOK + '17 (Parabolas and exponential curves).'),
 'NLI-C-02.1.1': (P, 'y9-nl-features', 'y-intercept and growth/decay behaviour; the word "asymptote" is not used. ' + NOT_BOOK + '17.'),
 'NLI-C-02.2.0': (C, 'y9-nl-identify', NOT_BOOK + '17.'), 'NLI-C-02.2.1': (C, 'y9-cg-quadapply y9-nl-table', ''),
 'NLI-C-02.2.2': (Y, '', 'Simultaneous equations with a non-linear equation are not in NCM 9 Advanced.'),
 'PRO-C-01.0': (C, 'y9a-prob-tree', ''),
 'PRO-C-01.1': (C, 'y9a-prob-tree', ''), 'PRO-C-01.1.3': (C, 'y9a-prob-tree y9-prob-basic', '"At least one" via the complement.'),
 'PRO-C-01.2.0': (T, 'y9a-prob-tree', 'Choosing a suitable simulation is practised; running one is a class task (book 12.02 spreadsheet activity).'),
 'PRO-C-01.2.1': (C, 'y9-prob-observed', ''), 'PRO-C-01.2.2': (T, '', 'Evaluating a simulation is a class discussion.'),
 'TRG-C-01.0.0': (C, 'y9-trg-sides', ''), 'TRG-C-01.0.1': (C, 'y9-trg-ratios', ''), 'TRG-C-01.0.2': (C, 'y9-trg-ratios', ''),
 'TRG-C-01.0.3': (C, 'y9-trg-similar', ''), 'TRG-C-01.0.4': (C, 'y9-trg-calc', ''), 'TRG-C-01.0.5': (C, 'y9-trg-calc y9-trg-angle', ''),
 'TRG-C-01.1.0': (C, 'y9-trg-side y9-trg-hyp', ''), 'TRG-C-01.1.1': (C, 'y9-trg-angle', ''), 'TRG-C-01.1.2': (C, 'y9-trg-side y9-trg-hyp y9-trg-angle y9a-pp04', ''),
 'TRG-C-02.0': (C, 'y9-trgb-elev', ''), 'TRG-C-02.1': (C, 'y9-trgb-bear y9-trgb-prob', ''),
 'VOL-C-01.0.0': (C, 'y9-mea-volume', ''), 'VOL-C-01.0.1': (P, 'y9-mea-volume', 'Cylinders and pipes; sector and quadrant prisms are not included.'),
 'VOL-C-01.0.2': (P, 'y9-mea-volume', 'Pipes (cylinder minus cylinder); other composite solids are not included.'),
 'VOL-C-01.0.3': (C, 'y9-mea-volume y9a-pp10', 'Capacities in litres.'),
 # ---------------- Advanced path ----------------
 'ALG-P-01.0.0': (C, 'y9-alg-frac-muldiv y9a-factfrac', ''), 'ALG-P-01.0.1': (C, 'y9-alg-frac-addsub y9-alg-frac-muldiv', 'Pronumerals in the denominator (book 1.03, 1.04).'),
 'ALG-P-01.1': (C, 'y9-alg-factorise', 'Including negative HCFs.'),
 'ALG-P-01.2.0': (C, 'y9-alg-binomial', ''), 'ALG-P-01.2.1': (C, 'y9a-factmonic', ''), 'ALG-P-01.2.2': (C, 'y9a-factmixed y9a-pp01', ''),
 'ALG-P-02.0': (P, 'y9a-factfrac y9a-eqfrac', 'Binomial numerators appear when simplifying (1.15) and in equations (7.04); adding two such fractions is not a separate question type.'),
 'ALG-P-02.1.0': (C, 'y9a-perfsq y9a-dots', 'The lessons derive the special products.'), 'ALG-P-02.1.1': (C, 'y9a-mixexp', ''),
 'ALG-P-02.1.2': (C, 'y9a-factspecial y9a-factnonmonic y9a-factmixed', 'Including grouping in pairs.'), 'ALG-P-02.1.3': (C, 'y9a-factfrac', ''),
 'ARE-P-01': (Y, '', 'Surface areas of pyramids, cones and spheres are not in NCM 9 Advanced.'),
 'DAT-P-01.0': (Y, '', 'A full statistical inquiry is not in NCM 9 Advanced.'),
 'DAT-P-01.1.0': (C, 'y9a-dat-sampling y9-dat-bias', ''), 'DAT-P-01.1.1': (C, 'y9-dat-bias', ''),
 'DAT-P-01.1.2': (T, '', 'Discussing statistics in government and company decisions is a class task.'),
 'EQU-P-01.0': (C, 'y9a-quadeq', ''), 'EQU-P-01.1': (C, 'y9a-cubic', ''),
 'EQU-P-01.2': (Y, '', 'Inequalities are not in NCM 9 Advanced.'),
 'EQU-P-02.0': (C, 'y9a-eqfrac', ''), 'EQU-P-02.1': (C, 'y9a-subject', ''),
 'EQU-P-02.2.0': (P, 'y9a-quadeq', 'Monic quadratics by factorising (7.06); non-monic and completing the square are Year 10.'),
 'EQU-P-02.2.1': (Y, '', ''), 'EQU-P-02.2.2': (Y, '', ''), 'EQU-P-02.2.3': (P, 'y9a-quadeq', 'Worked solutions check by substitution; the rest is Year 10.'),
 'EQU-P-02.2.4': (Y, '', ''), 'EQU-P-02.2.5': (P, 'y9a-eq-quad y9-cg-quadapply', 'Only ax² = c and simple falling-object formulas.'),
 'EQU-P-02.2.6': (Y, '', ''), 'EQU-P-02.2.7': (Y, '', ''),
 'EQU-P-02.3': (Y, '', 'Simultaneous equations are not in NCM 9 Advanced.'),
 'FNC-P-01': (Y, '', 'Functions are not in NCM 9 Advanced.'),
 'IND-P-01.0': (C, 'y9a-ind-neg y9a-ind-summary', ''),
 'IND-P-02.0.0': (C, 'y9a-surds', ''), 'IND-P-02.0.1': (C, 'y9a-surds', ''), 'IND-P-02.0.2': (C, 'y9a-recurring', ''),
 'IND-P-02.0.3': (C, 'y9a-surds', ''), 'IND-P-02.0.4': (C, 'y9a-surds y9a-pyt-hyp', ''),
 'IND-P-02.0.5': (G, '', '√x for x ≤ 0 is not asked.'), 'IND-P-02.0.6': (P, 'y9a-surds', 'Implied throughout; not asked directly.'),
 'IND-P-02.1.0': (C, 'y9a-surdsimp y9a-surdmuldiv', ''), 'IND-P-02.1.1': (C, 'y9a-surdaddsub y9a-surdmuldiv', ''),
 'IND-P-02.1.2': (Y, '', 'Expanding surd expressions is not in NCM 9 Advanced.'), 'IND-P-02.1.3': (Y, '', 'Rationalising denominators is not in NCM 9 Advanced.'),
 'IND-P-02.2.0': (C, 'y9a-fracind1 y9a-fracind2', ''), 'IND-P-02.2.1': (C, 'y9a-fracind1 y9a-fracind2', ''), 'IND-P-02.2.2': (C, 'y9a-fracind1 y9a-fracind2', ''),
 'LIN-P-01.0': (C, 'y9-cg-midpoint y9-cg-gradient', ''),
 'LIN-P-01.1': (C, 'y9a-cg-distance', ''),
 'LIN-P-01.2.0': (Y, '', 'General form is not in NCM 9 Advanced.'),
 'LIN-P-01.2.1': (P, 'y9-cg-graphing', 'Intercepts of y = mx + c and x + y = k forms; other forms are Year 10.'),
 'LIN-P-01.2.2': (P, 'y9-cg-graphing', 'Gradient–intercept form only.'),
 'LIN-P-01.2.3': (Y, '', ''), 'LIN-P-01.2.4': (Y, '', ''), 'LIN-P-01.2.5': (Y, '', ''), 'LIN-P-01.2.6': (Y, '', ''),
 'LIN-P-01.3': (C, 'y9-cg-gradient y9a-pp11', 'Gradients and lengths of the sides of quadrilaterals.'),
 'LIN-P-01.4.0': (C, 'y9a-symmetry', ''), 'LIN-P-01.4.1': (P, 'y9a-quadgraph y9-cg-parabola', 'Axis of symmetry of parabolas only; other graphs are Year 10.'),
 'LIN-P-01.5': (C, 'y9a-transform', ''),
 'LOG-P-01': (Y, '', 'Logarithms are not in NCM 9 Advanced.'),
 'NLI-P-01.0.0': (P, 'y9-cg-parabola', 'y = kx² + c only; y = k(x − b)² + c is Year 10.'),
 'NLI-P-01.0.1': (C, 'y9a-quadgraph', ''), 'NLI-P-01.0.2': (C, 'y9a-quadgraph', ''), 'NLI-P-01.0.3': (C, 'y9a-quadgraph', ''),
 'NLI-P-01.0.4': (C, 'y9a-quadgraph', 'Features found and graphs matched; graphs are not drawn by hand in the app.'),
 'NLI-P-01.1': (Y, '', 'y = ka^x + c is not in NCM 9 Advanced.'),
 'NLI-P-01.2': (Y, '', 'Hyperbolas are not in NCM 9 Advanced.'),
 'NLI-P-01.3.0': (P, 'y9a-circle', 'The equation is used; its derivation from the distance formula is in the lesson only.'),
 'NLI-P-01.3.1': (C, 'y9a-circle', ''), 'NLI-P-01.3.2': (C, 'y9a-circle', ''),
 'NLI-P-01.3.3': (Y, '', ''), 'NLI-P-01.3.4': (Y, '', ''),
 'NLI-P-01.4': (Y, '', 'Identifying graph types beyond lines, parabolas and circles, and intersections, are not in NCM 9 Advanced.'),
 'NLI-P-01.5': (Y, '', 'Cubic and power curves are not in NCM 9 Advanced.'),
 'POL-P-01': (Y, '', 'Polynomials are not in NCM 9 Advanced.'),
 'PRO-P-01.0.0': (C, 'y9a-prob-venn', ''), 'PRO-P-01.0.1': (P, 'y9a-prob-venn', 'Venn diagrams are read and completed, not constructed from raw data.'),
 'PRO-P-01.0.2': (C, 'y9-prob-twoway', ''), 'PRO-P-01.0.3': (P, 'y9-prob-twoway', 'Tables are given with totals; constructing one from a description is not asked.'),
 'PRO-P-01.0.4': (G, '', 'Converting between Venn diagrams and two-way tables is not asked.'),
 'PRO-P-01.0.5': (C, 'y9a-prob-venn', ''), 'PRO-P-01.0.6': (C, 'y9a-prob-venn', 'Complement, intersection and union notation.'),
 'PRO-P-01.1.0': (C, 'y9-prob-twoway y9a-prob-venn', '"Given that" questions.'), 'PRO-P-01.1.1': (P, 'y9-prob-twoway y9a-prob-venn', 'Calculated, not described in words.'),
 'PRO-P-01.1.2': (G, '', 'Identifying conditional statements is not asked.'), 'PRO-P-01.1.3': (G, '', ''), 'PRO-P-01.1.4': (G, '', 'Common misconceptions are not asked about directly.'),
 'PRO-P-01.2.0': (P, 'y9a-prob-venn y9a-prob-tree', 'Mutually exclusive appears as a choice; not explained.'),
 'PRO-P-01.2.1': (G, '', 'Inclusive and exclusive "or" are not named.'), 'PRO-P-01.2.2': (G, '', 'Inclusive and exclusive "or" are not named.'),
 'PRO-P-01.2.3': (C, 'y9a-prob-venn y9a-prob-tree', '"Only", "neither", "at least".'), 'PRO-P-01.2.4': (C, 'y9a-prob-venn y9-prob-twoway', ''),
 'RAT-P-01.0.0': (C, 'y9-cg-variation', ''), 'RAT-P-01.0.1': (C, 'y9-cg-variation', ''), 'RAT-P-01.0.2': (C, 'y9-cg-variation', ''),
 'RAT-P-01.0.3': (Y, '', 'Inverse variation is not in NCM 9 Advanced.'), 'RAT-P-01.0.4': (Y, '', ''), 'RAT-P-01.0.5': (Y, '', ''),
 'RAT-P-01.1.0': (P, 'y9-cg-variation y9-cg-apply', 'y = kx and gradient as rate; direct-variation graphs are not shown in 11.09.'),
 'RAT-P-01.1.1': (Y, '', ''),
 'RAT-P-01.2.0': (P, 'y9-cg-variation', 'Direct variation only; inverse is Year 10.'), 'RAT-P-01.2.1': (G, '', 'Conversion graphs are not asked.'),
 'RAT-P-01.2.2': (G, '', 'Direct variation is not graphed.'),
 'RAT-P-02': (Y, '', 'Rates-of-change graphs are not in NCM 9 Advanced.'),
 'RAT-P-02.0.0': (P, 'y9-cg-apply', 'Gradient as a rate of pay; the rest is Year 10.'),
 'TRG-P-01': (Y, '', 'Non-right-angled trigonometry and 3D problems are not in NCM 9 Advanced.'),
 'TRG-P-02': (Y, '', 'Trigonometric functions and exact values are not in NCM 9 Advanced.'),
 'VOL-P-01.0.0': (C, 'y9a-pyramid', ''), 'VOL-P-01.0.1': (Y, '', 'Spheres are not in NCM 9 Advanced.'),
 'VOL-P-01.0.2': (Y, '', 'Composite solids with hemispheres are not in NCM 9 Advanced.'), 'VOL-P-01.0.3': (P, 'y9a-pyramid', 'Pyramids and cones; spheres are Year 10.'),
}

def main():
    s5, amap, out = sys.argv[1:4]
    fa = json.load(open(s5)); topics = json.load(open(amap))
    lab = {}
    for t in topics:
        if t['course'] == 'adv' or t['id'] in ('y9-compound', 'y9-data-box', 'y9-bivariate', 'y9-nonlinear'):
            tn = {'y9-compound': 14, 'y9-data-box': 15, 'y9-bivariate': 16, 'y9-nonlinear': 17}.get(t['id'])
            for s in t['skills']:
                if s['id'] in lab and not tn: pass
                no = s['lessonNo'] or ''
                lab.setdefault(s['id'], (f"{no} {s['title']}" if no and no[0].isdigit() else (f"Topic {tn}: {s['title']}" if tn else s['title'])).strip())
    rows, missing = [], []
    for f in sorted(fa, key=lambda f: ('-P-' in f['outcomes'][0]['code'], f['outcomes'][0]['code'])):
        oc = f['outcomes'][0]['code']; short = oc[4:]
        if '-C-' not in oc and short not in ADV_PATH: continue
        path = 'Core' if '-C-' in oc else PATH_LABEL[short]
        for gi, g in enumerate(f['groups']):
            for ii, it in enumerate(g['items']):
                k = f'{short}.{gi}.{ii}'
                m = M.get(k) or M.get(f'{short}.{gi}') or M.get(short)
                if not m: missing.append(k); continue
                st, sk, note = m
                bad = [x for x in sk.split() if x not in lab]
                if bad: raise SystemExit(f'unknown skill(s) {bad} for {k}')
                rows.append({'code': k, 'outcome': oc, 'focus': f['title'], 'path': path, 'group': g['title'], 'dot': it['title'], 'status': st,
                             'skills': '; '.join(lab[x] for x in sk.split()), 'note': note})
    if missing: raise SystemExit('unmapped: ' + ', '.join(missing))
    json.dump(rows, open(out, 'w'), ensure_ascii=False, indent=1)
    from collections import Counter
    print(len(rows), 'dot points'); print(Counter((r['path'] == 'Core', r['status']) for r in rows))

if __name__ == '__main__':
    main()
