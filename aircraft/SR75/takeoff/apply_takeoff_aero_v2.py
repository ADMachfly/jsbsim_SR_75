from pathlib import Path
import re

path = Path("aircraft/SR75/SR75.xml")
text = path.read_text()

new_aero = r'''
<aerodynamics>

  <!--
    SR-75 takeoff aerodynamic model using provided values.

    Provided / selected values:
    CL0 = 0.02
    CL-alpha = 2.308 per rad
    CD0 = 0.008
    K = 0.145
    Oswald efficiency = 0.75 documented
    Cm0 = 0.0251
    Cm-alpha = -1.764, stable sign convention
    Cm-q = -10.0, normalized as q*c/(2V)
    Cm-elevator = -1.15, current pitch sign convention
    Cl-p = -0.5, normalized as p*b/(2V)
    Cn-r = -0.15, normalized as r*b/(2V)

    Still assumed:
    CL-elevator = 0.08
    Cl-aileron = 0.08
    Cn-beta = 0.06
    Cn-rudder = 0.08
    CY-beta = -0.30
    CY-rudder = 0.15
  -->

  <!-- SIDE FORCE -->
  <axis name="SIDE">
    <function name="aero/sr75/side_force">
      <description>SR-75 side force: CY = CY_beta*beta + CY_rudder*rudder</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <sum>
          <product>
            <value>-0.30</value>
            <property>aero/beta-rad</property>
          </product>
          <product>
            <value>0.15</value>
            <property>fcs/rudder-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>

  <!-- LIFT -->
  <axis name="LIFT">
    <function name="aero/sr75/lift_force">
      <description>SR-75 takeoff lift: L = q*S*(CL0 + CLalpha*alpha + CLde*elevator)</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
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
    </function>
  </axis>

  <!-- DRAG -->
  <axis name="DRAG">
    <function name="aero/sr75/drag_force">
      <description>SR-75 takeoff drag: D = q*S*(CD0 + K*CL^2 + control drag)</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <sum>
          <value>0.008</value>

          <!-- K * CL^2, with K = 0.145 -->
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

          <!-- Assumed control drag -->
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

    <!-- RATO enable schedule: burn starts 0.2 sec, ends 3.2 sec -->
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

    <!-- RATO separation schedule: separated after 3.4 sec -->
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

    <!-- Old DRAG-axis RATO disabled; active RATO is BODY-axis external force -->
    <function name="aero/sr75/rato_thrust_lbf">
      <value>0.0</value>
    </function>
  </axis>

  <!-- PITCH MOMENT -->
  <axis name="PITCH">
    <function name="aero/sr75/pitch_moment_safe">
      <description>SR-75 pitch moment: M = q*S*c*Cm</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/cbarw-ft</property>
        <sum>
          <value>0.0251</value>

          <!-- Provided Cm-alpha magnitude 1.764, negative sign for static stability -->
          <product>
            <value>-1.764</value>
            <property>aero/alpha-rad</property>
          </product>

          <!-- Provided Cm-q magnitude 10.0, normalized as q*c/(2V) -->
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

          <!-- Provided Cm-elevator magnitude 1.15, using current sign convention -->
          <product>
            <value>-1.15</value>
            <property>fcs/elevator-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>

    <function name="aero/sr75/rato_pitch_moment_lbf_ft">
      <value>0.0</value>
    </function>
  </axis>

  <!-- ROLL MOMENT -->
  <axis name="ROLL">
    <function name="aero/sr75/roll_moment_safe">
      <description>SR-75 roll moment: q*S*b*(Clp*p*b/2V + Cl_aileron*aileron)</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/bw-ft</property>
        <sum>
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

          <!-- Cl-aileron not provided yet; assumed -->
          <product>
            <value>0.08</value>
            <property>fcs/aileron-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>

  <!-- YAW MOMENT -->
  <axis name="YAW">
    <function name="aero/sr75/yaw_moment_safe">
      <description>SR-75 yaw moment: q*S*b*(Cn_beta*beta + Cn_r*r*b/2V + Cn_rudder*rudder)</description>
      <product>
        <property>aero/qbar-psf</property>
        <property>metrics/Sw-sqft</property>
        <property>metrics/bw-ft</property>
        <sum>
          <!-- Beta/yaw stability derivative not provided yet; assumed -->
          <product>
            <value>0.06</value>
            <property>aero/beta-rad</property>
          </product>

          <!-- Provided Cn-r = -0.15, normalized as r*b/(2V) -->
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

          <!-- Cn-rudder not provided yet; assumed -->
          <product>
            <value>0.08</value>
            <property>fcs/rudder-pos-norm</property>
          </product>
        </sum>
      </product>
    </function>
  </axis>

</aerodynamics>
'''

new_text, count = re.subn(
    r'<aerodynamics>.*?</aerodynamics>',
    new_aero,
    text,
    flags=re.S
)

if count != 1:
    raise SystemExit(f"ERROR: Expected to replace 1 aerodynamics block, replaced {count}")

path.write_text(new_text)
print("Applied takeoff aerodynamic model v2 using provided values.")
