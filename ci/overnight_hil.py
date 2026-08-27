#!/usr/bin/env python3
"""Overnight HIL runner."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS_DIR))


class OvernightHIL:
 def __init__(self, evidence_dir='evidence', report_dir='ci/reports'):
  self.evidence_dir = evidence_dir
  self.report_dir = Path(report_dir)
  self.report_dir.mkdir(parents=True, exist_ok=True)
  self.results = []
 
 def load_suites(self) -> list[str]:
  suites_dir = HARNESS_DIR / 'profiles' / 'ai-voice-drone' / 'suites'
  if not suites_dir.exists():
   return []
  return [f.stem for f in sorted(suites_dir.glob('*.yaml'))]
 
 def run_suite(self, name: str) -> dict:
  result = {'suite': name, 'goals': [], 'passed': 0, 'failed': 0, 'exit_code': 0}
  try:
   env = os.environ.copy()
   env['LAB_EVIDENCE_DIR'] = self.evidence_dir
   proc = subprocess.run(
    [sys.executable, str(HARNESS_DIR / 'scripts' / 'lab'), '--suite', name],
    capture_output=True, text=True, env=env, timeout=300,
   )
   result['exit_code'] = proc.returncode
   result['stdout'] = proc.stdout
   result['stderr'] = proc.stderr
   for line in proc.stdout.splitlines():
    if 'PASSED' in line:
     result['passed'] += 1
    elif 'FAILED' in line:
     result['failed'] += 1
  except subprocess.TimeoutExpired:
   result['exit_code'] = 124
   result['stderr'] = 'timeout'
  except Exception as exc:
   result['exit_code'] = 1
   result['stderr'] = str(exc)
  return result
 
 def run_all(self) -> list[dict]:
  suites = self.load_suites()
  if not suites:
   print('No suites found')
   return self.results
  for name in suites:
   print('Running suite: ' + name)
   result = self.run_suite(name)
   self.results.append(result)
   print(' -> {} passed, {} failed'.format(result['passed'], result['failed']))
  return self.results
 
 def write_report(self) -> Path:
  ts = datetime.now().strftime('%Y-%m-%d-%H%M%S')
  report_path = self.report_dir / (ts + '.json')
  total_passed = sum(r['passed'] for r in self.results)
  total_failed = sum(r['failed'] for r in self.results)
  report = {
   'timestamp': ts,
   'suites_run': len(self.results),
   'total_passed': total_passed,
   'total_failed': total_failed,
   'results': self.results,
  }
  report_path.write_text(json.dumps(report, indent=2))
  print('Report: ' + str(report_path))
  return report_path


def main() -> int:
 runner = OvernightHIL()
 runner.run_all()
 report = runner.write_report()
 return 0 if report.exists() else 1


if __name__ == "__main__":
 sys.exit(main())
