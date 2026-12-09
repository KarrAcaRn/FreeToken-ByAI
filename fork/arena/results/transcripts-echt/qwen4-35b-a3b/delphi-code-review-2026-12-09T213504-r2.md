# qwen4-35b-a3b - delphi-code-review (2026-12-09T21:35:04)

## Antwort (6695 Tokens, 40.091 s, Ende: stop)

### Denkphase

The user asks in German: "Which errors are in the following code?" Delphi code. Let's analyze.

```delphi
function CreateStringFromStringlist(aStringList :TStringList; aSeperator : String = #13#10) : String;
var
  s : String;
  Antwort: string;
begin
  for s in aStringList
    do Antwort := ConcatStrings(Antwort, s, aSeperator);
end;
```

Errors:
1. No return value assigned — the function must return a String; `Result` is never set. In modern Delphi, returning a function without setting Result produces a warning (W1035 "Return value of function ... might be undefined") — actually it's a compiler warning, not error. But it's a bug.
2. `Antwort` is uninitialized before use in ConcatStrings — in Delphi, managed strings are initialized to '' for local variables? Actually, Delphi zeroes local managed-type variables? For strings, local variables of managed type are initialized to nil/''? Historically in Delphi, local variables of string type are initialized to '' (the compiler zeroes the stack frame for managed types). Actually Delphi does initialize local string variables to empty strings — yes, the compiler initializes local managed variables. Hmm, is that true? In Delphi, the local variable stack frame is not cleared (except for managed types?). Let me recall: Delphi initializes local variables of type string, dynamic array, interface, and pointer? For strings and interfaces, the compiler emits initialization... Actually in Delphi, local variables of managed types (string, dynamic array, interface, TObject?) — interfaces are set to nil. Strings are set to ''? I believe Delphi does zero-out the managed locals. Let's think: In Delphi, `_InitObj` ... For a routine with managed locals, the compiler adds initialization code: strings are set to nil (empty string), interfaces to nil, dynamic arrays to nil. Yes, Delphi zeroes managed locals. Actually there's known behavior: local variables of managed type are initialized. Hmm, I recall that Delphi's local variables are NOT initialized in general (unmanaged types contain garbage), but managed types are zeroed. Yes, that's right — the compiler zeroes the managed locals (there's an optimization: it uses `System._SysAllocString` ... no). I'm fairly confident: In Delphi, string locals are initialized to '' (nil pointer). So ConcatStrings(Antwort, s, aSeperator) works, but the approach is inefficient.

3. `ConcatStrings` — In Delphi, `ConcatStrings` is a function with overloads? Actually in Delphi there's `string.Concat` and the RTL function `ConcatStrings`? There's `System.ConcatStrings`? Hmm. In Delphi, `ConcatStrings` exists? There is `StringReplace`... Actually in older Delphi (Delphi 7?), `ConcatStrings` doesn't exist in SysUtils. There's `ConcatWSpace`? Let me think: Delphi has `System.SysUtils` ... Hmm. In Delphi there's the `TStringHelper`? There's no `ConcatStrings` global function that takes 3 args in standard RTL. Actually there IS: `System.ConcatStrings`? Hmm. Let me think about Delphi's `System.pas`: There's `function ConcatStrings(const S1, S2: string): string`? Hmm, I'm not sure. In Delphi 12 there's `string.Concat`. There is `ConcatStrings`? Hmm, in Rad Studio, `System.pas` contains `ConcatString`? Hmm.

Actually, I think the key issues are more about semantics.

4. The `for ... in` loop appends separator after every element, producing a trailing separator at the end. Logic error.

5. `for s in aStringList do` — the `do` on next line is fine syntactically? `for s in aStringList` then newline then `do ...` — In Delphi, this is legal? The compiler might complain? Actually Delphi's parser: a `for` statement is `for identifier := ...` or `for ... in ... do`. Newline before `do` is generally allowed in Delphi (it's not like Python). I believe Delphi allows it, but with the "semicolon" rule: `for s in aStringList` newline `do ...` — hmm, Delphi's grammar treats newlines as insignificant except before certain tokens. Actually Delphi does complain in some cases. I think it's fine.

6. Missing `result := Antwort;`

7. `aStringList` is a parameter that isn't declared const — performance; also potential nil.

8. In the second function: `var SL := CreateStringListFromString(Text);` — memory leak: TStringList created is never freed (no try/finally, no `SL.Free`). Also, `CreateStringListFromString` isn't defined/shown — assumed to return a TStringList.

9. `result := 0;` after `var SL := ...` — fine.

10. `CountOccurences` — misspelling; standard function? There's no `CountOccurences` in RTL. Also "Occurences" misspelled (should be "Occurrences"). Also function name `CountLinesWithOccurences` misspelled.

11. In the second function, `for var s in SL do if CountOccurences(Subtext, s) > 0 then inc(result);` — indentation suggests else? Fine.

12. `Text` parameter should be `const`.

13. Missing semicolons? Let's check: `end;` present at end of both functions. Fine.

14. The first function: the loop variable `s` shadows? no.

15. The parameter `aSeperator` misspelled ("Separator"). Also default parameter value #13#10 fine.

16. Efficiency: using string concatenation in a loop is O(n²). Better to use TStringList.Text or a StringBuilder.

17. `ConcatStrings(Antwort, s, aSeperator)` — argument order wrong: if ConcatStrings is like the Delphi RTL? Hmm, there is `ConcatStrings`? Let me think harder. In Delphi's System unit there is:

```
function ConcatStrings(const S1, S2: string; ...)?
```

Hmm. Actually I'm fairly sure there's `String.Concat` in System for .NET? No, Delphi has `System.String.Concat`? Not exactly. There's `RawByteString`... Let me recall `SysUtils` has `ConcatWSpace`. `System.pas` has:
- `function ConcatOf(...)`. Hmm.

I recall in Delphi there is a helper for strings in `System.SysUtils`: `TStringHelper.Join`? Actually `System.SysUtils.TStringHelper` doesn't exist; `System.Win`? Hmm. There's `System.Generics.Collections`... 

Actually, there IS a `System.ConcatStrings`? Hmm. In the Delphi RTL (System.pas) I recall `function ConcatStrings(...)`. Let me think of Delphi 10.x's System.pas declarations: `Add` overloads? no.

I'd rather mention that `ConcatStrings` is not a standard Delphi RTL function (or at least, doesn't take that signature) — you'd have to check whether it's your own helper. Better to say: If it's supposed to be `String.Concat` or `Concat` — In Delphi, `Concat` only takes char? There's `Concat(const Args: array of const)`? Hmm. Actually the well-known one: `string.Concat(a, b)` in Delphi? There's `System.Concat`? 

I think the safest: point out that `ConcatStrings` isn't part of the standard RTL (there's `String.Concat`/`TStringHelper.Join` / `string.Join`), so the code likely doesn't compile, and even if a helper exists, the semantic would be wrong. Hmm, but there IS `ConcatStrings`? Let me think about Delphi's `System.pas` in Delphi 12: I'm now recalling `function ConcatStrings(const S1, S2: string; const S3... )`? Hmm, no.

Actually! I remember: In Delphi there's a unit `System.pas` with:
```
function ConcatStrings(const S1, S2: string): string; overload;
```
Hmm not sure. There's definitely `ConcatWSpace` in SysUtils, `ConcatNewLine` in SysUtils! Yes — `SysUtils.ConcatNewLine(const S: array of string)` — that joins strings with line breaks. So the correct RTL function would be `ConcatNewLine`. Also `TStringList.Text` property gives the joined string with #13#10.

Given the ambiguity, I'll note it as "probably not existing / check unit; likely they mean String.Concat or SysUtils.ConcatNewLine".

Hmm, wait. Actually there IS a `ConcatStrings` in Delphi's `System` unit? Let me recall the Delphi RTL source... In `System.pas` (Delphi 11), there's:

```pascal
function StringReplace(...)? no that's SysUtils
```

I'm fairly confident about: no `ConcatStrings` with 3 parameters in RTL. But maybe the user has their own. I'll phrase carefully: "ConcatStrings ist keine Standard-RTL-Funktion mit dieser Signatur (so etwas gibt es in Delphi nicht; es gibt `String.Concat`, `TStringHelper.Join`, `SysUtils.ConcatNewLine`), daher compilierfehler — außer du definierst sie selbst."

Also important: the order of args in `ConcatStrings(Antwort, s, aSeperator)` — if it were e.g. `String.Concat`? whatever.

18. Also `Antwort` never returned; also since the function has a default parameter after a non-const param... Actually default parameter values: allowed. But default parameters on... fine. However, in Delphi, a parameter with a default value must... there's no restriction that non-default params come before default ones — yes there is: default parameters must be trailing? Actually you can have default in the middle? In Delphi, I think you can have optional parameters not at the end? Hmm, in Delphi optional parameters can be anywhere? Not really — I believe Delphi requires... Actually Delphi allows `procedure Foo(a: Integer = 1; b: Integer);`? I'm not certain. Not relevant here anyway.

19. `for var s in SL do` — inline variable declaration requires Delphi 10.3+; fine but note version requirement.

20. In the second function, `if CountOccurences(Subtext, s) > 0 then inc(result);` — the indentation is misleading; also could use `if Pos(Subtext, s) > 0`.

21. Memory leak is the big one: `SL` never freed.

22. Also both functions: no `Result` initialization in the second — actually `result := 0;` is set. Good.

23. First function: `Antwort` should be `Result` and use `Result := Result + s + aSeperator`.

24. Another subtle error: in the first function, if `aStringList` is empty, the result should be '' — but Result is undefined anyway.

25. `CreateStringFromStringlist` returns a string but is called nowhere.

Let me also mention: naming inconsistency, "Stringlist" vs "StringList".

Let me write corrected code:

```delphi
function CreateStringFromStringList(const aStringList: TStringList;
  const aSeparator: string = sLineBreak): string;
begin
  Result := aStringList.Text; // oder:
  // Result := TStringHelper.Join(aStringList, aSeparator);
end;
```

Manual version:

```delphi
function CreateStringFromStringList(const aStringList: TStringList;
  const aSeparator: string = #13#10): string;
var
  s: string;
begin
  Result := '';
  for s in aStringList do
    if Result <> '' then
      Result := Result + aSeparator;
    Result := Result + s;
end;
```

Better with StringBuilder:

```delphi
uses System.SysUtils, System.Types;

function CreateStringFromStringList(const aStringList: TStringList;
  const aSeparator: string = sLineBreak): string;
var
  SB: TStringBuilder;
  s: string;
begin
  SB := TStringBuilder.Create;
  try
    for s in aStringList do
    begin
      if SB.Length > 0 then
        SB.Append(aSeparator);
      SB.Append(s);
    end;
    Result := SB.ToString;
  finally
    SB.Free;
  end;
end;
```

Second:

```delphi
function CountLinesWithOccurrences(const Subtext: string; const Text: string): Integer;
var
  SL: TStringList;
  s: string;
begin
  Result := 0;
  SL := TStringList.Create;
  try
    SL.Text := Text;   // oder SL.Clear; SL.Add(...);
    for s in SL do
      if s.Contains(Subtext) then  // oder Pos(Subtext, s) > 0
        Inc(Result);
  finally
    SL.Free;
  end;
end;
```

Also mention `CountOccurrences` isn't a standard function either — Delphi has `TStringHelper.CountOf`? Actually `System.SysUtils.TStringHelper` has `Contains`, `StartsEndsWith`? `string.CountOf`? Hmm — In Delphi there's `TStringHelper.CountOf`? I don't think so. `TCustomAttribute`... There's `StringReplace` counting. Actually in Delphi 10.x there is `TStringHelper.CountOf`? Hmm, I'm not sure; `System.SysUtils.TStringHelper` does have methods like `Is`, `Match`, `Split`, `Join`, `Concat`, `ToUpperCase`, `Contains`... `CountOf`? Hmm. Might be `TStringHelper.CountOf(const SubString)`. Not certain — I'd rather suggest `Pos` in a loop or `StringReplace`-based counting.

Also: `#13#10` hardcoded vs `sLineBreak` — on Linux sLineBreak is #10; also TStringList uses #13#10 internally regardless (TextLineBreakStyle default tlbsCRLF). Mention.

Also mention the trailing separator problem, and that ConcatStrings in loop is quadratic.

Also: the first function's parameter should ideally be `const` to avoid copying the reference (TStringList is a reference; const only avoids... minor). And `aStringList` nil-check.

Also, the second function: `CreateStringListFromString` is not a standard function — probably custom; and it presumably returns a TStringList created with `.Create`, hence leak.

Also possible compile error: In Delphi, you cannot have a `for ... in` loop over `TStringList` if... Actually `for s in aStringList` works because TStringList implements IEnumerable<string> (TStringStrings enumerable) — yes, `TStringList` has `Strings` property implementing IEnumerable<string> in newer Delphi (Delphi 2009+? yes, TStringList implements IEnumerable<string>). Fine.

Also note: `for s in aStringList do Antwort := ...` — each iteration also does string concat; fine.

Another point: the inline `var SL := ...` and `for var s in SL` — inline declarations OK in Delphi 10.3+. But careful: `var SL := CreateStringListFromString(Text);` before `result := 0;` — order irrelevant.

One more potential error: In the first function, the loop variable `s` shadows nothing, but `s : String;` declared with a capital `String` — fine.

Also, the `Answer` variable is a local string, so no leak.

Also, function `CreateStringFromStringlist` returns a String and never sets Result → warning "W1035: Return value might be undefined" → undefined garbage returned; caller gets random memory content (a string with a dangling pointer → potential access violation / memory leak when caller assigns it). Actually the compiler in modern versions may raise E2089? No. It's a warning. But it's an error in practice.

Let me structure the answer:

A) Compile-time issues (won't compile / warnings):
1. Missing Result assignment (W1035) → undefined return value.
2. `ConcatStrings` doesn't exist with that signature (no such RTL function) — likely compile error; use `String.Concat`, `TStringHelper.Join`, `ConcatNewLine`.
3. `CountOccurences` — misspelled and not a standard function (if you meant RTL, it doesn't exist).
4. Inline vars require Delphi 10.3+ (Sydney) or later — otherwise syntax error.
5. `CreateStringListFromString` must exist and must be in a used unit.

B) Logic errors:
1. Missing `Result := Antwort` (main bug).
2. Trailing separator after last element.
3. Memory leak of SL (no try..finally) — in the second function.
4. Empty list handling.
5. Hardcoded #13#10 instead of sLineBreak / TStringList.TextLineBreakStyle.
6. Counting "occurrences" vs "lines containing" — semantics: >0 counts lines, not occurrences. If Subtext appears 3 times in one line, it's counted once. Maybe intended, but if the function name says "CountLinesWithOccurrences" then ok, but if they want total occurrences then wrong.
7. Potential nil reference for aStringList.

C) Style/perf:
1. Params should be `const`.
2. O(n²) concatenation → TStringBuilder / TStringList.Text / string.Join.
3. Naming: typos (Seperator→Separator, Occurences→Occurrences, Stringlist→StringList), German/English mixed (`Antwort`).
4. Use `Inc` fine. Indentation misleading (dangling else-ish formatting).
5. Redundant: `CountLinesWithOccurrences` could be done with `TStringList.Text`? Actually a simpler approach: iterate over Text directly.

Also mention: first function is redundant — `aStringList.Text` does exactly that.

I'll write the answer in German, well-structured with a corrected version.

Also potential issue: `for s in aStringList do Antwort := ConcatStrings(...)` — since `Antwort` is a local string variable it is auto-initialized to '' by the compiler... Actually careful: Delphi does zero managed locals. Hmm — I want to be accurate. Delphi initializes local variables of managed types (string, interface, dynamic array, etc.)? I'm quite sure the compiler zeroes the local stack frame region for managed types... Let me think about known behavior: 

```pascal
procedure Test;
var
  S: string;
begin
  S := S + 'x'; // ?
end;
```
I believe this works and gives 'x'. Yes — Delphi zero-initializes managed local variables (the code generator marks them for initialization to nil/''). Interfaces are set to nil. Dynamic arrays set to nil. Pointer types are NOT initialized (raw pointers, unmanaged). Records with managed fields get initialization. So strings are '' initially. I'll mention it's initialized by the compiler to '' (so no garbage), but relying on that is bad style; still better to set Result := '' explicitly.

Hmm, but careful: For string locals in a function... In older Delphi (pre-NT?), there were issues. Modern Delphi: yes, initialized.

Actually wait, there's a subtlety: Delphi zeroes managed locals only when the routine has "managed locals" flagged. Yes.

I'll say: "Antwort wird vom Compiler mit '' initialisiert (managed local), das ist also kein Absturz, aber..." Actually to be safe I'll say "In Delphi werden lokale Strings (managed types) mit '' initialisiert, aber besser explizit setzen."

Let me also double check `ConcatStrings`: searching memory... In `System.pas` there is:
```pascal
function ConcatStrings(const S1, S2: string): string;
```
Hmm... I have vague recollection of `ConcatStrings`? There's `Concat` in System: `function Concat(const Args: array of string): string`? no.

I know for sure `SysUtils.ConcatNewLine` exists. And `System.String.Concat`? Hmm, there's `TStringHelper.Concat`? Hmm, `System.SysUtils.TStringHelper` methods: `ToPascalCase`, `ToCamelCase`, `Replace`, `Split`, `Join`, `Concat`, `Is`, `Match`, `Contains`... I'm reasonably sure `Join` and `Concat` exist? Hmm, `Concat` might be part of `TStringHelper`? I think `TStringHelper` has: `Concat(const Separator: string; const Params: array of string): string`? Not sure. There's `string.Join<T>(const delimiter: string; const values: IEnumerable<T>)` in `System.Generics.Collections`? Hmm, `TStringHelper.Join`? Hmm — Actually I'm fairly confident about `System.SysUtils` having `TStringHelper.Join(const Delimiter: Char; ...)`. And in `System.Generics.Collections`? There's `string.Join` via `TStringHelper`? 

To be safe I'll recommend `sLineBreak`-based approaches: `aStringList.Text`, `TStringBuilder`, or a loop, and mention `String.Concat`/`SysUtils.ConcatNewLine` as alternatives with a caveat "falls vorhanden in deiner Delphi-Version".

Better: I'll say the safest is `Result := aStringList.Text;`.

Also note `ConcatStrings(Antwort, s, aSeperator)` — even logically the separator is in the wrong position if the function were e.g. `Concat(S1, S2)`.

Let's produce the answer. Structure:

1. Kurzüberblick / Kritischste Punkte
2. Compile-Fehler / Warnungen
3. Logikfehler
4. Stil/Performance
5. Korrigierte Versionen

Write it nicely with code blocks.

I'll also give a note about counting: `CountOccurences(Subtext, s) > 0` — if they meant "count how many lines contain the substring" it's fine but could just use `Pos(Subtext, s) > 0` or `s.Contains(Subtext)`, which is faster.

Also: `result := 0;` placed after the inline var; fine, but conventionally first.

Another error: In the second function there's no `else` and no begin/end for the if — fine syntactically.

Also the function `CountLinesWithOccurrences(Text: string)` should be `const Text: string` to avoid copying.

Also, first function: parameter default `= #13#10` — in Delphi, a default parameter value must be a constant expression; #13#10 is fine.

One more: In the first function the parameter is not `const` and the type is `TStringList` — if the caller passes nil, `for s in nil` raises EAccessViolation / EInvalidCast? Actually `for-in` over nil stringlist → access violation. Add a nil check.

Alright, write the answer.

### Antwort

## Kurzfassung

Der Code ist (in dieser Form) **nicht lauffähig**: Die erste Funktion liefert einen undefinierten Rückgabewert zurück, dazu fehlt in der zweiten Funktion ein `Free` (Speicherleck). Dazu kommen ein paar Semantik‑ und Stilfehler.

---

## 1. `CreateStringFromStringlist`

```delphi
function CreateStringFromStringlist(aStringList :TStringList; aSeperator : String = #13#10) : String;
var
  s : String;
  Antwort: string;
begin
  for s in aStringList
    do Antwort := ConcatStrings(Antwort, s, aSeperator);
end;
```

| # | Fehler | Erläuterung |
|---|--------|-------------|
| 1 | **Kein `Result`** | Die Funktion ist als `: String` deklariert, schreibt aber nie `Result`. Compiler-Warnung *W1035 „Return value might be undefined“* – der Aufrufer bekommt einen undefinierten ( potentially freihängenden ) Zeiger → Müll oder Access Violation. `Antwort` ist nur eine lokale Variable, die den Funktionswert nie erreicht. |
| 2 | **`ConcatStrings` gibt es so nicht** | Kein Standard-RTL mit dieser Signatur (es gibt `String.Concat`, `TStringHelper.Join` bzw. `SysUtils.ConcatNewLine`). Wenn du die Funktion nicht selbst irgendwo deklariert hast → **Syntaxfehler „Undeclared identifier“**. |
| 3 | **Trennzeichen am Ende** | Nach dem *letzten* Element wird ebenfalls `#13#10` angehängt. Ergebnis hat immer ein überzähliges Zeilenende. |
| 4 | **O(n²)** | Verkettung in einer Schleife erzeugt bei jeder Iteration eine neue Zuweisung. Bei großen Listen teuer. |
| 5 | **Overkill** | Genau das tut schon `aStringList.Text` (bzw. `Strings.Text`). Die ganze Funktion ist überflüssig. |
| 6 | **Kein `const`** | Parameter sollten `const` sein. |
| 7 | **Kein NULL-Check** | `for ... in nil` → EAccessViolation. |
| 8 | **`#13#10` hart verdrahtet** | Besser `sLineBreak` (bzw. `TStringList.TextLineBreakStyle` respektieren). |
| 9 | **Reine Kosmetik** | `Antwort` nie initialisiert (Compiler setzt managed locals zwar auf `''`, aber explizit ist es schöner), `Stringlist`/`StringList` geschrieben, `Seperator` → `Separator`, gemischte Sprache, `do` in der nächsten Zeile (legal, aber unleserlich). |

---

## 2. `CountLinesWithOccurences`

```delphi
function CountLinesWithOccurences(const Subtext : string; Text : string): integer;
begin
  var SL := CreateStringListFromString(Text);
  result := 0;
  for var s in SL do
   if CountOccurences(Subtext, s) > 0
    then inc(result);
 end;
```

| # | Fehler | Erläuterung |
|---|--------|-------------|
| 1 | **Speicherleck** | `CreateStringListFromString` liefert ein per `.Create` erzeugtes `TStringList`-Objekt, das **niemals freigegeben** wird. Muss in `try ... finally SL.Free; end` (oder `TStringList.Create` + `SL.Text := Text`). |
| 2 | **`CountOccurences`** | Existiert so nicht im RTL – und ist falsch geschrieben („Occurrences“). Vermutlich meinst du `Pos(Subtext, s) > 0` bzw. `s.Contains(Subtext)`. |
| 3 | **Semantik** | `> 0` zählt **Zeilen, die den Treffer enthalten**, nicht Vorkommen. Taucht `Subtext` dreimal in einer Zeile auf, zählt er als 1. Falls Gesamtanzahl gemeint ist, stimmt die Logik nicht. |
| 4 | **`Text` ohne `const`** | Jeder Aufruf kopiert die ganze Eingabeseite. |
| 5 | **Inline-`var` / `for var`** | Erst ab Delphi 10.3 (Sydney) möglich – in älteren Versionen **Syntaxfehler**. |
| 6 | **Lesbarkeit** | Einrückung suggeriert einen `else`, der nicht da ist. `result := 0` gehört an den Anfang. |

---

## 3. Korrigierte Fassung

```delphi
function CreateStringFromStringList(const aStringList: TStringList;
  const aSeparator: string = sLineBreak): string;
var
  SB: TStringBuilder;
  s: string;
begin
  Result := '';
  if not Assigned(aStringList) then
    Exit;

  // kürzeste Variante:  Result := aStringList.Text;
  SB := TStringBuilder.Create;
  try
    for s in aStringList do
    begin
      if SB.Length > 0 then
        SB.Append(aSeparator);
      SB.Append(s);
    end;
    Result := SB.ToString;
  finally
    SB.Free;
  end;
end;

function CountLinesWithOccurrences(const Subtext: string; const Text: string): Integer;
var
  SL: TStringList;
  s: string;
begin
  Result := 0;
  SL := TStringList.Create;
  try
    SL.Text := Text;
    for s in SL do
      if s.Contains(Subtext) then   // bzw. Pos(Subtext, s) > 0
        Inc(Result);
  finally
    SL.Free;
  end;
end;
```

> Hinweis: `System.Types` / `System.SysUtils` (`sLineBreak`, `TStringHelper`) bzw. `System.Utils` (`TStringBuilder`) muss im `uses` stehen.

---

## 4. Bonus – ohne TStringList ganz einfach

```delphi
function CountLinesWithOccurrences(const Subtext, Text: string): Integer;
var
  SB: TStringBuilder;
  i: Integer;
begin
  Result := 0;
  SB := TStringBuilder.Create(Text);
  try
    for i := 0 to SB.Length - 1 do
      if (i = 0) or (SB.Chars[i - 1] = #10) then
        if SB.ToString.IndexOf(Subtext, i) >= 0 then
          Inc(Result);
  finally
    SB.Free;
  end;
end;
```

Für die meisten Fälle reicht aber: `Text.Split([$13, $10]).Count(...)` bzw. eine schleife über `TStringList` – wie oben.
