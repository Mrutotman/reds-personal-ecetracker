(* Lab 3: scale a 4 to 20 mA signal, find a broken wire, compute and count the flow.
   Change only SCALE and FLOW. The program TEST feeds them and shows the result. *)

FUNCTION_BLOCK SCALE
  VAR_INPUT
    mA : REAL;                  (* measured current *)
    LO, HI : REAL;              (* value at 4 mA and at 20 mA *)
  END_VAR
  VAR_OUTPUT
    PV : REAL;                  (* scaled value; it keeps the last good value during a fault *)
    FAULT : BOOL;               (* TRUE below 3.6 mA or above 21.0 mA *)
  END_VAR
  FAULT := (mA < 3.6) OR (mA > 21.0);
  IF NOT FAULT THEN
    PV := LO + (mA - 4.0) / 16.0 * (HI - LO);
  END_IF;
END_FUNCTION_BLOCK

FUNCTION_BLOCK FLOW
  VAR_INPUT
    DP, DP_MAX : REAL;          (* pressure difference of an orifice, kPa *)
    Q_MAX : REAL;               (* flow at DP_MAX, m3/h *)
    OK : BOOL;                  (* FALSE: signal fault, do not count *)
    TS : REAL;                  (* time of one scan, s *)
  END_VAR
  VAR_OUTPUT
    Q : REAL;                   (* m3/h, 0 below 1% of DP_MAX *)
    TOTAL : REAL;               (* m3 *)
  END_VAR
  IF DP < 0.01 * DP_MAX THEN
    Q := 0.0;
  ELSE
    Q := Q_MAX * SQRT(DP / DP_MAX);
  END_IF;
  IF OK THEN
    TOTAL := TOTAL + Q * TS / 3600.0;
  END_IF;
END_FUNCTION_BLOCK

(* ---------------- test program: do not change ---------------- *)
PROGRAM TEST
  VAR
    (* DONE: finished tests, FAIL: number of the first failed test (0 = none), CODE: appears when all tests pass *)
    DONE AT %QW0 : INT;
    FAIL AT %QW1 : INT;
    CODE AT %QW2 : INT;
  END_VAR
  VAR
    SC : SCALE; FL : FLOW;
    k : INT := 0; ok : BOOL;
  END_VAR
  k := k + 1;
  CASE k OF
    1: SC(mA := 4.0, LO := 0.0, HI := 50.0);    ok := ABS(SC.PV) < 0.001 AND NOT SC.FAULT;
    2: SC(mA := 20.0, LO := 0.0, HI := 50.0);   ok := ABS(SC.PV - 50.0) < 0.001;
    3: SC(mA := 12.0, LO := -50.0, HI := 150.0); ok := ABS(SC.PV - 50.0) < 0.001;
    4: SC(mA := 3.8, LO := 0.0, HI := 100.0);   ok := ABS(SC.PV + 1.25) < 0.001 AND NOT SC.FAULT;
    5: SC(mA := 8.0, LO := 0.0, HI := 100.0);   ok := ABS(SC.PV - 25.0) < 0.001;
       SC(mA := 0.0, LO := 0.0, HI := 100.0);   ok := ok AND SC.FAULT AND ABS(SC.PV - 25.0) < 0.001;
    6: SC(mA := 21.5, LO := 0.0, HI := 100.0);  ok := SC.FAULT;
    7: SC(mA := 16.0, LO := 0.0, HI := 100.0);  ok := NOT SC.FAULT AND ABS(SC.PV - 75.0) < 0.001;
    8: FL(DP := 25.0, DP_MAX := 25.0, Q_MAX := 40.0, OK := TRUE, TS := 0.0);  ok := ABS(FL.Q - 40.0) < 0.001;
    9: FL(DP := 6.25, DP_MAX := 25.0, Q_MAX := 40.0, OK := TRUE, TS := 0.0);  ok := ABS(FL.Q - 20.0) < 0.001;
    10: FL(DP := 0.2, DP_MAX := 25.0, Q_MAX := 40.0, OK := TRUE, TS := 0.0);  ok := FL.Q = 0.0;
    11: FL(DP := -0.5, DP_MAX := 25.0, Q_MAX := 40.0, OK := TRUE, TS := 0.0); ok := FL.Q = 0.0;
  ELSE
    IF k > 100 AND k <= 700 THEN              (* 600 scans of 0.1 s with 20 m3/h *)
      FL(DP := 6.25, DP_MAX := 25.0, Q_MAX := 40.0, OK := TRUE, TS := 0.1);
    ELSIF k > 700 AND k <= 800 THEN           (* fault: nothing is counted *)
      FL(DP := 25.0, DP_MAX := 25.0, Q_MAX := 40.0, OK := FALSE, TS := 0.1);
    END_IF;
    ok := TRUE;
    IF k = 700 THEN ok := ABS(FL.TOTAL - 0.33333) < 0.001; END_IF;
    IF k = 800 THEN ok := ABS(FL.TOTAL - 0.33333) < 0.001; END_IF;
    IF k > 801 THEN k := 801; END_IF;
  END_CASE;
  IF k < 12 THEN DONE := k; ELSIF k = 700 THEN DONE := 12; ELSIF k = 800 THEN DONE := 13; END_IF;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k = 801 AND FAIL = 0 THEN CODE := 3147; END_IF;
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
