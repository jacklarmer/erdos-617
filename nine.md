# At most nine cells with large deficits

[Typeset PDF](nine.pdf) · [LaTeX source](nine.tex) · [Project overview](README.md)

**Candidate partial result for [Erdős #617](https://www.erdosproblems.com/617).** An $r$-coloring of $K_{r^2+1}$ is balanced if every $r+1$ vertices see every color. A line is a monochromatic clique of order $r$. The argument at the start of [Section 1 of the cutoff paper](cutoff9.md) gives a line in a least-used color for $r\ge13$. The line argument itself uses only $r\ge6$.

**Theorem.** Suppose $r\ge13$ and the coloring is balanced. Fix any line $F=\{f_1,\ldots,f_r\}$ and any color $j$ other than the color of $F$. Let $C_i$ consist of $f_i$ and all vertices outside $F$ whose unique color-$j$ neighbor on $F$ is $f_i$. Put $v_i=r-|C_i|$. Then

$$
                      \max_i v_i\ge r/10.
$$

**Corollary.** For each line there is a choice of $j$ for which between one and nine cells have deficit at least $r/10$. For this choice the number $t$ of vertices outside $F$ with two color-$j$ neighbors on $F$ satisfies

$$
                    \lceil r/10\rceil+1\le t\le r.
$$

## 1. Cells and edges between them

Work in the graph $G$ of color $j$. Both its independence number and clique number are at most $r$. Let $w=r-1$ and let $W(U)$ count the nonedges of $G$ within $U$. In each other color, removing one endpoint of each edge inside $U$ leaves at most $r$ vertices. Summing the resulting lower bounds on edge counts gives

$$
                        W(U)\ge w(|U|-r). \tag{1}
$$

Define the support of $x$ by $I(x)=\{i:f_i\in N_G[x]\}$, using closed neighborhoods. Thus $I(f_i)=\{i\}$. Every vertex outside $F$ sees every color other than the color of $F$ on its $r$ edges to $F$. Hence every support has size one or two. Call a vertex with support of size two a double.

Each cell $C_i$ is a clique, as a nonedge in it would extend $F\setminus\{f_i\}$ to an independent set of size $r+1$. In particular $v_i\ge0$. The cells and the $t$ doubles partition the vertex set, so

$$
                           \sum_i v_i=t-1. \tag{2}
$$

Each vertex outside $F$ can be a double for at most one of the $r-1$ possible choices of $j$. Since there are $r(r-1)+1$ such vertices, a color minimizing $t$ has $t\le r$. The theorem and (2) then give the corollary, since ten deficits of size at least $r/10$ would sum to at least $r$.

For the proof of the theorem, suppose all $v_i\le v=\lfloor(r-1)/10\rfloor$. Applying (1) to two cells gives, for $i\ne k$,

$$
\begin{aligned}
 e(C_i,C_k)&\le (r-v_i)(r-v_k)-w(r-v_i-v_k)\\
           &=r-v_i-v_k+v_i v_k\\
           &\le g,\qquad g=\max\{r,r+v^2-2v\}.
\end{aligned} \tag{3}
$$

The maximum of the bilinear expression on $[0,v]^2$ occurs at a corner. If $x$ is a double supported on $i,k$, every point of $C_i\setminus N_G[x]$ is adjacent to every point of $C_k\setminus N_G[x]$. Otherwise the two ends of a nonedge, $x$, and $F\setminus\{f_i,f_k\}$ would be independent. Thus for $a_i(x)=|C_i\setminus N_G[x]|$,

$$
                           a_i(x)a_k(x)\le g. \tag{4}
$$

## 2. Labels and nonedges

Choose an integer threshold $\tau$ satisfying

$$
 1\le\tau\le r-v,\qquad L=r-v-2(\tau-1)>0,\qquad L^2>g. \tag{5}
$$

Sections 4 and 5 give the threshold and verify the needed estimates. Give $x$ a label $i$ whenever $p_i(x)=|N_G[x]\cap C_i|\ge\tau$. Denote its set of labels by $\Lambda(x)$, and let $U_i$ consist of all vertices with label $i$. Cell members have their own label. A double must have at least one label in its support by (4), since otherwise both miss counts would be at least $L$.

**Vertices with sole label $i$ form a clique.** Suppose two of them, $x,y$, were nonadjacent. Both supports contain $i$. Put $J=(I(x)\cup I(y))\setminus\{i\}$, so $|J|\le2$. In each $C_k$ for $k\in J$ at least $L$ points avoid both closed neighborhoods. Choose one such point per cell with no edge between the choices. This is possible when $|J|=2$ by (3) and (5), and immediate for $|J|\le1$. These choices, $x,y$, and all $f_h$ with $h\notin J\cup\{i\}$ form an independent set of size $r+1$, a contradiction.

Let $M$ be the set of vertices with at least two labels. For each $i$ write

$$
 \begin{aligned}
 b_i&=|U_i\setminus C_i|,& s_i&=|(U_i\setminus C_i)\setminus M|,\\
 h_i&=|C_i\cap M|,& B_i&=(b_i+s_i-1)/2.
 \end{aligned}
$$

The $s_i$ vertices outside $C_i$ with sole label $i$ miss at most $h_i$ members of $C_i$ each. The other $b_i-s_i$ outside vertices with label $i$ miss $a_i(x)$ cell members each. Among the $b_i$ outside vertices there are at most $(b_i-s_i)s_i+\binom{b_i-s_i}{2}=(b_i-s_i)B_i$ nonedges. Consequently

$$
 W(U_i)\le s_i h_i+
       \sum_{x\in M\cap(U_i\setminus C_i)}\big(a_i(x)+B_i\big). \tag{6}
$$

On summing over $i$, each $x\in M$ incurs a cost for each of its labels. The cost at $i$ is $s_i$ if $x\in C_i$, and $a_i(x)+B_i$ otherwise. We will show that these costs total at most $w(|\Lambda(x)|-1)$ for each $x\in M$. This is impossible by (1), since

$$
 \sum_i W(U_i)\ge w\left(\sum_i |U_i|-r^2\right)
       =w\left(1+\sum_{x\in M}(|\Lambda(x)|-1)\right). \tag{7}
$$

## 3. Bounds on the cost of a vertex

If exactly one index in the support of a double is labeled, then the double misses at least $r-v-\tau+1$ points at the other support index. By (4) its miss count at the labeled support index is at most

$$
                         A=\left\lfloor\frac{g}{r-v-\tau+1}\right\rfloor. \tag{8}
$$

In particular this applies to all $s_i$ outside vertices with sole label $i$, which form a clique. Apply (1) to these vertices together with $C_i$ to get

$$
                         (w-A)s_i\le wv_i. \tag{9}
$$

For every $1\le b\le b_i$, apply (1) to $C_i$ together with any $b$ vertices of $U_i\setminus C_i$. The number of nonedges is at most $b(r-v_i-\tau)+\binom b2$, giving

$$
                    b\big(\tau+v_i-(b+1)/2\big)\le wv_i. \tag{10}
$$

Take $S,X,Y$ to be upper bounds on the respective maxima of $s_i,B_i,B_i-v_i$. Put $E=r-\tau+Y$. Each label $i$ of $x$ with $x\notin C_i$ costs at most $E$, since $a_i(x)=r-v_i-p_i(x)\le r-v_i-\tau$.

* A cell member in $M$ pays at most $S+E$ for its own label and one further label.
* A double in $M$ with exactly one support index labeled pays at most $A+X+E$ for that label and one further label.
* A double with both support indices labeled has two miss counts $a\ge b$. The cost of those labels is at most $\min\{a+X,E\}+b+X$, with $0\le a\le r-\tau$, $0\le b\le a$ and $ab\le g$.

It suffices to prove

$$
 S+E\le w,\qquad A+X+E\le w,\qquad
                 \min\{a+X,E\}+b+X\le w \tag{11}
$$

for all the indicated $a,b$. Each further label costs at most $E\le w$ by the first bound and $S\ge0$. This yields the desired bound for every $x\in M$, contradicting (7).

## 4. Verification for $r\ge1000$

All decimals are exact. Set $\tau=\lceil0.385r\rceil$. Then $1/r\le0.001$, $v/r\le0.1$, $g\le r+v^2\le0.011r^2$, and $L\ge0.13r$. These imply (5). Equation (8) gives $A/r\le0.011/0.515<0.022$. Thus (9) yields $s_i\le v_i/0.977\le0.103r$.

If $b_i\ge\lceil0.31r\rceil$, substitute this ceiling for $b$ in (10). With $d=v_i/r$, the left side divided by $r^2$ is at least $0.31(0.385+d-0.156)>d$. The strict inequality holds even at $d=0.1$. Thus $b_i<0.31r$, and (10) applied at $b_i$ when positive gives

$$
                        b_i/r\le \frac{d}{0.2295+d}.
$$

We may take $S=0.103r$, $X=0.21r$, $Y=0.11r$. Indeed

$$
     \frac{B_i-v_i}{r}
       \le\frac12\left(\frac{d}{0.2295+d}+\frac{d}{0.977}-2d\right)<0.11 .
$$

The expression is increasing on $[0,0.1]$, since its derivative is decreasing and still positive at $0.1$. The bound follows at that endpoint.

Now $E\le0.725r$. The first two left sides of (11) are at most $0.828r$ and $0.957r$, respectively. If $a\le0.25r$, the third is at most $0.5r+2X=0.92r$. Otherwise $b\le g/a\le0.044r$, giving at most $E+0.044r+X\le0.979r$. Each bound is at most $w$.

## 5. Verification for $13\le r\le999$

The [exact arithmetic checker](audit_nine.py) verifies (5) and (11) for each of these 987 orders. It tries $\tau=\lceil77r/200\rceil$ first and decreases it by one only if needed. The finite calculation is as follows.

Compute $v,w,g,L,A$ as above and check (5) and $A<w$. For each integer $0\le d\le v$, find the first $1\le b\le r$ violating (10) with $v_i=d$, and let $\beta_d=b-1$. Reject the threshold if there is no such $b$. As (10) holds for every subset size up to $b_i$, this gives $b_i\le\beta_{v_i}$. Put

$$
          \sigma_d=\lfloor wd/(w-A)\rfloor,\qquad
          \xi_d=(\beta_d+\sigma_d-1)/2 .
$$

Use $S=\max_d\sigma_d$, $X=\max_d\xi_d$, $Y=\max_d(\xi_d-d)$. Check all three inequalities in (11). In the third, for each integer $0\le a\le r-\tau$, use $b=0$ if $a=0$, and otherwise $b=\min\{a,\lfloor g/a\rfloor\}$. These are the largest admissible values of $b$. At least one of the two thresholds passes for each order, completing the proof. $\square$

## Sources and status

This note concerns the [Erdős and Gyárfás conjecture](https://doi.org/10.1016/S0012-365X(98)00323-9). The approach draws on the line and row arguments in [Robert Sneiderman and OpenAI GPT-6.2 Astra's project](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff). This AI-generated draft has not been externally peer-reviewed or formally verified. It imposes a necessary condition on a counterexample. The remaining configurations are unresolved here.
