"""Regression cases for topology counting and required-versus-preferred limits."""
from pathlib import Path
import importlib.util

p=Path(__file__).resolve().parents[1]/'plugins/duhal-led-pcb/skills/duhal-led-pcb/scripts/pcb_checks.py'
spec=importlib.util.spec_from_file_location('pcb_checks',p)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
t=module.topology_counts
assert (t({'P':6,'S':24,'arrangement':'parallel-stages'})['led_count'],t({'P':6,'S':24,'arrangement':'parallel-stages'})['led_network_nets'])==(144,25)
assert t({'P':6,'S':24,'arrangement':'parallel-strings'})['led_network_nets']==140
assert t({'P':2,'S':30,'channels':2,'arrangement':'parallel-stages','shared_between_channels':'positive'})['led_network_nets']==61
assert t({'P':2,'S':30,'channels':2,'arrangement':'parallel-stages'})['led_network_nets']==62
assert t({'P':2,'S':30,'channels':2,'arrangement':'parallel-stages','shared_between_channels':'both'})['led_network_nets']==60
assert t({'P':8,'S':1,'arrangement':'parallel-strings'})['led_network_nets']==2
for bad in [{'P':0,'S':24,'arrangement':'parallel-stages'},{'P':True,'S':24,'arrangement':'parallel-stages'},{'P':6,'S':24}]:
    try:t(bad)
    except ValueError:pass
    else:raise AssertionError('Ambiguous/invalid topology was accepted')
m=module.check_measurements([
 {'id':'gap-A','value':'1.74','minimum':'1.7'},
 {'id':'neck-A','value':'0.92','minimum':'1.0','preferred_minimum':'1.5'},
 {'id':'head-A','value':'4.60','minimum':'5'},
 {'id':'unmeasured','value':None,'minimum':'3.2'}])
assert m['mandatory_failure_count']==2 and m['preference_not_met_count']==1 and m['unverified_count']==1
assert m['whole_board_compliance']=='not_determined'
assert module.check_measurements([{'id':'precision','value':'1.696','minimum':'1.700'}])['mandatory_failure_count']==1
try:module.check_measurements([{'id':'duplicate'},{'id':'duplicate'}])
except ValueError:pass
else:raise AssertionError('Duplicate finding counted twice')
print('PCB_CHECKS_REGRESSION_PASS: topology, shared terminals, precise limits and finding counts')
