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
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
