# Choosing a color with at most seven large deficits

[Typeset PDF](seven.pdf) · [LaTeX source](seven.tex) · [Project overview](README.md)

**Candidate structural result for [Erdős problem 617](https://www.erdosproblems.com/617).** Suppose $r\ge13$ and the edges of $K_{r^2+1}$ are colored with $r$ colors so that every set of $r+1$ vertices sees every color. Fix a monochromatic clique $F=\{f_1,\ldots,f_r\}$. Such a clique exists by the first argument in [the cutoff paper](cutoff8.md), which needs only $r\ge6$ for this step.

Choose a color different from the color of $F$ and work in its graph $G$. Each point outside $F$ sees every alternative color among its $r$ edges to $F$. Thus each support $I(x)=\{i:f_i\in N_G[x]\}$ has size one or two, using the closed neighborhood. Call the points with two support indices doubles and write $t$ for their number. Define the cells $C_i=\{x:I(x)=\{i\}\}$ and deficits $d_i=r-|C_i|$.

**Theorem.** If $t\le r$, then $\max_i d_i\ge r/8$. In particular one can choose a color with between one and seven deficits of size at least $r/8$.

Indeed, summing $t$ over the $r-1$ alternative colors gives at most $r(r-1)+1$, so a minimizing color has $t\le r$. Each $C_i$ is a clique, since two nonadjacent members would extend $F\setminus\{f_i\}$ to an independent set of size $r+1$. Every clique has size at most $r$, so the deficits are nonnegative. Counting vertices gives $\sum_i d_i=t-1$. This proves the last assertion from the first.

We adapt the [eight-cell argument](eight.md). Here the hypothesis on $t$ allows us to control nonedges between doubles even when neither point has a second label. The key is to add a small selection of such points to the counts at other cells.

## 1. Labels and nonedges

Suppose $t\le r$ and all $d_i\le v=\lfloor(r-1)/8\rfloor$. Put $w=r-1$, and write $W(U)$ for the number of nonedges of $G$ in $U$. Each other color contributes at least $|U|-r$ edges there, since removing one endpoint of every edge in that color leaves at most $r$ vertices. Applying this also to two cells gives

$$
 W(U)\ge w(|U|-r),\qquad
 e(C_i,C_j)\le r-d_i-d_j+d_i d_j\le g=\max\{r,r+v^2-2v\}
 \quad(i\ne j). \tag{1}
$$

The last maximum follows by checking the corners of $[0,v]^2$.

Put $p_i(x)=|C_i\cap N_G[x]|$, $a_i(x)=r-d_i-p_i(x)$. If $I(x)=\{i,j\}$, then the two sets of points missed by $x$ in $C_i,C_j$ are completely joined. Otherwise a nonedge, $x$ and the other $r-2$ pivots would give an independent set of size $r+1$. Thus $a_i(x)a_j(x)\le g$.

Use a positive integer threshold $\tau$, and put

$$
 R=r-v-\tau,\qquad L=r-v-2(\tau-1),\qquad A=\lfloor g/(R+1)\rfloor.
$$

We will have $R>0,\ R^2\ge g,\ L>0$. Give $x$ the label $i$ whenever $p_i(x)\ge\tau$. Each cell member has its own label. Every double has at least one label in its support, and if it has exactly one in its support then it misses at most $A$ points at that label.

Call a point with a single label a sole point. Suppose sole points $x,y$ with label $i$ are nonadjacent. Both supports contain $i$. In every cell indexed by $J=(I(x)\cup I(y))\setminus\{i\}$, at least $L$ points avoid $N_G[x]\cup N_G[y]$. If $|J|\le1$, those choices, $x,y$ and the pivots outside $J\cup\{i\}$ give an independent set of size $r+1$. Thus $J=\{j,k\}$ has size two, and both points are doubles. The two available sets must be completely joined by the same extension. Their sizes $u_1,u_2$ satisfy $u_1u_2\le g$. If $L^2>g$ such a pair is impossible. Otherwise $(u_1-L)(u_2-L)\ge0$ gives $u_1+u_2\le L+\lfloor g/L\rfloor$. Consequently

$$
 p_j(x)+p_k(x)+p_j(y)+p_k(y)\ge C,\qquad
 C=2(r-v)-L-\lfloor g/L\rfloor. \tag{2}
$$

We may take $C=2(r-v)$ in the vacuous case.

## 2. A bound at one cell

Fix $i$. Write $d=d_i$, and let $U_i$ consist of all points with label $i$. There are $s$ sole points and $m$ points with several labels outside $C_i$ in $U_i$. Put $h=s+m-d$. For $1\le b\le s+m$, use (1) with the cell and any $b$ outside points of $U_i$. Each misses at most $r-d-\tau$ points in the cell. When using the whole list, each of the $s$ sole points misses at most $A$ there. Counting at most $\binom{s+m}2$ nonedges among the outside points gives

$$
 \begin{aligned}
 b(\tau+d-(b+1)/2)&\le wd,\\
 F_d(h,m)&\le0,\\
 F_d(h,m)&=(r-A-1/2)(h+d)-(h+d)^2/2\\
 &\qquad-m(r-A-\tau-d)-wd.
 \end{aligned} \tag{3}
$$

We use bounds $s\le S,\ 0\le m\le M,\ h\le H+qm$, where $q\ge1/2$. Choose parameters $0<c\le1,\lambda,Y$ as specified below. For a sole double $x$ with sole label different from $i$, give it a credit $c(p_i(x)-\lambda)_+$ at $i$, where $u_+=\max(u,0)$. Let $T_i$ be the sum of these credits.

Write $n_i$ for the number of members of $C_i$ with several labels, $D_i$ for the number of nonedges among the $s$ outside sole points, and $B_i$ for the $m$ outside points in $U_i$ with several labels. We will establish

$$
 wh\le s n_i+D_i+\sum_{x\in B_i}(a_i(x)+d+Y)-T_i . \tag{4}
$$

Indeed every outside sole point can miss only cell members with several labels, by Section 1. Before adding any further points, the upper bound on $W(U_i)$ is

$$
 s n_i+D_i+\sum_{x\in B_i}\left(a_i(x)+s+\frac{m-1}{2}\right).
$$

Independently include each point earning a positive credit at $i$ with probability $c$ in a set $P$. Its points are doubles outside $U_i$. Write $z=\mathbb E|P|\le cr$, using $t\le r$. Then $\mathbb E\binom{|P|}2=z(z-c)/2$. The expected number of missing pairs from $P$ to $U_i$ is at most $z(r-d-\lambda+s+m)-T_i$. Apply (1) to $U_i\cup P$, whose lower bound in expectation is $w(h+z)$. Substitution shows (4) holds provided

$$
 m(Y+1/2-h+m/2)+z(\lambda-1+c/2-h-z/2)\ge0 . \tag{5}
$$

We can replace $h$ here by $H+qm$. Since $q\ge1/2$, the resulting expression is concave in each variable separately. Thus it suffices to check the four corners with $m=0,M$ and $z=0,cr$. When $M$ is nonintegral we may use $\lfloor M\rfloor$ in place of $M$ for this check.

## 3. Summing the bounds

The remaining numerical conditions are

$$
 \begin{aligned}
 c(C-4\lambda)&\ge S-1,\qquad S\ge1,\\
 S+E&\le w,\qquad E+X+\max(A,g/R)\le w,\\
 E&=r-\tau+Y,\qquad X=v+Y .
 \end{aligned} \tag{6}
$$

By (2) and (6), the sum of the credits of the two endpoints of any nonedge counted in any $D_i$, over all cells, is at least $S-1$. Each sole double occurs in at most $S-1$ such nonedges since it has only one label. Summing over all these nonedges gives $\sum_i D_i\le\sum_i T_i$. For $S=1$ this holds because every $D_i=0$.

Now sum (4). The left side is $w(1+\sum_{x\in B}(|\Lambda(x)|-1))$, where $B$ is the set of all points with multiple labels and $\Lambda(x)$ is the label set of $x$. This follows by counting incidences of labels with all $r^2+1$ vertices. On the right we can discard the total of $D_i-T_i$. Each $x\in B$ costs at most $S$ at its own cell if it has one, and at most $E$ at any outside label. For a double with exactly one support label the cost at that label is at most $A+X$. Thus in either of these cases (6) bounds the cost of two labels by $w$.

If a double has both support labels, order its two miss counts so that $a\ge b$. We have $ab\le g$, and the sum of the costs is at most

$$
 \min(a+X,E)+b+X=\min(a,R)+b+2X\le E+X+g/R\le w .
$$

Indeed $R\ge\sqrt g$. For $a\le\sqrt g$ use $a+b\le2\sqrt g\le R+g/R$, for $\sqrt g\le a\le R$ use convexity of $a+g/a$, and for $a>R$ use $b\le g/R$. Each further label costs at most $E\le w$. We have bounded the total on the right by $w\sum_{x\in B}(|\Lambda(x)|-1)$, a contradiction.

## 4. Parameters for $r\ge5000$

Choose

$$
 \tau=\lceil0.413r\rceil,\quad S=0.14r,\quad M=0.34r,\quad
 H=0.015r,\quad q=10/17,\quad
 c=0.145,\quad\lambda=0.100r,\quad Y=0.126r .
$$

Then $g\le0.015825r^2,\ R\ge0.4618r,\ L>0.049r$, and $\max(A,g/R)<0.035r$. Clearly $A\ge1$. We have $E\le0.713r,\ X\le0.251r$. In the nonvacuous case $L\le\sqrt g$, so the decreasing function $u+g/u$ on $(0,\sqrt g]$ gives

$$
 C/r\ge1.75-0.049-0.015825/0.049.
$$

This bound also holds in the vacuous case. Substitution gives $c(C-4\lambda)>0.141r$, $S+E\le0.853r$ and $E+X+\max(A,g/R)<0.999r$, proving (6).

For $b=\lceil0.34r\rceil$, the first inequality of (3) fails. It suffices to test $d=r/8$, since $b<w$. There the left side is at least $0.34(0.413+0.125-0.1702)r^2>0.125r^2$. Hence $s+m\le M$.

For fixed actual $h,m$, the derivative of $F_d(h,m)$ with respect to $d$ equals $1/2-A-(h+d-m)$. It stays negative as $d$ increases from its actual value to $r/8$, since $h+d-m$ starts at $s$. Thus $F_{r/8}(h,m)\le0$. This function increases with $h$ throughout the range up to both the actual $h$ and $H+qm$, since $h+r/8$ there is at most $0.465r<r-A-1/2$.

On the line $h=H+qm$, the function $F_{r/8}$ is concave in $m$. At $m=0$ we have $h+r/8=0.14r$ and the value divided by $r^2$ is at least $0.14(1-0.035-0.0001-0.07)-0.125>0$. At $m=M$, we have $h+r/8=M$, so positivity follows from the same estimate as for $b$ above. Therefore $h\le H+qm$ and $s\le H+r/8=S$.

At $z=0$ the expression in (5) with $h=H+qm$ is nonnegative because $Y-H-(q-1/2)M>0$. At $z=cr$ and $m=0,M$, its respective lower bounds divided by $r^2$ are

$$
 \begin{aligned}
 &0.145(0.100-0.0002-0.015-0.0725)>0,\\
 &0.34(0.126+0.125-0.17)+0.145(0.100-0.0002+0.125-0.34-0.0725)>0 .
 \end{aligned}
$$

This completes the uniform calculation.

## 5. Parameters for $13\le r<5000$

The [arithmetic checker](audit_seven.py) checks all 4,987 orders using integers and rational numbers. For $\tau$ use the integer nearest $0.413r$, rounding ties up, and increase this by one at $r=18,25,73,81$. Check the requirements on $R,L,\tau$ in Section 1 and $1\le A<w$. Take $M,S_0$ to be the smaller roots of the respective equations

$$
 M(\tau+v-(M+1)/2)=wv,\qquad
 S_0(w-A-(S_0-1)/2)=wv ,
$$

each rounded up to a multiple of $10^{-4}$. Put $H=S_0-v,\ q=\max(1/2,1-S_0/M)$, $S=\lfloor S_0\rfloor$.

Check that $b=\lfloor M\rfloor+1\le w$ violates the first inequality in (3) at $d=v$, hence also at any $d\le v$. Thus $s+m\le M$. As in Section 4, $F_v(h,m)\le0$. Check that $\max(M+v,S_0+qM)<r-A-1/2$, and that $F_v(H+qm,m)\ge0$ at $m=0,M$. The same monotonicity and concavity argument yields $h\le H+qm$ and $s\le S$, using integrality and $q\le1$.

Finally set

$$
 Y=\min\{\tau-1-S,(\tau-1-v-\max(A,g/R))/2\},\qquad
 \lambda=\tfrac14(C-(S-1)/c).
$$

Use $c=0.14$ except at $r=17,73,105$, where we use $0.09,0.16,0.13$, respectively. The checker verifies (5) at the four corners using $\lfloor M\rfloor$ and verifies (6). This completes the proof. $\square$

## Sources and status

This note concerns the [Erdős and Gyárfás conjecture](https://doi.org/10.1016/S0012-365X(98)00323-9) and draws on the line and cell approach of [Robert Sneiderman and OpenAI GPT-6.2 Astra](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff). The extra sampling step in Section 2 uses the restriction on the number of doubles. This AI-generated argument has not been externally peer-reviewed or formally verified. It gives a necessary condition on a counterexample and leaves the full conjecture unresolved.
