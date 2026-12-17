"""Check saved Table 6 outcomes offline using only the Python 3.9+ standard library."""
import argparse
import csv
import hashlib
import math
import statistics as stats
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'data'
METHODS = ('PN-align', 'PPC-inversion', 'Proposed')

def require(cond, message):
    if not cond:
        raise ValueError(message)

def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def wilson(count, n):
    z = stats.NormalDist().inv_cdf(.975)
    p = count / n
    c = (p + z*z/(2*n))/(1 + z*z/n)
    h = z * math.sqrt((p*(1-p) + z*z/(4*n))/n)/(1+z*z/n)
    return 100*(c-h),100*(c+h)

def table(path, rows, create):
    if create:
        with path.open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    require(read(path) == [{k:str(v) for k,v in r.items()} for r in rows], path.name+' differs from recomputed values')

def main(create=False):
    rows = read(DATA/'trials.csv')
    origin = read(DATA/'summary_original.csv')
    require(len(rows)==1500 and {r['method'] for r in rows}==set(METHODS), 'Unexpected method or row count in trials.csv')
    require(len(origin)==3 and {r['method'] for r in origin}==set(METHODS), 'Unexpected method or row count in summary_original.csv')
    print('Method          Completion        Envelope          Mean duty')
    final, cross = [], []
    for name in METHODS:
        block = [r for r in rows if r['method']==name]
        ref = next(r for r in origin if r['method']==name)
        n = len(block)
        require(n==500 and {int(r['seed']) for r in block}==set(range(500)), name+': missing or duplicate trial identifiers')
        def vector(key):
            a = [float(r[key]) for r in block]
            require(all(map(math.isfinite,a)), key+': non-finite value')
            return a
        errors = vector('max_normalized_error_ratio')
        ok = [int(r['success_all_targets']) for r in block]
        inside = [int(e<1) for e in errors]
        duties = vector('mean_saturation_duty_percent')
        sat = vector('total_saturation_duration_s')
        violations = vector('total_performance_violation_duration_s')
        require(all(0 <= x <= 100 for x in duties), name + ': percentage out of range')
        require(all(x >= 0 for x in sat + violations), name + ': negative duration')
        require(all((x == 0) == (y == 0) for x, y in zip(duties, sat)),
                name + ': duty and duration disagree on zero values')
        require(all((x == 0) == bool(y) for x, y in zip(violations, inside)),
                name + ': duration and envelope flag disagree')
        require(set(ok)<={0,1} and all(e>=0 for e in errors),name+': invalid completion flag or error ratio')
        require(inside==[int(r['constraint_satisfied']) for r in block], name+': envelope flag differs from the strict threshold test')
        require({int(r['seed']) for r in block if not int(r['success_all_targets'])}==
                {int(x) for x in ref['failure_seeds'].split(',') if x.strip()},name+': list of unsuccessful trials differs from the summary')
        lo,hi = wilson(sum(ok),n)
        q1,median,q3 = stats.quantiles(errors,n=4,method='inclusive')
        values = dict(trials=n,success_count=sum(ok),success_rate_percent=100*sum(ok)/n,
                      success_rate_95CI_low_percent=lo,success_rate_95CI_high_percent=hi,
                      mean_max_ratio=stats.mean(errors),std_max_ratio=stats.stdev(errors),
                      median_max_ratio=median,q25_max_ratio=q1,q75_max_ratio=q3,
                      constraint_satisfaction_count=sum(inside),constraint_satisfaction_rate_percent=100*sum(inside)/n,
                      mean_hit_time_s=stats.mean(vector('mean_hit_time_s')),
                      mean_sat_duty_percent=stats.mean(duties),
                      mean_total_sat_duration_s=stats.mean(sat),
                      mean_violation_duration_s=stats.mean(violations))
        for k,v in values.items():
            require(math.isclose(v,float(ref[k]),rel_tol=1e-9,abs_tol=1e-9),f'{name} {k}: statistic differs from the original summary')
        final.append({'方法原标签':name,'试验数':n,'任务完成次数':sum(ok),'任务完成率（%）':f'{100*sum(ok)/n:.1f}',
                      '任务完成率95%区间下限（%）':f'{lo:.2f}','任务完成率95%区间上限（%）':f'{hi:.2f}',
                      '最大归一化误差均值':f'{values["mean_max_ratio"]:.3f}',
                      '样本标准差':f'{values["std_max_ratio"]:.3f}','中位数':f'{median:.3f}',
                      '第25百分位数':f'{q1:.3f}','第75百分位数':f'{q3:.3f}',
                      '满足包络次数':sum(inside),'包络满足率（%）':f'{100*sum(inside)/n:.1f}',
                      '平均时间（秒）':f'{values["mean_hit_time_s"]:.3f}',
                      '平均饱和占比（%）':f'{values["mean_sat_duty_percent"]:.3f}'})
        counts=[sum(x==i and y==j for x,y in zip(ok,inside)) for i,j in [(1,1),(1,0),(0,1),(0,0)]]
        cross.append(dict(zip(('方法原标签','完成且满足','完成但未满足','未完成但满足','未完成且未满足','总计'),[name,*counts,n])))
        print(f'{name:<15} {sum(ok):3d}/{n} ({100*sum(ok)/n:4.1f}%)   '
              f'{sum(inside):3d}/{n} ({100*sum(inside)/n:4.1f}%)   '
              f'{values["mean_sat_duty_percent"]:.3f}%')
    table(DATA/'table6.csv',final,create)
    table(DATA/'cross_table.csv',cross,create)
    print('PASS - 1,500 trial records, original summary, Table 6 and joint counts agree.')


def check_files():
    expected = {'README.md', 'SOURCE.md', 'TABLE6.html', 'verify.py', 'data/README.md',
                'data/trials.csv', 'data/summary_original.csv', 'data/table6.csv',
                'data/cross_table.csv'}
    files = set()
    for line in (HERE / 'SHA256SUMS').read_text(encoding='ascii').splitlines():
        digest, filename = line.split('  ', 1)
        require(filename in expected and filename not in files, 'Unexpected or duplicate manifest entry')
        files.add(filename)
        actual = hashlib.sha256((HERE / filename).read_bytes()).hexdigest()
        require(actual == digest, filename + ': SHA-256 mismatch')
    require(files == expected, 'Incomplete checksum manifest')
    print(f'PASS - SHA-256 matches for all {len(expected)} listed files.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate the two derived CSV files')
    parser.add_argument('--checksums', action='store_true', help='Also verify all SHA-256 digests')
    args = parser.parse_args()
    try:
        main(args.write)
        if args.checksums:
            check_files()
    except (OSError, KeyError, ValueError, csv.Error, TypeError, IndexError) as exc:
        raise SystemExit('FAIL - ' + str(exc).encode('ascii', 'backslashreplace').decode('ascii'))
