"""Writes the PLC labs: starter and solution share the same test program. Run: python3 tools/labs/instr/gen.py"""
import pathlib
H = pathlib.Path(__file__).parent
TAIL = """
CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
"""
HEAD = """
(* ---------------- test program: do not change ---------------- *)
PROGRAM TEST
  VAR
    (* DONE: finished tests, FAIL: number of the first failed test (0 = none), CODE: appears when all tests pass *)
    DONE AT %QW0 : INT;
    FAIL AT %QW1 : INT;
    CODE AT %QW2 : INT;
  END_VAR
"""
def make(name, top, todo, sol, test):
    (H / "solutions").mkdir(exist_ok=True)
    (H / name).write_text(top.strip("\n").replace("@@", todo.strip("\n")) + "\n" + HEAD + test.strip("\n") + "\nEND_PROGRAM\n" + TAIL)
    (H / "solutions" / name).write_text(top.strip("\n").replace("@@", sol.strip("\n")) + "\n" + HEAD + test.strip("\n") + "\nEND_PROGRAM\n" + TAIL)

make("heater.st", """
(* Lab 4: hold a water tank at the set point with a contactor.
   Change only ONOFF. The program TEST simulates the tank, 0.1 s for each scan, 60 times faster than real. *)

FUNCTION_BLOCK ONOFF
  VAR_INPUT
    PV, SP, HYS : REAL;         (* temperature, set point, half of the band: +-HYS *)
    ENABLE : BOOL;
    MIN_OFF : TIME;             (* the contactor must rest this long *)
  END_VAR
  VAR_OUTPUT
    HEAT : BOOL;
  END_VAR
  VAR
    REST : TON;
  END_VAR
@@
END_FUNCTION_BLOCK
""", """
  (* TODO: hysteresis, enable, and the pause of the contactor (timer REST) *)
  HEAT := PV < SP;
""", """
  REST(IN := NOT HEAT, PT := MIN_OFF);
  IF NOT ENABLE OR PV > SP + HYS THEN
    HEAT := FALSE;
  ELSIF PV < SP - HYS AND (HEAT OR REST.Q) THEN
    HEAT := TRUE;
  END_IF;
""", """
  VAR
    C : ONOFF;
    T_W : REAL := 25.0;         (* water, degrees C *)
    T_H : REAL := 25.0;         (* heater element *)
    TMIN, TMAX : REAL;
    k, STARTS, SHORT, OFFTIME : INT;
    OLD, ok, GO : BOOL;
    SP : REAL := 80.0;
  END_VAR
  k := k + 1;
  GO := k > 50 AND k < 3600;
  C(PV := T_W, SP := SP, HYS := 2.0, ENABLE := GO, MIN_OFF := T#10s);
  (* plant *)
  IF C.HEAT THEN T_H := T_H + 1.0; END_IF;
  T_H := T_H - (T_H - T_W) * 0.10;
  T_W := T_W + (T_H - T_W) * 0.02 - (T_W - 25.0) * 0.0006;
  (* measurements *)
  IF C.HEAT AND NOT OLD THEN
    STARTS := STARTS + 1;
    IF OFFTIME < 98 THEN SHORT := SHORT + 1; END_IF;
  END_IF;
  IF C.HEAT THEN OFFTIME := 0; ELSE OFFTIME := OFFTIME + 1; END_IF;
  OLD := C.HEAT;
  IF k = 1800 THEN TMIN := T_W; TMAX := T_W; END_IF;
  IF k > 1800 AND k < 3600 THEN TMIN := MIN(TMIN, T_W); TMAX := MAX(TMAX, T_W); END_IF;
  (* tests *)
  ok := TRUE;
  CASE k OF
    40:   DONE := 1; ok := NOT C.HEAT;                          (* 1: disabled = off *)
    200:  DONE := 2; ok := C.HEAT;                              (* 2: a cold tank is heated *)
    3500: DONE := 3; ok := TMIN > 76.0 AND TMAX < 84.0;         (* 3: near the set point *)
    3510: DONE := 4; ok := TMAX - TMIN > 2.5;                   (* 4: there is a band *)
    3520: DONE := 5; ok := SHORT = 0;                           (* 5: the contactor rests 10 s *)
    3530: DONE := 6; ok := STARTS < 25 AND STARTS > 3;          (* 6: few starts *)
    3610: DONE := 7; ok := NOT C.HEAT;                          (* 7: disabled again *)
          IF FAIL = 0 AND ok THEN CODE := 4826; END_IF;
  END_CASE;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 5000 THEN k := 5000; END_IF;
""")

make("conveyor.st", """
(* Lab 6: start a conveyor. START: the horn sounds for 3 s, then the motor runs until a stop condition.
   Change only CONVEYOR. *)

FUNCTION_BLOCK CONVEYOR
  VAR_INPUT
    START : BOOL;               (* push button, only its edge counts *)
    STOP_OK : BOOL;             (* normally closed stop button: FALSE = pressed or wire broken *)
    THERMAL_OK : BOOL;          (* FALSE = the motor protection has tripped *)
    PART : BOOL;                (* light barrier at the end *)
  END_VAR
  VAR_OUTPUT
    HORN, MOTOR : BOOL;
    COUNT : INT;                (* parts since the last start *)
  END_VAR
  VAR
    WARN : TON;
    ES, EP : R_TRIG;            (* edges of START and PART *)
    WANT : BOOL;                (* the memory: somebody wants the conveyor to run *)
  END_VAR
@@
END_FUNCTION_BLOCK
""", """
  (* TODO: edge, seal-in, horn for 3 s, motor, counter *)
  MOTOR := START;
""", """
  ES(CLK := START);
  EP(CLK := PART);
  IF ES.Q AND NOT WANT THEN
    WANT := TRUE;
    COUNT := 0;
  END_IF;
  IF NOT STOP_OK OR NOT THERMAL_OK THEN
    WANT := FALSE;
  END_IF;
  WARN(IN := WANT, PT := T#3s);
  MOTOR := WANT AND WARN.Q;
  HORN := WANT AND NOT WARN.Q;
  IF MOTOR AND EP.Q THEN
    COUNT := COUNT + 1;
  END_IF;
""", """
  VAR
    C : CONVEYOR;
    k : INT;
    ok, B_START, B_STOP, TH, PA : BOOL;
  END_VAR
  k := k + 1;
  B_START := (k >= 10 AND k < 15) OR (k >= 150 AND k < 400) OR (k >= 520 AND k < 525) OR (k >= 620 AND k < 625);
  B_STOP := NOT ((k >= 100 AND k < 105) OR (k >= 300 AND k < 303) OR (k >= 535 AND k < 537) OR (k >= 618 AND k < 630));
  TH := NOT (k >= 450 AND k < 500);
  IF k = 410 THEN B_START := TRUE; END_IF;
  PA := (k >= 20 AND k < 25) OR (k >= 60 AND k < 66) OR (k >= 70 AND k < 76) OR (k >= 80 AND k < 95);
  C(START := B_START, STOP_OK := B_STOP, THERMAL_OK := TH, PART := PA);
  ok := TRUE;
  CASE k OF
    5:   DONE := 1; ok := NOT C.MOTOR AND NOT C.HORN;             (* 1: quiet after power on *)
    20:  DONE := 2; ok := C.HORN AND NOT C.MOTOR;                 (* 2: the horn first *)
    45:  DONE := 3; ok := C.MOTOR AND NOT C.HORN;                 (* 3: the motor runs, button released *)
    98:  DONE := 4; ok := C.COUNT = 3;                            (* 4: three parts while it runs *)
    102: DONE := 5; ok := NOT C.MOTOR;                            (* 5: stop *)
    140: DONE := 6; ok := NOT C.MOTOR AND NOT C.HORN;             (* 6: it stays off *)
    200: DONE := 7; ok := C.MOTOR AND C.COUNT = 0;                (* 7: new start, counter at zero *)
    360: DONE := 8; ok := NOT C.MOTOR AND NOT C.HORN;             (* 8: a held START does not start again *)
    445: DONE := 9; ok := C.MOTOR;                                (* 9: pressed again: it runs *)
    452: DONE := 10; ok := NOT C.MOTOR;                           (* 10: motor protection *)
    515: DONE := 11; ok := NOT C.MOTOR AND NOT C.HORN;            (* 11: no start by itself when it is cool *)
    600: DONE := 12; ok := NOT C.MOTOR AND NOT C.HORN;            (* 12: stop during the horn *)
    680: DONE := 13; ok := NOT C.MOTOR AND NOT C.HORN;            (* 13: stop wins over start *)
         IF FAIL = 0 AND ok THEN CODE := 7259; END_IF;
  END_CASE;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 1000 THEN k := 1000; END_IF;
""")

make("alarm.st", """
(* Lab 7: one alarm for one event. Change only HI_ALARM. *)

FUNCTION_BLOCK HI_ALARM
  VAR_INPUT
    PV, HI_SP, BAND : REAL;     (* the alarm ends below HI_SP - BAND *)
    DELAY : TIME;               (* the value must be high for this time *)
    ACK : BOOL;                 (* button of the operator *)
  END_VAR
  VAR_OUTPUT
    ACTIVE : BOOL;              (* the condition is there now *)
    UNACK : BOOL;               (* nobody has confirmed it: the lamp flashes. It stays after the end of the event *)
    COUNT : INT;                (* number of alarms *)
  END_VAR
  VAR
    LATE : TON;
  END_VAR
@@
END_FUNCTION_BLOCK
""", """
  (* TODO: delay (timer LATE), dead band, count, acknowledge *)
  IF PV > HI_SP AND NOT ACTIVE THEN COUNT := COUNT + 1; UNACK := TRUE; END_IF;
  ACTIVE := PV > HI_SP;
""", """
  LATE(IN := PV > HI_SP, PT := DELAY);
  IF LATE.Q AND NOT ACTIVE THEN
    ACTIVE := TRUE;
    UNACK := TRUE;
    COUNT := COUNT + 1;
  ELSIF PV < HI_SP - BAND THEN
    ACTIVE := FALSE;
  END_IF;
  IF ACK THEN
    UNACK := FALSE;
  END_IF;
""", """
  VAR
    A, RAW : HI_ALARM;
    k : INT;
    NOISE, LEVEL : REAL;
    RN : DINT := 12345;
    ok, B : BOOL;
  END_VAR
  k := k + 1;
  RN := (RN * 1103 + 12345) MOD 65521;                      (* small random numbers *)
  NOISE := (DINT_TO_REAL(RN) / 65521.0 - 0.5) * 3.0;       (* +-1.5 % *)
  LEVEL := 70.0;
  IF k > 100 AND k <= 105 THEN LEVEL := 95.0; END_IF;     (* a short splash *)
  IF k > 200 AND k <= 900 THEN LEVEL := 85.4; END_IF;     (* near the limit for 70 s *)
  IF k > 1200 AND k <= 1300 THEN LEVEL := 92.0; END_IF;   (* a second event *)
  B := (k >= 950 AND k < 953) OR (k >= 1250 AND k < 1253);
  A(PV := LEVEL + NOISE, HI_SP := 85.0, BAND := 3.0, DELAY := T#1s, ACK := B);
  ok := TRUE;
  CASE k OF
    50:   DONE := 1; ok := NOT A.ACTIVE AND NOT A.UNACK AND A.COUNT = 0;   (* 1: normal level *)
    150:  DONE := 2; ok := A.COUNT = 0;                                    (* 2: a short splash is no alarm *)
    899:  DONE := 3; ok := A.COUNT = 1 AND A.ACTIVE;                       (* 3: noise at the limit: one alarm *)
    940:  DONE := 4; ok := NOT A.ACTIVE AND A.UNACK;                       (* 4: gone, but not confirmed *)
    960:  DONE := 5; ok := NOT A.UNACK;                                    (* 5: confirmed *)
    1240: DONE := 6; ok := A.COUNT = 2 AND A.ACTIVE AND A.UNACK;           (* 6: second event *)
    1290: DONE := 7; ok := A.ACTIVE AND NOT A.UNACK;                       (* 7: confirmed while active *)
    1400: DONE := 8; ok := NOT A.ACTIVE AND NOT A.UNACK AND A.COUNT = 2;   (* 8: end *)
          IF FAIL = 0 AND ok THEN CODE := 9014; END_IF;
  END_CASE;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 2000 THEN k := 2000; END_IF;
""")

make("batch.st", """
(* Lab 9, final project: a batch tank. Fill to 80 %, heat to 60 degrees C with the mixer on, hold 20 s, drain below 5 %.
   Change only BATCH. The program TEST simulates tank, valves and faults. *)

FUNCTION_BLOCK BATCH
  VAR_INPUT
    START, STOP_OK, RESET : BOOL;    (* STOP_OK: normally closed emergency stop, FALSE = pressed *)
    LEVEL_MA, TEMP_MA : REAL;        (* 4 to 20 mA: 0 to 100 %, 0 to 100 degrees C *)
  END_VAR
  VAR_OUTPUT
    FILL, DRAIN, HEAT, MIX : BOOL;
    STATE : INT;                      (* 0 idle, 1 fill, 2 heat, 3 hold, 4 drain, 9 fault *)
    BATCHES : INT;                   (* finished batches *)
  END_VAR
  VAR
    LEVEL, TEMP : REAL;
    HOLD, SLOW : TON;                (* 20 s of holding; 120 s is the longest time to fill *)
    ES : R_TRIG;
  END_VAR
@@
END_FUNCTION_BLOCK
""", """
  LEVEL := (LEVEL_MA - 4.0) / 16.0 * 100.0;
  TEMP := (TEMP_MA - 4.0) / 16.0 * 100.0;
  ES(CLK := START);
  (* TODO:
     - fault (state 9): signal below 3.6 mA or above 21 mA, STOP_OK = FALSE, or filling takes longer than 120 s
     - state 9 is left only with RESET, and only when the cause is gone
     - states 0 to 4 as in your diagram
     - the heater is on only with a level above 30 %, with the mixer on, and with hysteresis (59 to 61 degrees) in states 2 and 3
     - outputs from the state, all off in states 0 and 9 *)
  IF ES.Q THEN STATE := 1; END_IF;
  FILL := STATE = 1;
""", """
  ES(CLK := START);
  SLOW(IN := STATE = 1, PT := T#120s);
  HOLD(IN := STATE = 3, PT := T#20s);
  IF NOT STOP_OK OR LEVEL_MA < 3.6 OR LEVEL_MA > 21.0 OR TEMP_MA < 3.6 OR TEMP_MA > 21.0 OR SLOW.Q THEN
    STATE := 9;
  ELSE
    LEVEL := (LEVEL_MA - 4.0) / 16.0 * 100.0;
    TEMP := (TEMP_MA - 4.0) / 16.0 * 100.0;
    CASE STATE OF
      0: IF ES.Q THEN STATE := 1; END_IF;
      1: IF LEVEL >= 80.0 THEN STATE := 2; END_IF;
      2: IF TEMP >= 60.0 THEN STATE := 3; END_IF;
      3: IF HOLD.Q THEN STATE := 4; END_IF;
      4: IF LEVEL < 5.0 THEN STATE := 0; BATCHES := BATCHES + 1; END_IF;
      9: IF RESET THEN STATE := 0; END_IF;
    END_CASE;
  END_IF;
  FILL := STATE = 1;
  DRAIN := STATE = 4;
  MIX := STATE = 2 OR STATE = 3;
  IF NOT MIX OR LEVEL < 30.0 OR TEMP > 61.0 THEN
    HEAT := FALSE;
  ELSIF TEMP < 59.0 OR (STATE = 2 AND TEMP < 60.5) THEN
    HEAT := TRUE;
  END_IF;
""", """
  VAR
    B : BATCH;
    k, PHASE, W, HOLDING, BAD, OVER : INT;
    LV : REAL := 3.0;
    TW : REAL := 28.0;
    L_MA, T_MA, TMAX : REAL;
    P_START, P_STOP, P_RESET, STUCK, ok : BOOL;
  END_VAR
  k := k + 1;
  W := W + 1;                                       (* scans in this phase *)
  (* plant *)
  IF B.FILL AND NOT STUCK THEN LV := LV + 0.15; END_IF;
  IF B.DRAIN THEN LV := LV - 0.20; END_IF;
  IF LV < 0.0 THEN LV := 0.0; END_IF;
  IF B.HEAT THEN TW := TW + 0.08; END_IF;
  TW := TW - (TW - 28.0) * 0.0004;
  IF B.FILL AND TW > 28.0 THEN TW := TW - (TW - 28.0) * 0.004; END_IF;
  L_MA := 4.0 + LV * 0.16;
  T_MA := 4.0 + TW * 0.16;
  (* rules that must hold in every scan *)
  IF (B.FILL AND B.DRAIN) OR (B.HEAT AND NOT B.MIX) OR (B.HEAT AND LV < 30.0) OR ((B.FILL OR B.DRAIN OR B.HEAT OR B.MIX) AND (B.STATE = 0 OR B.STATE = 9)) THEN BAD := BAD + 1; END_IF;
  IF LV > 85.0 THEN OVER := OVER + 1; END_IF;
  IF B.STATE = 3 THEN HOLDING := HOLDING + 1; TMAX := MAX(TMAX, TW); END_IF;
  P_START := FALSE; P_STOP := TRUE; P_RESET := FALSE;
  ok := TRUE;
  CASE PHASE OF
    0: P_START := W >= 10 AND W < 15;                                    (* a normal batch *)
       IF W = 5 THEN DONE := 1; ok := B.STATE = 0; END_IF;                (* 1: idle *)
       IF W = 20 THEN DONE := 2; ok := B.STATE = 1 AND B.FILL; END_IF;    (* 2: it fills *)
       IF B.BATCHES = 1 OR W > 4000 THEN
         DONE := 3; ok := B.BATCHES = 1 AND LV < 6.0 AND TMAX > 59.0 AND TMAX < 63.0 AND HOLDING > 195 AND HOLDING < 206;  (* 3: hot, held 20 s, drained *)
         PHASE := 1; W := 0;
       END_IF;
    1: P_START := W >= 10 AND W < 12;                                    (* broken wire while heating *)
       IF B.STATE = 2 AND W < 5000 THEN W := 5000; END_IF;
       IF W > 5050 THEN T_MA := 0.0; END_IF;
       IF W = 5055 THEN DONE := 4; ok := B.STATE = 9; END_IF;             (* 4: fault, all off *)
       P_RESET := W > 5060 AND W < 5063;
       IF W = 5070 THEN DONE := 5; ok := B.STATE = 9; PHASE := 2; W := 0; END_IF;   (* 5: no reset with a broken wire *)
       IF W > 3000 AND W < 5000 THEN DONE := 4; ok := FALSE; PHASE := 2; W := 0; END_IF;
    2: P_RESET := W > 20 AND W < 23;                                     (* wire repaired *)
       IF W = 15 THEN DONE := 6; ok := B.STATE = 9; END_IF;               (* 6: the fault stays *)
       IF W = 30 THEN DONE := 7; ok := B.STATE = 0; LV := 3.0; PHASE := 3; W := 0; END_IF;     (* 7: reset *)
    3: P_START := W >= 5;                                                (* the button is stuck: emergency stop *)
       P_STOP := W < 100 OR W > 110;
       IF W = 105 THEN DONE := 8; ok := B.STATE = 9; END_IF;              (* 8: emergency stop *)
       P_RESET := W > 120 AND W < 123;
       IF W = 160 THEN DONE := 9; ok := B.STATE = 0; PHASE := 4; W := 0; LV := 3.0; END_IF;    (* 9: a held START does not start *)
    4: P_START := W >= 10 AND W < 12;                                    (* the valve is stuck *)
       STUCK := TRUE;
       IF W = 1100 THEN DONE := 10; ok := B.STATE = 1; END_IF;            (* 10: still waiting after 109 s *)
       IF W = 1230 THEN DONE := 11; ok := B.STATE = 9; PHASE := 5; END_IF;    (* 11: filling took too long *)
    5: DONE := 12; ok := BAD = 0 AND OVER = 0;                           (* 12: no forbidden outputs in any scan *)
       PHASE := 6;
       IF FAIL = 0 AND ok THEN CODE := 6038; END_IF;
  END_CASE;
  B(START := P_START, STOP_OK := P_STOP, RESET := P_RESET, LEVEL_MA := L_MA, TEMP_MA := T_MA);
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 30000 THEN k := 1; END_IF;
""")
