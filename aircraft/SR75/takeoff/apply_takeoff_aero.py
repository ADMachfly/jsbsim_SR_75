from pathlib import Path
import re

path = Path("aircraft/SR75/SR75.xml")
text = path.read_text()

# ---------------------------------------------------------------------
# TAKEOFF AERO VALUES PROVIDED BY USER
# ---------------------------------------------------------------------
# CL0 = 0.02
# CL_alpha = 2.308 per rad
# CD0 = 0.008
# K = 0.145
# Oswald efficiency = 0.75, documented but K is used directly here
# Cm0 = 0.0251
# Cm_alpha = -1.764, using stable sign convention
# Cm_q = -10.0, applied with q*c/(2V) normalization
# Cm_elevator = -1.15, using existing pitch sign convention
# Cl_p = -0.5, applied with p*b/(2V) normalization
# Cn_r = -0.15, applied with r*b/(2V) normalization
# ---------------------------------------------------------------------

lift_axis = r'''<axis name="LIFT">
    <function name="aero/sr75/lift_force">
      <description>SR-75 takeoff lift model: CL = CL0 + CLalpha*alpha + CLde*elevator</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <sum>
          <!-- User-provided CL0 -->
          <value>0.02</value>

          <!-- User-provided CL-alpha = 2.308 per rad -->
          <product>
            <value>2.308</value>
            <property>aero/alpha-rad</property>
          </product>

          <!-- Assumed elevon lift increment until exact CL_delta_e is available -->
          <product>
            <value>0.08</value>
            <property>fcs/elevator-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>'''

drag_axis = r'''<axis name="DRAG">
    <function name="aero/sr75/drag_force">
      <description>SR-75 takeoff drag model: CD = CD0 + K*CL^2 + control drag</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <sum>
          <!-- User-provided CD0 -->
          <value>0.008</value>

          <!-- User-provided induced drag factor K = 0.145.
               CL is repeated twice to form CL^2. -->
          <product>
            <value>0.145</value>
            <sum>
              <value>0.02</value>
              <product>
                <value>2.308</value>
                <property>aero/alpha-rad</property>
              </product>
              <product>
                <value>0.08</value>
                <property>fcs/elevator-pos-norm</property>
              </product>
            </sum>
            <sum>
              <value>0.02</value>
              <product>
                <value>2.308</value>
                <property>aero/alpha-rad</property>
              </product>
              <product>
                <value>0.08</value>
                <property>fcs/elevator-pos-norm</property>
              </product>
            </sum>
          </product>

          <!-- Assumed control drag until exact derivatives are available -->
          <product>
            <value>0.025</value>
            <property>fcs/elevator-pos-norm</property>
            <property>fcs/elevator-pos-norm</property>
          </product>

          <product>
            <value>0.015</value>
            <property>fcs/aileron-pos-norm</property>
            <property>fcs/aileron-pos-norm</property>
          </product>

          <product>
            <value>0.010</value>
            <property>fcs/rudder-pos-norm</property>
            <property>fcs/rudder-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>

    <!-- RATO enable schedule -->
    <function name="aero/sr75/rato_enable_schedule">
      <description>SR-75 RATO enable schedule</description>
      <table>
        <independentVar lookup="row">simulation/sim-time-sec</independentVar>
        <tableData>
          0.000  0
          0.199  0
          0.200  1
          3.200  1
          3.201  0
          8.000  0
        </tableData>
      </table>
    </function>

    <!-- RATO separation schedule -->
    <function name="aero/sr75/rato_separated_schedule">
      <description>SR-75 RATO separation schedule</description>
      <table>
        <independentVar lookup="row">simulation/sim-time-sec</independentVar>
        <tableData>
          0.000  0
          3.399  0
          3.400  1
          8.000  1
        </tableData>
      </table>
    </function>

    <!-- Disabled old DRAG-axis RATO force.
         Active RATO is BODY-axis external_reactions/rato_boost/magnitude. -->
    <function name="aero/sr75/rato_thrust_lbf">
      <value>0.0</value>
    </function>
  </axis>'''

pitch_axis = r'''<axis name="PITCH">
    <function name="aero/sr75/pitch_moment_safe">
      <description>SR-75 takeoff pitch moment: Cm0 + Cm_alpha*alpha + Cm_q*(q*c/2V) + Cm_elevator*elevator</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/cbarw-ft</property>
        <sum>
          <!-- User-provided Cm0 -->
          <value>0.0251</value>

          <!-- User-provided Cm-alpha magnitude 1.764, stable sign used -->
          <product>
            <value>-1.764</value>
            <property>aero/alpha-rad</property>
          </product>

          <!-- User-provided Cm-q magnitude 10.0, normalized as q*c/(2V) -->
          <product>
            <value>-10.0</value>
            <quotient>
              <product>
                <property>velocities/q-aero-rad_sec</property>
                <property>metrics/cbarw-ft</property>
              </product>
              <product>
                <value>2.0</value>
                <property>velocities/vt-fps</property>
              </product>
            </quotient>
          </product>

          <!-- User-provided Cm-elevator magnitude 1.15, using existing pitch sign convention -->
          <product>
            <value>-1.15</value>
            <property>fcs/elevator-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>

    <!-- RATO pitch moment currently zero; BODY-axis RATO force handles boost force -->
    <function name="aero/sr75/rato_pitch_moment_lbf_ft">
      <value>0.0</value>
    </function>
  </axis>'''

roll_axis = r'''<axis name="ROLL">
    <function name="aero/sr75/roll_moment_safe">
      <description>SR-75 takeoff roll moment: Clp*(p*b/2V) + Cl_aileron*aileron</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/bw-ft</property>
        <sum>
          <!-- User-provided Cl-p magnitude 0.5, damping sign used -->
          <product>
            <value>-0.5</value>
            <quotient>
              <product>
                <property>velocities/p-aero-rad_sec</property>
                <property>metrics/bw-ft</property>
              </product>
              <product>
                <value>2.0</value>
                <property>velocities/vt-fps</property>
              </product>
            </quotient>
          </product>

          <!-- Cl-aileron not provided yet; assumed value retained -->
          <product>
            <value>0.08</value>
            <property>fcs/aileron-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>'''

yaw_axis = r'''<axis name="YAW">
    <function name="aero/sr75/yaw_moment_safe">
      <description>SR-75 takeoff yaw moment: Cn_beta*beta + Cn_r*(r*b/2V) + Cn_rudder*rudder</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/bw-ft</property>
        <sum>
          <!-- Beta/yaw stability derivative not provided yet; assumed value retained -->
          <product>
            <value>0.06</value>
            <property>aero/beta-rad</property>
          </product>

          <!-- User-provided Cn-r = -0.15, normalized as r*b/(2V) -->
          <product>
            <value>-0.15</value>
            <quotient>
              <product>
                <property>velocities/r-aero-rad_sec</property>
                <property>metrics/bw-ft</property>
              </product>
              <product>
                <value>2.0</value>
                <property>velocities/vt-fps</property>
              </product>
            </quotient>
          </product>

          <!-- Cn-rudder not provided yet; assumed value retained -->
          <product>
            <value>0.08</value>
            <property>fcs/rudder-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>'''

replacements = [
    (r'<axis name="LIFT">.*?</axis>', lift_axis, "LIFT"),
    (r'<axis name="DRAG">.*?</axis>', drag_axis, "DRAG"),
    (r'<axis name="PITCH">.*?</axis>', pitch_axis, "PITCH"),
    (r'<axis name="ROLL">.*?</axis>', roll_axis, "ROLL"),
    (r'<axis name="YAW">.*?</axis>', yaw_axis, "YAW"),
]

for pattern, replacement, name in replacements:
    text, count = re.subn(pattern, replacement, text, flags=re.S)
    if count != 1:
        raise SystemExit(f"ERROR: Expected to replace 1 {name} axis, replaced {count}")

path.write_text(text)
print("Applied SR-75 takeoff aero patch using provided aerodynamic values.")
