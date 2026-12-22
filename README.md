# castline-sandbox

A small, real Python project that [Castline](https://ika100.github.io/castline-gitops/) builds changes in during the
measured M1 journey ([runbook](https://github.com/ika100/castline-gitops/blob/main/docs/journey/m1.md)).

Issues triaged here become units on the owner's Castline server. Each one should end as a pull request merged on green CI.

```bash
python -m pip install -e '.[test]'
python -m pytest
```

There is no license. This is a test bed, not a library to reuse.
