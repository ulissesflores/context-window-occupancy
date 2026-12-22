# Records the integrity check. Run from the repository root: vhs assets/demo/verify-dark.tape
Output assets/demo/verify-dark.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 300
Set Padding 20
Set Theme "GitHub Dark"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 make_provenance.py --verify" Sleep 500ms Enter
Sleep 4s
Type "python3 code/provenance_chain.py selftest" Sleep 500ms Enter
Sleep 4s
