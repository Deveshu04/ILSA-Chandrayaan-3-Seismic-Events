"""Build numbers.tex and event_table.tex from the notebook's output files.

Usage: python make_numbers.py <folder with the notebook output>
"""
import json
import os
import shutil
import sys

import pandas as pd

run = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
f = json.load(open(os.path.join(run, 'findings.json')))
v = pd.read_csv(os.path.join(run, 'ilsa_event_catalog.csv'), parse_dates=['time', 'onset_time'])
u = pd.read_csv(os.path.join(run, 'unexplained_events.csv'), parse_dates=['time', 'onset_time'])
steps = pd.read_csv(os.path.join(run, 'ilsa_level_steps.csv'))
det = pd.read_parquet(os.path.join(run, 'ilsa_detections.parquet'))
epi = pd.read_parquet(os.path.join(run, 'ilsa_episodes.parquet'))

n = {}
n['Listed'] = len(v)
n['InData'] = int(v.in_data.sum())
n['Outside'] = len(v) - n['InData']
for short, name in [('Rover', 'Rover mobility'), ('Apxs', 'APXS'), ('Chaste', 'ChaSTE'), ('Unc', 'Uncorrelated')]:
    part = v[v.cls == name]
    n[short + 'Listed'] = len(part)
    n[short + 'Data'] = int(part.in_data.sum())
    n[short + 'Seen'] = int(part.detected.sum())
    good = part[part.detected & ~part.shares_signal]
    n[short + 'Dur'] = f'{good.duration_s.median():.1f}'
    n[short + 'Rise'] = f'{good.rise_s.median():.1f}'
    n[short + 'Snr'] = f'{good.snr_db.median():.0f}'
    n[short + 'Freq'] = f'{good.dom_freq.median():.1f}'
    n[short + 'Hv'] = f'{good.hv_ratio.median():.2f}'
n['Detections'] = f'{len(det):,}'
n['Episodes'] = f'{len(epi):,}'
n['Steps'] = f'{len(steps):,}'
n['StepsCommand'] = f['commands']['steps_near']
n['Commands'] = f['commands']['count']
n['CandCommand'] = f['commands']['candidates_near']
for axis in 'xyz':
    n['Steps' + axis.upper()] = int((steps['axis'] == axis).sum())
n['RandomStep'] = f"{100 * f['random_near_step']:.1f}"

chance = f['chance_matches_percent']
for word, window in [('Tight', '-5 to +5 s'), ('Wide', '-90 to +180 s')]:
    for tag, snr in [('Zero', 0), ('Fifteen', 15), ('Twenty', 20), ('Thirty', 30)]:
        row = chance[str((window, snr))]
        for short, name in [('Random', 'random moments'), ('Rover', 'Rover mobility'), ('Apxs', 'APXS'),
                            ('Chaste', 'ChaSTE'), ('Unc', 'Uncorrelated')]:
            n[f'{word}{tag}{short}'] = f'{row[name]:.1f}'

n['ApxsAfter'], n['ApxsBefore'] = [f'{x:.1f}' for x in f['apxs_minutes']]
names = {'APXS arm time, 2 min': 'Arm', 'ChaSTE stroke, 30 s': 'Stroke', 'LIBS operation, 15 min': 'Libs',
         'inside APXS session': 'Session', 'LIBS operation, 2 min': 'LibsShort', 'ISRO rover start, 5 min': 'Drive'}
classes = {'APXS': 'Apxs', 'ChaSTE': 'Chaste', 'Uncorrelated': 'Unc', 'Rover mobility': 'Rover'}
for t in f['clock_tests']:
    key = 'Clk' + classes[t['class']] + names[t['clock']]
    n[key + 'N'] = t['matched']
    n[key + 'Obs'] = f"{t['observed %']:.1f}"
    n[key + 'Exp'] = f"{t['expected by chance %']:.1f}"
    n[key + 'P'] = f"{t['p-value']:.2f}" if t['p-value'] >= 0.01 else f"{t['p-value']:.4f}"

for t in f['similarity']:
    key = 'Sim' + ('Low' if t['band'].startswith('1.5') else 'High') + ('Unc' if t['pairs'].endswith('uncorrelated') else 'Known')
    n[key + 'Pairs'] = f"{t['number of pairs']:,}"
    n[key + 'Max'] = f"{t['highest']:.2f}"
    n[key + 'Count'] = t['pairs of at least 0.8']
for word, t in zip(['One', 'Two'], f['families']):
    n['Fam' + word + 'N'] = t['events']
    n['Fam' + word + 'Low'] = f"{t['similarity 1.5 to 20 Hz']:.2f}"
    n['Fam' + word + 'High'] = f"{t['similarity 10 to 40 Hz']:.2f}"
    n['Fam' + word + 'Peak'] = f"{t['peak ratio']:.1f}"

hot, slope = f['temperature'][-1], f['temperature_tests'][0]
share = f['temperature_tests'][1]
n['HotEvents'], n['HotHours'], n['HotRate'] = hot['events'], f"{hot['recorded hours']:.0f}", f"{hot['events per hour']:.2f}"
rates = [t['events per hour'] for t in f['temperature'][:-1]]
n['CoolMin'], n['CoolMax'] = f'{min(rates):.1f}', f'{max(rates):.1f}'
n['TempEvents'] = sum(t['events'] for t in f['temperature'])
n['SlopeObs'], n['SlopeExp'], n['SlopeP'] = f"{slope['observed']:.1f}", f"{slope['expected by chance']:.1f}", f"{slope['p-value']:.2f}"
n['HotObs'], n['HotExp'], n['HotP'] = f"{100 * share['observed']:.0f}", f"{100 * share['expected by chance']:.0f}", f"{share['p-value']:.3f}"

vc = v[v.cls == 'Uncorrelated'].verdict.value_counts()
for key, name in [('Out', 'outside the public data'), ('None', 'no signal found'), ('Same', 'same signal as another entry'),
                  ('Instr', 'instrument effect'), ('Oper', 'at the time of a logged operation'), ('Unex', 'unexplained signal')]:
    n['Ver' + key] = int(vc.get(name, 0))
n['VerMission'] = int((v.verdict == 'mission activity').sum())
n['UnexStrong'], n['UnexFam'], n['UnexNovel'] = f['unexplained']['snr20'], f['unexplained']['in_family'], f['unexplained']['unlike_known']
n['Novel'] = f['unlike_known']
full = {g['groups']: g for g in f['group_bic'] if g['covariance'] == 'full'}
n['BestFull'] = min(full, key=lambda k: full[k]['bic'])
n['ParamsFive'] = int(full[5]['free parameters'])
n['AriFive'] = f"{f['group_stability']['full']['5']:.2f}"

n['TotalSeen'] = int(v.detected.sum())
n['VerOperWord'] = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five'}.get(n['VerOper'], n['VerOper'])
from scipy.stats import beta
k, m = n['ClkUncArmN'], n['UncData']
n['UpperArm'] = f'{100 * beta.ppf(0.975, k + 1, m - k):.0f}'
words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
for key in ['CandCommand', 'Commands', 'FamOneN', 'FamTwoN']:
    if n[key] < 10:
        n[key] = words[n[key]]
with open(os.path.join(here, 'numbers.tex'), 'w', encoding='utf8') as out:
    out.write('% Generated by make_numbers.py from the notebook output. Do not edit.\n')
    for key, value in n.items():
        out.write(f'\\newcommand{{\\n{key}}}{{{str(value).replace(",", "{,}")}}}\n')

with open(os.path.join(here, 'event_table.tex'), 'w', encoding='utf8') as out:
    for number, (_, r) in enumerate(u.sort_values('time').iterrows()):
        out.write(chr(92) * 2 + '\n' if number else '')
        fam = r.family if isinstance(r.family, str) else ''
        near = 'yes' if r.sec_to_step <= 5 else ''
        out.write(f"{r.event_id.replace('_', chr(92) + '_')} & {r.duration_s:.1f} & {r.rise_s:.1f} & {r.snr_db:.0f} & "
                  f"{r.dom_freq:.1f} & {r.hv_ratio:.2f} & {r.temp_c:.0f} & {fam} & {near}")

for name in ['catalog_data_coverage_and_gain', 'example_event_chaste', 'example_event_apxs', 'example_event_uncorrelated',
             'groups_frequency_vs_duration', 'spectra_ratio_known_sources', 'audit_raw_step_example_4', 'steps_size_z',
             'check_chance_matches', 'clock_apxs_session_timing', 'clock_association', 'similarity_pairs',
             'similarity_family_f1', 'similarity_family_f2', 'temperature_and_events', 'temperature_event_rate',
             'verdict_uncorrelated', 'example_event_rover_mobility']:
    shutil.copy(os.path.join(run, 'figures', name + '.png'), os.path.join(here, 'figures', name + '.png'))
print(len(n), 'numbers,', len(u), 'table rows')
