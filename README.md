<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/tianbaidi-os-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/tianbaidi-os-light.svg">
    <img alt="TIANBAIDI OS — rotating 3D ASCII torus T²" src="./assets/tianbaidi-os-dark.svg" width="680">
  </picture>
</p>

<details>
<summary>▶ boot sequence / open log</summary>

```ansi
[90m[00:00][0m _

[90m[00:01][0m [1;36mTIANBAIDI OS[0m
        booting mathematical environment...

[90m[00:02][0m [1;32m[ OK ][0m analysis
        [1;32m[ OK ][0m geometry
        [1;32m[ OK ][0m topology
        [1;32m[ OK ][0m artificial intelligence
        [1;33m[ .. ][0m world

[90m[00:03][0m mounting [36m/home/tianbaidi[0m
        ./render --object T² --animate

[90m[00:04][0m [1mwhoami[0m
        Zhan Yang / Tianbaidi

[90m[00:05][0m connecting an isolated world... [34m███████[90m░░░[0m  [36m∞[0m
        > _
```

</details>

<details>
<summary>▶ cat ~/research.bib</summary>

- **Homepage** · `tianbaidi.github.io`
- **Manuscript** · *The mean chord inequality for closed plane curves and its sharp exponent* (with Jianfeng Huang)
- **Lean 4 Formalization** · `Tianbaidi/Mean-Chord-Inequality-Lean`

</details>

<details>
<summary>▶ man torus</summary>

The spinning surface $T^2 \subset \mathbb{R}^3$ above is parameterized by

$$\mathbf{r}(u, v) = \big((R + r\cos v)\cos u,\ (R + r\cos v)\sin u,\ r\sin v\big), \qquad (u, v) \in [0, 2\pi)^2$$

with $R = 2.05$, $r = 1.0$, rendered via z-buffered Lambert shading into 28 periodic ASCII frames (`scripts/gen_torus_svg.py`) and animated with pure CSS keyframes.

</details>
