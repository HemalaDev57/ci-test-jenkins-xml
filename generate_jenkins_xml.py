#!/usr/bin/env python3
"""Run unittest and write results as Jenkins-style XML (<suites> root)."""
import sys, os, time, unittest, xml.etree.ElementTree as ET
from xml.dom import minidom

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'tests'))
import test_calculator

loader = unittest.TestLoader()
# loadTestsFromTestCase returns a flat TestSuite of individual TestCase instances
suite  = loader.loadTestsFromTestCase(test_calculator.CalculatorTest)

start = time.time()
runner = unittest.TextTestRunner(stream=open(os.devnull, 'w'), verbosity=0)
result = runner.run(suite)
duration = time.time() - start

root   = ET.Element('suites')
s      = ET.SubElement(root, 'suite')
ET.SubElement(s, 'name').text = 'CalculatorTests'
ET.SubElement(s, 'duration').text = f'{duration:.3f}'
cases  = ET.SubElement(s, 'cases')

tested = {}
for test, tb in result.failures:
    tested[test.id()] = ('failure', tb)
for test, tb in result.errors:
    tested[test.id()] = ('error', tb)
for test, reason in result.skipped:
    tested[test.id()] = ('skipped', reason)

for test in suite:
    tid   = test.id()
    parts = tid.rsplit('.', 1)
    case  = ET.SubElement(cases, 'case')
    ET.SubElement(case, 'testName').text = parts[-1]
    ET.SubElement(case, 'className').text = tid
    ET.SubElement(case, 'duration').text  = '0.001'

    kind, msg = tested.get(tid, (None, None))
    if kind == 'skipped':
        ET.SubElement(case, 'skipped').text = 'true'
        ET.SubElement(case, 'failedSince').text = '0'
        ET.SubElement(case, 'skippedMessage').text = str(msg)
    elif kind in ('failure', 'error'):
        ET.SubElement(case, 'skipped').text = 'false'
        ET.SubElement(case, 'failedSince').text = '1'
        ET.SubElement(case, 'errorDetails').text = str(msg)[:500]
    else:
        ET.SubElement(case, 'skipped').text = 'false'
        ET.SubElement(case, 'failedSince').text = '0'

xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent='  ')
with open('jenkins-results.xml', 'w') as f:
    f.write(xml_str)
print('Written jenkins-results.xml')
sys.exit(0)  # always exit 0 so CI uploads the file
