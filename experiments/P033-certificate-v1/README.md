# Three prime sums suffice to connect every initial interval — finite certificate v1

The two files support the finite part of the all-order connectivity theorem in [P033](../../theorems/P033-universal-three-prime-sum-connectivity.md).

Run with Python 3.8 or later:

    python3 verify_certificate.py

No third-party dependencies. Do not use the optimization flag (-O), since the verifier uses assertions.

The CSV lists 103 consecutive intervals and three prime labels for each. The verifier checks primality by trial division, coprimality of the half-differences, both endpoint inequalities of the reflection criterion, adjacency of the intervals, and coverage through 10,034,390,380. It also checks orders 3 through 120 by exhaustive prime-palette search and verifies the three rational sieve-error bounds. The analytic argument for orders at least ten billion and the two-label classification are mathematical arguments in the theorem note, not conclusions of this program.

SHA-256:
    
    1f736f5cef41a825a0ab904eb87cb369ee7eb7c94e023f22a7b5b7d75a026e65  prime_triples.csv
    8e25c0ff9df892545404b938f07ee652e1609ee8047516bfde110c83da536dbb  verify_certificate.py

The separate CSV and verifier are retained as a versioned pair. They supplement, and do not replace, the embedded certificate in the earlier verifier.

The computer-assisted theorem is not a claim of established historical priority or peer-reviewed publication.
