# estimating pi with random darts

a little project that computes **pi using nothing but a random number generator**. this blew my mind a bit when i first saw it, so i built it.

the trick: a circle of radius 1 inside a 2×2 square covers exactly **π/4** of it. throw darts at random and count:

**π ≈ 4 × (darts inside the circle / all darts)**

that's **Monte Carlo simulation** — solving math with randomness. the same idea prices financial options and simulates physics.

## 5000 darts

![darts](images/darts.png)

## more darts → closer to pi

![convergence](images/convergence.png)

real numbers from my run:

```
      100 darts: 3.12000   error 0.02159
   10,000 darts: 3.15640   error 0.01481
1,000,000 darts: 3.14207   error 0.00048
```

the error shrinks like **1/√n** — getting 3.14 is easy, every extra digit costs ~100x more darts. classic Monte Carlo: trivially simple, expensive to make precise.

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/monte-carlo-pi.git
cd monte-carlo-pi
pip install -r requirements.txt

python pi.py            # quick estimates at different dart counts
# or open explore.ipynb for the charts
```

## what's next

- estimate the area of weird shapes the same way (anything you can test membership for)
- animate the darts landing as the estimate updates
- compare convergence with quasi-random (Sobol) sequences — they get there faster
