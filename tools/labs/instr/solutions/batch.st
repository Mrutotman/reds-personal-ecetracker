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
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
