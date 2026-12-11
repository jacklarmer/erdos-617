# Choosing a color with at most eight large deficits

[Typeset PDF](eight.pdf) · [LaTeX source](eight.tex) · [Project overview](README.md)

**Candidate partial result for [Erdős #617](https://www.erdosproblems.com/617).** Call an $r$-coloring of $K_{r^2+1}$ balanced if every $r+1$ vertices see every color. A line is a monochromatic clique of order $r$. The argument at the start of [Section 1 of the cutoff paper](cutoff8.md) gives a line in a least-used color for $r\ge13$. The line argument itself uses only $r\ge6$.

**Theorem.** Suppose $r\ge13$ and the coloring is balanced. Fix any line $F=\{f_1,\ldots,f_r\}$ and any color $j$ other than the color of $F$. Let $C_i$ consist of $f_i$ and all vertices outside $F$ whose only color-$j$ neighbor on $F$ is $f_i$. Put $v_i=r-|C_i|$. Then

$$
                            \max_i v_i\ge r/9.
$$

**Corollary.** For each line there is a color $j$ for which between one and eight cells have deficit at least $r/9$. If $t$ is the number of vertices with two color-$j$ neighbors on $F$, this choice satisfies

$$
                         \lceil r/9\rceil+1\le t\le r.
$$

The improvement over the [nine-cell bound](nine.md) comes from counting two kinds of vertices outside a cell together. Vertices with only one label miss very few members of their cell. We use that fact in the same inequality that limits how many vertices with several labels can join the cell.

## 1. The cells of a line

In the graph $G$ of color $j$, the independence number and clique number are both at most $r$. Write $w=r-1$, and let $W(U)$ count the nonedges of $G$ within $U$. For any other color, removing one endpoint of each edge of that color from $U$ leaves at most $r$ vertices. Consequently

$$
                         W(U)\ge w(|U|-r). \tag{1}
$$

The support of $x$ is $I(x)=\{i:f_i\in N_G[x]\}$, using the closed neighborhood. Every point outside $F$ sees all $r-1$ colors distinct from the color of $F$ on its $r$ edges to $F$. Hence each support has size one or two. Vertices with support of size two are called doubles. Those with support $\{i\}$ form $C_i$, including $f_i$. Each $C_i$ is a clique since a nonedge in it would extend $F\setminus\{f_i\}$ to an independent set of size $r+1$. In particular $v_i\ge0$.

The cells and $t$ doubles partition the vertices, so

$$
                           \sum_i v_i=t-1. \tag{2}
$$

Each point outside $F$ can be a double for at most one of the $r-1$ possible choices of $j$. Since there are $r(r-1)+1$ such points, a color minimizing $t$ has $t\le r$. The theorem and (2) give the corollary, since nine deficits of size at least $r/9$ would sum to at least $r$.

For a contradiction to the theorem suppose that $v_i\le v=\lfloor(r-1)/9\rfloor$ for every $i$. Applying (1) to two distinct cells gives

$$
\begin{aligned}
 e(C_i,C_k)&\le (r-v_i)(r-v_k)-w(r-v_i-v_k)\\
           &=r-v_i-v_k+v_i v_k\le g,\qquad
             g=\max\{r,r+v^2-2v\}.
\end{aligned} \tag{3}
$$

The bilinear expression attains its maximum on $[0,v]^2$ at a corner. Put $a_i(x)=|C_i\setminus N_G[x]|$. For a double $x$ supported on $i,k$, the two sets $C_i\setminus N_G[x]$ and $C_k\setminus N_G[x]$ have all edges between them. Otherwise a nonedge, $x$, and $F\setminus\{f_i,f_k\}$ would give an independent set of size $r+1$. Thus

$$
                           a_i(x)a_k(x)\le g. \tag{4}
$$

## 2. Labels

Choose an integer $\tau$ satisfying

$$
  1\le\tau\le r-v,\qquad L=r-v-2(\tau-1)>0,\qquad
                       (r-v-\tau+1)^2>g. \tag{5}
$$

Except at the three special orders $r=19,20,28$, we will also have $L^2>g$. The thresholds and checks appear in Sections 5 and 6.

Give $x$ a label $i$ if $|N_G[x]\cap C_i|\ge\tau$. Let $\Lambda(x)$ be the set of its labels and $U_i$ the set of all vertices with label $i$. Every cell member has its own label. A double must have a label in its support by (4) and (5). If exactly one support index is labeled, then its miss count at that label is at most

$$
                    A=\left\lfloor\frac{g}{r-v-\tau+1}\right\rfloor, \tag{6}
$$

since the miss count at the other support index is at least $r-v-\tau+1$.

Suppose $x,y$ have sole label $i$ and are nonadjacent. Both supports contain $i$. Let $J=(I(x)\cup I(y))\setminus\{i\}$, so $|J|\le2$. In each $C_k$ for $k\in J$, at least $L$ points avoid both closed neighborhoods. When $|J|\le1$, choose one such point from each required cell. When $|J|=2$ and $L^2>g$, (3) allows two such points with no edge between them. These choices, $x,y$, and all $f_h$ with $h\notin J\cup\{i\}$ give an independent set of size $r+1$.

Thus at ordinary orders the vertices with sole label $i$ form a clique. Even at the three special orders, a pair with sole label $i$ is adjacent if one belongs to $C_i$, since then $|J|\le1$.

## 3. Counting all labels

Let $M$ be the set of vertices with at least two labels. For a fixed cell $i$, write

$$
   d=v_i,\qquad h=|C_i\cap M|,\qquad
   s=|(U_i\setminus C_i)\setminus M|,\qquad
   m=|(U_i\setminus C_i)\cap M|.
$$

Let $\eta=0$ at ordinary orders and $\eta=1$ at the special orders. The $s$ outside vertices with sole label $i$ miss at most $h$ cell members each, and have at most $\eta\binom s2$ nonedges among themselves. Therefore

$$
 w(s+m-d)\le W(U_i)
 \le sh+\eta\binom s2+
     \sum_{x\in (U_i\setminus C_i)\cap M}
       \left(a_i(x)+s+\frac{m-1}{2}\right). \tag{7}
$$

For $m>0$ put

$$
                  B_i=s+\frac{m-1}{2}+\frac{\eta}{m}\binom s2 .
$$

Then (7) bounds $w(s+m-d)$ by $sh+\sum_x(a_i(x)+B_i)$. The same inequality holds with an empty sum if $m=0$ at ordinary orders. At special orders we check that $m=0$ implies $s\le d$, so the empty-sum bound holds there too.

Sum this inequality over $i$. The left side is

$$
 w\left(\sum_i |U_i|-r^2\right)
      =w\left(1+\sum_{x\in M}(|\Lambda(x)|-1)\right). \tag{8}
$$

On the right, each $x\in M$ incurs a cost at each of its labels $i$. The cost is the corresponding $s$ if $x\in C_i$, and $a_i(x)+B_i$ otherwise.

Let $S$ bound the values of $s$, and let $X,Y$ bound $B_i,B_i-v_i$ respectively wherever $m>0$. Set $E=r-\tau+Y$. A label outside the vertex's own cell costs at most $E$, since $a_i(x)\le r-v_i-\tau$ at any label. We will check

$$
 S+E\le w,\qquad A+X+E\le w,\qquad
                    \min\{a+X,E\}+b+X\le w \tag{9}
$$

for all integers $a,b$ with $0\le b\le a\le r-\tau$ with $ab\le g$.

The first inequality covers a cell member with its own label and one further label. The second covers a double with one support label and one other label by (6). The third covers a double with both support labels by (4), with $a,b$ its two miss counts in decreasing order. Each further label costs at most $E\le w$. Thus each $x\in M$ costs at most $w(|\Lambda(x)|-1)$, contradicting the extra $w$ in (8).

## 4. A joint bound for the two outside counts

For any $1\le u\le s+m$, apply (1) to $C_i$ together with any $u$ outside vertices of $U_i$. There are at most $u(r-d-\tau)+\binom u2$ nonedges, so

$$
                    u\big(\tau+d-(u+1)/2\big)\le wd. \tag{10}
$$

Now keep all $s$ outside vertices with sole label $i$ and any $k$ of the $m$ others. The former are doubles with at most $A$ misses in $C_i$ by (6). The latter each miss at most $r-d-\tau$ cell members. Applying (1) again gives

$$
             (w-A)s-\eta\binom s2+
             k\big(\tau+d-s-(k+1)/2\big)\le wd. \tag{11}
$$

At ordinary orders $\eta=0$, and $k=0$ gives $s\le wd/(w-A)$ when $A<w$. More importantly, writing $z=k+2s$, the left side of (11) becomes

$$
                  z\big(\tau+d-(z+1)/2\big)
                  +s(r-A-2\tau-2d+z). \tag{12}
$$

Consequently if an integer $z\ge2s$ violates (10) at $u=z$ and the coefficient of $s$ in (12) is nonnegative, then $m+2s<z$. Otherwise $k=z-2s$ is an available choice in (11), which gives a contradiction. This directly bounds $2B_i=m+2s-1$ at ordinary orders whenever $m>0$.

## 5. Orders $r\ge1000$

All decimals are exact. Take $\tau=\lceil0.38r\rceil$. Then $g\le r+v^2<0.0134r^2$ and $L>0.128r$, verifying (5) and $L^2>g$. Also $A/r\le0.0134/(1-1/9-0.38)<0.027$. Hence $w-A\ge0.972r$, and $s\le d/0.972<0.115r$ by (11).

Use $z=2d+\lceil0.18r\rceil$. This is at least $2s$ since $2d(1/0.972-1)<0.18r$. The coefficient of $s$ in (12) is positive, as $1-0.027-2(0.381)+0.18>0$. Finally

$$
 z\big(\tau+d-(z+1)/2\big)
       \ge(2d+0.18r)\,0.289r>rd\ge wd .
$$

The strict inequality holds even at $d=r/9$. By Section 4, $m+2s<z$, so $B_i<d+0.09r$. We may take

$$
                S=0.115r,\qquad X=0.202r,\qquad Y=0.09r.
$$

Thus $E\le0.71r$, and the first two left sides of (9) are at most $0.825r$ and $0.939r$. For $a\le0.25r$, the third is at most $0.5r+2X=0.904r$. Otherwise $b\le g/a<0.054r$, giving at most $E+0.054r+X\le0.966r$. All are at most $w$.

## 6. Orders $13\le r\le999$

The [exact arithmetic checker](audit_eight.py) verifies the following finite bounds for each of these 987 orders. It also checks the rational estimates of Section 5.

At ordinary orders set $\tau=\lfloor(r-v-\lfloor\sqrt g\rfloor+1)/2\rfloor$. At the three special orders use the thresholds in the table below. Check (5), $A<w$, and, at ordinary orders, $L^2>g$. For every integer $0\le d\le v$ find the first integer $1\le z\le r$ violating (10) at $u=z$. Such an integer always exists in the calculation.

At ordinary orders set $S_d=\lfloor wd/(w-A)\rfloor$. Check that $2S_d\le z$ and $r-A-2\tau-2d+z\ge0$. By Section 4 one may use $X_d=(z-2)/2$ to bound $B_i$ when $v_i=d$ and $m>0$.

At the special orders (10) gives $s+m<z$. Enumerate all nonnegative integer pairs with $s+m<z$ satisfying (11) for $k=m$, $\eta=1$. Use their maximum $s$ for $S_d$, and check $s\le d$ whenever $m=0$. For $m>0$ bound $B_i$ by rounding its value up to the nearest multiple of $1/2$. Use the maximum of these bounds and zero for $X_d$.

Set $S=\max_d S_d$, $X=\max_d X_d$, $Y=\max_d(X_d-d)$. The special orders give the following values.


$$
 \begin{array}{c|c|c|c|c|c}
 r & \tau & A & S & X & Y \\ \hline
 19 & 8 & 1 & 2 & 2 & 0 \\
 20 & 8 & 1 & 2 & 2 & 0 \\
 28 & 11 & 2 & 3 & 4 & 1
 \end{array}
$$

Finally check (9). For its third inequality take each integer $0\le a\le r-\tau$ and the largest admissible $b$, namely zero at $a=0$ and $\min\{a,\lfloor g/a\rfloor\}$ otherwise. All checks pass, completing the proof. $\square$

## Sources and status

This note concerns the [Erdős and Gyárfás conjecture](https://doi.org/10.1016/S0012-365X(98)00323-9). The approach draws on the line and row arguments in [Robert Sneiderman and OpenAI GPT-6.2 Astra's project](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff). This AI-generated draft has not been externally peer-reviewed or formally verified. It imposes a necessary condition on a counterexample. The remaining configurations are unresolved here.
