# A cutoff of $10^9$ for Erdős problem 617

[Typeset PDF](cutoff9.pdf) · [LaTeX source](cutoff9.tex) · [Project overview](README.md)

**Candidate partial result.** This AI-generated research draft addresses the [Erdős–Gyárfás balanced-coloring conjecture](https://www.erdosproblems.com/617). It has not been externally peer-reviewed or formally verified.

**Theorem.** If $r\ge10^9$ is an integer, then in every coloring of the edges of $K_{r^2+1}$ with $r$ colors, some $r+1$ vertices miss a color.

Call a coloring balanced if every $r+1$ vertices see every color. Assume there is such a coloring. We work with induced subgraphs of a single color at a time. Independent sets have size at most $r$, and so do cliques. Write $N[x]$ for a closed neighborhood and $N[F]=\bigcup_{x\in F}N[x]$. If $W_0(U)$ counts missing edges of the chosen color on $U$, then

$$
 W_0(U)\ge(r-1)(|U|-r). \tag{1}
$$

Indeed removing an endpoint of every edge of any one other color leaves at most $r$ points.

The first step produces a monochromatic clique of order $r$. Viewed in a different color, its points are independent and each point outside the clique touches just one or two of them. This makes it possible to change only a few representatives when extending a random independent set. The resulting estimates will produce $r$ large disjoint cliques. Counting how often their members can have several labels then gives the contradiction.

## 1. Finding a line and choosing the color

We first prove existence of a line, meaning a monochromatic clique of size $r$. In any color graph with no line, every induced subgraph $J$ satisfies

$$
 P(J):=(3r-2)|J|-2e(J)\le 2r(r-1)\alpha(J).
$$

Use induction from the empty graph. Deleting a set $S$ containing $j$ independent points with no neighbors left lowers the independence bound by $j$. The cost $P(J)-P(J-S)$ is

$$
 \sum_{x\in S}(3r-2-\deg_J(x))-e(S,J-S).
$$

Choose a minimum-degree vertex $v$ of degree $d$ and try $S=N_J[v]$. Set $u=d-r+2$, $E=\sum_{x\in S}(\deg_J(x)-d)$, $W_0=W_0(S)$. The number of edges leaving $S$ equals $E+2W_0$, by counting the missing neighbors of its members. Thus the cost is

$$
 2r(r-1)+u(r-u+1)-2(E+W_0).
$$

If $u\le0$ the induction works. For $u\ge2$, (1) gives $W_0\ge(r-1)(u-1)$, enough since $2(r-1)(u-1)-u(r-u+1)=(u-2)(r+u-1)$. For $u=1$, only $E+W_0<r/2$ remains. Take two nonadjacent points $y,z$ in the $r$-set $S$, possible by the absence of a line. Together they have at most $E+W_0+1\le r-2$ edges leaving $S$, since their mutual nonedge is counted twice in their total missing-neighbor count. Delete $N_J[y]\cup N_J[z]$ instead. It has size at most $2r-2$, and minimum degree in $J$ is $r-1$, so the cost is at most $(2r-2)(2r-1)\le4r(r-1)$. This proves the induction with $j=2$ in this case.

In a least-used color, $2e\le r(r^2+1)$, hence $P\ge2(r-1)(r^2+1)>2r(r-1)r$. This proves existence of a line $B=\{f_1,\ldots,f_r\}$.

Every point outside $B$ sees all $r-1$ other colors on its $r$ edges to $B$. At most one of those colors occurs twice. Choose a color other than the line color minimizing the number $t$ of points seeing it twice. Then $t\le\lfloor(r^2-r+1)/(r-1)\rfloor=r$. From now on use the graph $G$ of this color.

The support of $x$ consists of the indices $i$ with $f_i\in N[x]$. Its size is one or two. Write $C_i$ for all points of support $\{i\}$, including the pivot $f_i$. Two nonadjacent points of $C_i$ would extend $B\setminus\{f_i\}$ to an independent set of size $r+1$. Thus each $C_i$ is a clique. Call the $t$ points of support size two doubles.

### Normalization and light rows

Let $\rho=1/r$, $\mu(U)=|U|/r$, $W(U)=W_0(U)/r^2$, and $e_*(U,V)=e(U,V)/r^2$ for disjoint sets. Put $q_i=\mu(C_i)$, $a_i=1-q_i$. Counting vertices gives $\sum a_i=(t-1)\rho<1$. By (1), applied to the union of two rows, and then to a row with an arbitrary disjoint set $P$ of normalized size $p$,

$$
 \begin{aligned}
 e_*(C_i,C_j)&\le a_i a_j+\rho(1-a_i-a_j)\le a_i a_j+\rho\quad(i\ne j),\\
 e_*(C_i,P)+a_i p&\le (1-\rho)a_i+p(p+\rho)/2 .
 \end{aligned} \tag{2}
$$

Indeed $W(C_i\cup P)\le q_i p-e_*(C_i,P)+p(p-\rho)/2$. This second estimate works for any clique.

Initially mark as heavy the indices with $a_i>0.001$, or one arbitrary index if none qualify. As long as some unmarked index belongs to more than $r/30$ doubles with a marked index, mark it too. Each such step charges distinct doubles since both endpoints are then marked. There are fewer than 1000 initial marks and at most 29 additions. Thus the final number $k$ of heavy indices satisfies $1\le k\le1030$. Call the other indices and their rows light. Unqualified sums indexed by $i$ below refer to light indices until the final count.

A double with two light support indices $i,j$ has more than $0.84r$ neighbors in at least one of $C_i,C_j$. Otherwise each row has at least $0.159r$ nonneighbors of the double. All edges between the two sets would have to be present, since a nonedge would extend the double and the untouched pivots to $r+1$ independent points. This contradicts (2).

## 2. Two selection estimates

For any set $U$ define

$$
 D_U(y)=|N[y]\cap U|/r,\qquad
 \Phi(U)=2\mu(U)-\rho\sum_{y\in U}D_U(y).
$$

With $\epsilon=0.00113$, whenever $\mu(U)=l+d$, $l$ a nonnegative integer at most $1060$ and $|d|\le1$,

$$
 \Phi(U)\ge l+d+|d|-d^2-\epsilon . \tag{3}
$$

For each of the $r-1$ other colors, Turán's theorem on its complement gives at least $r\binom l2+rd(l-\mathbf{1}_{d<0})$ edges. Subtract these from the complete graph. This gives (3) since the error is at most $(1061)^2/r<\epsilon$.

### Independent choices from lists

Suppose disjoint lists each have at least $L>0$ points and at most $L^2/4$ edges join any one list to all others combined. There is an independent choice of one point per list. We call such a choice an independent transversal. Under the uniform distribution on such choices each specified pair from different lists has probability at most $4/L^2$.

Indeed write $T(S)$ for the number of choices through the lists in $S$, with $T(\varnothing)=1$. By induction, $T(S)\ge(L/2)T(S\setminus\{i\})$ for each $i\in S$. Before enforcing edges at $i$ there are at least $LT(S\setminus\{i\})$ choices, and an edge from $i$ to $j$ disallows at most $T(S\setminus\{i,j\})\le(2/L)T(S\setminus\{i\})$ by induction. This proves the ratio, which applied twice gives the pair bound.

### Random priorities

For every $U$ there is a random independent set $I\subseteq U$ with

$$
 \mathbb E|I|\ge\Phi(U),\qquad
 \Pr(x\in I)\le2\rho,\qquad
 \Pr(x,y\in I)\le4\rho^2\quad(x\ne y). \tag{4}
$$

Give all points independent exponential clocks of rate $\rho$. For $x$ with $D=D_U(x)<2$ put $b_x=1/(2-D)$. Include $x$ when it wins the race against its neighbors in $U$ and one private independent clock of rate $b_x-D=(1-D)^2/(2-D)$, omitting that clock for zero rate. Points with $D\ge2$ are never chosen but keep their clocks. Adjacent points cannot both win. The inclusion probability is $\rho\max(2-D,0)$, proving the first two bounds.

For nonadjacent eligible $x,y$, let $h$ be the total rate of clocks shared by the two races. For both to win, the first clock in their union must be $x$ or $y$. By the memoryless property, after $x$ rings first, $y$ still wins with probability $\rho/b_y$, and conversely. With $u=\min(D_U(x),D_U(y))$, we have $h\le u$ and both $b_x,b_y\ge1/(2-u)$. Hence

$$
 \Pr(x,y\in I)
 =\frac{\rho^2(1/b_x+1/b_y)}{b_x+b_y-h}
 \le\rho^2\frac{(2-u)^2}{1-u(2-u)/2}\le4\rho^2 .
$$

The last step follows from $4(1-u(2-u)/2)-(2-u)^2=u^2$.

## 3. Measuring what remains after assigning the light rows

Put $c_i(x)=|N[x]\cap C_i|/r$ for each light index. Give every member of a light row its own row as primary. Give every other point with some $c_i(x)\ge0.84$ one such primary $i$. Let $P_i$ consist of points with primary $i$ outside $C_i$. Write

$$
 p_i=\mu(P_i),\quad A=\sum_i a_i,\quad P=\sum_i p_i,\quad
 Y=V(G)\setminus\bigcup_i(C_i\cup P_i),\qquad
 \mu(Y)=k+d,\quad d=A+\rho-P .
$$

Every member of $Y$ has at most one light index in its support, by the double observation in Section 1. Put

$$
 m_i=\rho|\{y\in Y:i\text{ is in the support of }y\}|,\qquad
 g_i(U)=e_*(C_i,U)\quad(U\subseteq Y),\qquad g_i=g_i(Y).
$$

Thus $m_i\le1/30$ by the marking rule, since every such member of $Y$ is a double with one heavy index. Also $\sum_i m_i\le1$.

For points outside $C_i$ with $c_i\ge0.84$, (2) bounds their normalized number by $0.0012$. Otherwise test a subset of normalized size $p\in[0.0012,0.0012+\rho]$ and use $0.84p\le0.001+p(p+\rho)/2$. Thus $p_i<0.0012$, and (2) gives $0.839p_i\le a_i$. In particular $P\le A/0.839<1.2$ and $d>-0.20$. The same subset test with threshold $0.055$ gives a bound of $0.024$ per row for the normalized number of outside points having $c_i\ge0.055$.

### The cost of changing pivots

Here is the extension estimate used throughout the proof. Fix an independent set $F$, take $U\subseteq Y\setminus N[F]$, and draw $I$ by (4). We want to extend $F\cup I$ through all light rows, possibly exempting one row in advance. Let $b\in\{0,1\}$ count the exemptions. Specify a set $S$ of at most $s$ required rows including all required light indices in the supports of $F$. Fix $u,v>0$. In each row $C_i$ of $S$ suppose there are at least $ur$ choices in $C_i$ outside $N[F]$. For any other required row $i$ and any $y\in U$ with support containing $i$, suppose there are at least $vr$ choices in $C_i$ outside $N[F\cup\{y\}]$. Then

$$
 \begin{aligned}
 \Phi(U)&\le k+b-|F|+\frac{2}{u}\sum_{i\in S}g_i(U)
        +\frac{4}{v}\sum_i m_i g_i(U)\\
 &\quad+\frac{0.000001001}{2}\left(\frac{s}{u}+\frac2v\right)^2 .
 \end{aligned} \tag{5}
$$

The terms involving $S$ vanish when $s=0$.

To prove this, use the pivot in each required row outside $S$ whose index is absent from the supports of $I$. These pivots avoid all prescribed points and have no edges to any other light rows. For each remaining row outside $S$, designate one witness $y\in I$ with that index in its support. Conditional on $I$, choose points independently and uniformly from the lists described above, ignoring the other members of $I$ for now.

In a row of $S$, the probability the choice hits the closed neighborhood of $I$ is bounded in expectation by $2g_i(U)/u$ using (4). Elsewhere such a conflict requires a witness $y$ and another point $z\in I$. Summing $c_i(z)/v$ over all such ordered pairs, even those with undesignated witnesses, gives the second error term in (5) by (4). To count conflicts between two chosen rows, the normalized edge bound is $0.000001001$ by (2). Outside $S$ the probability that a row needs a witness is at most $2m_i$, and for two distinct such rows it is at most $4m_i m_j$, since the witnesses must be distinct. Summing over unordered pairs with the appropriate list denominators gives the last term in (5). Deleting one chosen point per conflict loses at most this total number of conflicts. The resulting independent set has size at most $r$, which gives (5) in expectation.

### Simultaneous control of the light contacts

For $U\subseteq Y$ with $\mu(U)=k+e$ and $|e|\le\gamma\le0.20$, put

$$
 \beta=\Phi(U)-k,\qquad M(U)=\sum_i m_i g_i(U).
$$

For any $s\le30$ light rows indexed by $S$,

$$
 2\sum_{i\in S}g_i(U)\le\beta+(\gamma+0.001s)^2+\epsilon . \tag{6}
$$

Indeed applying (3) to their union with $U$ gives a lower bound $k+s-(\gamma+0.001s)^2-\epsilon$. Each light clique contributes $1-a_i^2$ to $\Phi$ before subtracting twice its edges to previous sets. This gives (6).

If nonnegative weights have sum at most one and each is at most $1/30$, their weighted sum of the $g_i(U)$ is at most the average of the thirty largest values. This follows by moving weight to larger values until the thirty largest positions have absorbed the entire weight. Apply it to $m_i$. With no prescribed points and $S=\varnothing$, we can use $v=0.159$ in (5), since $c_i(y)<0.84$. Consequently

$$
 60M(U)\le\beta+(\gamma+0.030)^2+\epsilon,\qquad
 \beta\le4M(U)/0.159+0.000080 .
$$

Define the bounds

$$
 R_\gamma=\frac{(\gamma+0.030)^2+\epsilon+0.000080}{60-4/0.159},
 \quad B_\gamma=\frac{4R_\gamma}{0.159}+0.000080,\qquad
 G_{\gamma,s}=\frac{B_\gamma+(\gamma+0.001s)^2+\epsilon}{2}.
$$

We have $M(U)\le R_\gamma$, $\beta\le B_\gamma$, and $\sum_{i\in S} g_i(U)\le G_{\gamma,s}$.

If $d\ge0.002$, take $U\subseteq Y$ of order $kr+\lceil0.002r\rceil$. For $\gamma=0.002+\rho$, (3) gives $\beta\ge0.004-0.002^2-\epsilon>B_\gamma$, a contradiction. We now have $-0.20<d<0.002$, so these estimates apply to $U=Y$.

## 4. Sharpening the size estimate

For any point $x$ with a primary $i$, define its secondary score

$$
 \sigma(x)=\sum_{\substack{j\ne i\\ c_j(x)\ge0.055}}(c_j(x)-0.025)
$$

using only light indices. When $\sigma(x)<0.16$, there are at most five terms and every other light contact is less than $0.185$.

### A missing pair forces many neighbors in the remainder

Suppose $x\in P_i$ and $y\in C_i$ are nonadjacent, with both secondary scores below $0.16$. Then either $x$ has at least $0.50r$ neighbors in $Y$ or $y$ has at least $0.08r$ neighbors in $Y$.

Otherwise set $F=\{x,y\}$, $U=Y\setminus N[F]$. We have $k-0.78<\mu(U)<k+0.002$, so (3) gives $\Phi(U)>k-0.78^2-\epsilon$. In (5) exempt row $i$. For $S$ use all other light indices in the two supports and those with a secondary contact at least $0.055$ at either point. Thus $s=14$ suffices. We can use $u=0.627$ since $0.999-2\cdot0.185>0.627$, and $v=0.049$ since $0.999-2\cdot0.055-0.84=0.049$. Bound the contact terms for $U$ by those for $Y$, using $\gamma=0.20$. The three error terms total at most

$$
 2G_{0.20,14}/0.627+4R_{0.20}/0.049+
 \tfrac{0.000001001}{2}(14/0.627+2/0.049)^2<0.27.
$$

This contradicts the lower bound because (5) now gives $\Phi(U)<k-1+0.27$.

### Accounting for the light primaries

Let $H$ be the set of all points in the $P_i$ with at least $0.50r$ neighbors in $Y$, and put $h=\mu(H)$. For $t\ge0.055$ set

$$
 L_t=\rho\sum_i\sum_{y\in Y:\ c_i(y)\ge t}c_i(y).
$$

We claim that whenever $|d|\le\gamma\le0.20$,

$$
 d\ \ge\ 0.72L_{0.09}-0.16h-0.00073-15R_\gamma . \tag{7}
$$

For each light row $i$ let $E_i$ be all points outside $C_i\cup P_i$ with $c_i\ge0.055$. In $C_i\cup P_i\cup E_i$, write $T_i$ for the normalized number of missing pairs between $P_i$ and $C_i$. Within $P_i$ there are at most $p_i^2/2$ normalized missing pairs. For each $x\in E_i$ there are at most $r(1-c_i(x)+0.024)$ missing pairs to count, since $\mu(P_i\cup E_i)<0.024$. Using (1) and rearranging gives

$$
 a_i-p_i\ge
 \rho\sum_{x\in E_i}(c_i(x)-0.025)
 -T_i-p_i^2/2-\rho p_i.
$$

Here we used $0.024+\rho<0.025$ and dropped a nonnegative term $\rho a_i$.

When these inequalities are summed, points of $Y$ contribute at least $0.72 L_{0.09}$ since $0.09-0.025>0.72\cdot0.09$. The other positive contributions are exactly the secondary scores in normalized units. A point of $P_i$ with score at least $0.16$ can pay for all its missing pairs to $C_i$, since $q_i-c_i(x)\le0.16$. A point in $C_i$ with that score can pay for all its missing pairs to $P_i$, since $p_i<0.0012$. Of the remaining missing pairs, those incident with $H$ cost at most $0.16h$ in total. The preceding missing-pair result covers every other such pair by a point in $C_i$ with at least $0.08r$ neighbors in $Y$. Their total cost is at most $\sum_i p_i g_i/0.08$.

Apply the thirty-largest-values argument to the weights $p_i/1.2$. By (6) for $Y$, the average of the thirty largest $g_i$ is at most $G_{\gamma,30}/30=R_\gamma$. Hence the last cost is at most $15R_\gamma$. Finally $\sum_i(p_i^2/2+\rho p_i)<0.00073$, giving (7).

### Repeated improvement

For $J\subseteq H$ of normalized size $z$, the edges from $J$ to $Y$ give

$$
 \Phi(Y\cup J)\le\Phi(Y)+2z-2\cdot0.50z\le k+B_\gamma+z.
$$

Take a value $z_0>\gamma$ with $z_0+\gamma+\rho<1$. If $h\ge z_0$, we can take $|J|=\lceil z_0r\rceil$. Applying (3) to $Y\cup J$, and using monotonicity of $2u-u^2$ for $0\le u\le1$, gives

$$
 2(z_0-\gamma)-(z_0-\gamma)^2-\epsilon\le B_\gamma+z_0+\rho.
$$

In each line below this inequality fails, so $h<z_0$. In the same line (7) then gives $d>-\gamma_{\rm next}$. Since $d<0.002$, we may use the next line.

$$
 \begin{array}{c|c|c}
 \gamma & z_0 & \gamma_{\rm next}\\ \hline
 0.200&0.610&0.125\\
 0.125&0.310&0.063\\
 0.063&0.145&0.031\\
 0.031&0.070&0.016\\
 0.016&0.037&0.009\\
 0.009&0.022&0.006\\
 0.006&0.016&0.0046\\
 0.0046&0.013&0.004
 \end{array}
$$

The last line also gives $0.72L_{0.09}<0.002+0.004$ by (7). We conclude

$$
 |d|<0.004,\quad L_{0.09}<0.009,\quad
 \sum_i m_i g_i<0.00007,\quad
 \sum_{i\in S}g_i<0.0015\quad(|S|\le4), \tag{8}
$$

where the final bounds use $R_{0.004}$ and $G_{0.004,4}$.

### Conditioning on two points

Let $Z$ consist of the points of $Y$ with all light contacts less than $0.28$. Writing $\mu(Z)=k+d'$, we have $d'\le d$ and $d'\ge d-L_{0.28}/0.28>-0.025$. Indeed each term with $c_i\ge0.28$ contributes at least $0.91c_i$ after the $0.025$ deduction in (7). Thus the same proof with the final line of the table gives $0.91L_{0.28}\le d+0.004$. Now $d-(d+0.004)/(0.28\cdot0.91)>-0.025$ because $d<0.002$.

For any independent $F\subseteq Z$ with $j=|F|\le2$ and $U\subseteq Z\setminus N[F]$, we claim

$$
 \Phi(U)\le k-j+\eta_j,\qquad
 (\eta_0,\eta_1,\eta_2)=(0.001,0.005,0.018). \tag{9}
$$

In (5) use no exemption and take $S$ to be the light indices in the supports of $F$. Take $s=j$, $u=0.999-0.28j$ and $v=u-0.28$. By (8) the total error is at most

$$
 \frac{2\cdot0.0015\mathbf{1}_{j>0}}{u}
 +\frac{4\cdot0.00007}{v}
 +\frac{0.000001001}{2}\left(\frac j u+\frac2v\right)^2
 <\eta_j,
$$

as claimed.

## 5. Recovering the missing rows

Recall that $1\le k\le1030$ and $\mu(Z)=k+d'$ with $|d'|<0.025$. By (3),

$$
 \Phi(Z)\ge k-(0.025)^2-0.00113>k-0.00176. \tag{10}
$$

We use (9) in the form $\Phi(U)\le k-j+\eta_j$ whenever $U\subseteq Z\setminus N[F]$ and $F\subseteq Z$ is independent of size $j\le2$, with $(\eta_0,\eta_1,\eta_2)=(0.001,0.005,0.018)$.

Write $D_y=D_Z(y)$ for $y\in Z$. We first show

$$
 \begin{aligned}
 D_y&>0.966 &&\text{for all }y\in Z,\\
 \mu((N[x]\cup N[y])\cap Z)&>1.95
 &&\text{for nonadjacent }x,y\in Z.
 \end{aligned} \tag{11}
$$

If $D_y\le0.966$, then $Z\setminus N[y]$ contains a set $U$ of order $(k-1)r+\lceil0.004r\rceil$, since $1-0.966-0.025>0.004+\rho$. By (3) this would give $\Phi(U)>k-1+0.005$, contrary to (9) with $F=\{y\}$. For a nonadjacent pair $F=\{x,y\}$ we have $k\ge2$ by (9) on the empty set. If the union in (11) had normalized size at most $1.95$, its complement in $Z$ would contain a set of order $(k-2)r+\lceil0.018r\rceil$, since $2-1.95-0.025>0.018+\rho$. Again (3) contradicts (9), this time with $j=2$.

Let $L=\{y\in Z:D_y\le1.07\}$ and $z=\mu(Z\setminus L)$. For any subset $J\subseteq Z\setminus L$ of normalized size $u$, removing it gives

$$
 \begin{aligned}
 \Phi(Z\setminus J)-\Phi(Z)
 &=2\rho\sum_{y\in J}(D_y-1)-\rho\sum_{y\in J}D_J(y)\\
 &\ge0.14u-u^2 .
 \end{aligned}
$$

By (9) and (10) the difference is below $0.001+0.00176=0.00276$. If $z\ge0.027$ we could take $J$ of size $\lfloor0.027r\rfloor$, giving $0.14u-u^2\ge0.14(0.027-\rho)-(0.027)^2>0.00276$. It follows that $z<0.027$. Also, by (11), two nonadjacent vertices in $L$ have fewer than $(2\cdot1.07-1.95)r=0.19r$ common closed neighbors in $Z$.

For $x\in L$ put $S=N[x]\cap Z$, $a=\mu(S)$, and $b=e_*(S,Z\setminus S)$. By (9) with $F=\{x\}$ and by (10),

$$
 1-0.00676<\Phi(Z)-\Phi(Z\setminus S)
 =2a-a^2+2W(S)-2b.
$$

Since $2a-a^2\le1$, we have $b\le W(S)+0.00338$. On the other hand $a^2-2W(S)+b=\rho\sum_{y\in S}D_y\ge0.966a$ by (11). Combining gives

$$
 b\le W(S)+0.00338,\qquad
 b\le a(a-0.966)+0.00676. \tag{12}
$$

Let $K_x$ consist of the vertices of $S\cap L$ with at least $0.64r$ closed neighbors in $S$. It contains $x$ and is a clique, since each pair in it has at least $(2\cdot0.64-1.07)r=0.21r$ common closed neighbors in $Z$. Each vertex of $S\cap L$ outside $K_x$ sends more than $0.326r$ edges to $Z\setminus S$ by (11). Hence

$$
 \mu(K_x)\ge a-z-b/0.326
 >a-0.027-\frac{a(a-0.966)+0.00676}{0.326}>0.68 .
$$

The last expression decreases on $[0.966,1.07]$, so it suffices to check $a=1.07$. If two cliques in $L$ of size greater than $0.68r$ intersect, their union lies in the closed neighborhood of a common vertex. Thus their intersection has size greater than $(2\cdot0.68-1.07)r=0.29r$. Their union is a clique, since a nonadjacent pair across the two cliques would have too many common closed neighbors. Consequently the maximal cliques in $L$ of size greater than $0.68r$ partition $L$.

Take one such clique $Q$, put $q=\mu(Q)$, and choose $x\in Q$ of minimum $D_x=a$ within $Q$. Use $S,b$ as above. Every point in $(S\cap L)\setminus Q$ is nonadjacent to some member of $Q$ and therefore sees fewer than $0.19r$ vertices of $Q$. Also $\rho\sum_{y\in S}D_y\ge qa+0.966(a-q)$. The missing edges to $Q$ give a lower bound on $W(S)$, and the last degree bound with (12) gives an upper bound. Together these read

$$
 (q-0.19)(a-q-z)\le W(S)\le(a-0.966)(a-q)+0.00338.
$$

Since $a\le1.07$, this implies

$$
 a-q\le\frac{(q-0.19)0.027+0.00338}{q-0.294}
 \le\frac{0.49\cdot0.027+0.00338}{0.386}<0.044 .
$$

The fraction decreases with $q$. Hence $q>0.92$.

There are at least $k$ cliques in the partition, since $\mu(L)=k+d'-z>k-0.052$ and each clique has normalized size at most one. If there are more, choose $k+1$. A chosen clique of normalized size $q$ has at most $q(1.07-q)r^2\le0.92(1.07-0.92)r^2<(0.92r)^2/4$ edges to the others. By the selection lemma we can choose a uniform independent transversal $T$ of the $k+1$ cliques. Any specified pair of distinct vertices belongs to $T$ with probability at most $4/(0.92r)^2$, with probability zero if the two lie in the same clique.

Call a light row $C_i$ active if its pivot belongs to the closed neighborhood of some vertex of $T$, equivalently if $i$ is in that vertex's support. At most $2k+2$ light rows are active because each vertex in $Z$ has at most one light index in its support. In every inactive light row we can immediately use its pivot. These pivots are independent and avoid $T$, and each is nonadjacent to every point of every other light row.

For each active row $C_i$, take the list $C_i\setminus N[T]$ and call the row blocked if the list has fewer than $0.07r$ members. If no active row is blocked, these lists admit an independent transversal. Indeed, for distinct light rows let $a_i=1-\mu(C_i)$, $a_h=1-\mu(C_h)$. The missing-pair bound applied to the union of two cliques gives

$$
 e_*(C_i,C_h)
 \le (1-a_i)(1-a_h)-(1-\rho)(1-a_i-a_h)
 \le a_i a_h+\rho.
$$

Since each $a_i\le0.001$ and the deficits sum to at most one, the normalized edge count from any active list to all other active lists is at most

$$
 0.001+(2k+2)\rho\le 0.001+2062\cdot10^{-9}<0.07^2/4.
$$

The selection lemma therefore applies. Together with the inactive pivots and $T$ this would give an independent set of $(r-k)+(k+1)=r+1$ vertices.

It remains to show that some $T$ leaves no active row blocked. For a light index $i$, put $c_i(y)=|N[y]\cap C_i|/r$ on $Z$. Recall that $c_i(y)<0.28$. If $C_i$ is active and blocked, pick $y\in T$ supported on $i$. Then

$$
 \sum_{x\in T\setminus\{y\}}c_i(x)
 \ge \mu(C_i\cap N[T])-c_i(y)
 >0.999-0.07-0.28=0.649 .
$$

Thus the nonnegative ordered sum

$$
 P_i(T)=
 \sum_{\substack{y\in T\\ i\text{ in the support of }y}}
 \ \sum_{x\in T\setminus\{y\}}c_i(x)
$$

exceeds $0.649$ for each such row. Since $Z\subseteq Y$, the outer sum has at most $rm_i$ possible first vertices and $\sum_{x\in Z}c_i(x)\le rg_i$, where $m_i$ is the normalized number of vertices in $Y$ supported on $i$ and $g_i=e_*(Y,C_i)$. The pair probability bound gives

$$
 \mathbb E P_i(T)\le \frac{4m_i g_i}{0.92^2}.
$$

Summing over the light indices shows that the expected number of active blocked rows is at most

$$
 \frac{4\sum_i m_i g_i}{0.92^2\cdot0.649}
 <\frac{4\cdot0.00007}{0.92^2\cdot0.649}<1.
$$

Some choice of $T$ therefore gives the forbidden independent set. This contradiction proves the partition of $L$ has exactly $k$ cliques. Call these the new rows.

Write $C_{\mathrm{new}}$ for the normalized number of edges between distinct new rows and $q'_1,\dots,q'_k$ for their normalized sizes. The earlier estimate on removing a subset $J\subseteq Z\setminus L$, applied with $J=Z\setminus L$, gives $\Phi(L)-\Phi(Z)\ge0.14z-z^2\ge0$. Since the rows are cliques,

$$
 k-0.00176<\Phi(Z)\le\Phi(L)
 =k-\sum_{i=1}^k(1-q'_i)^2-2C_{\mathrm{new}}.
$$

Consequently

$$
 C_{\mathrm{new}}<0.00088<0.00112,\qquad
 q'_i>0.958>0.952\quad(1\le i\le k). \tag{13}
$$

## 6. Completing the contradiction

Keep the $r-k$ light cliques and the $k$ new cliques as our $r$ rows. We first show how to extend prescribed independent sets through the rows. We then count missing pairs, allowing a row member to have several labels.

### Extending through the rows

We claim both of the following.

* A single vertex with fewer than $0.78r$ closed neighbors in each row extends to an independent set by adding one vertex from every row.
* A nonadjacent pair, each member of which has fewer than $0.385r$ closed neighbors in every row except possibly the same one, extends by adding one vertex from each of the other rows.

Write $P$ for the prescribed set. In either case $N[P]$ excludes at most $0.78r$ vertices from each required row. Choose independently and uniformly one vertex outside $N[P]$ in each required new row. Let $T$ be the set of choices. Each list has more than $(0.952-0.78)r>0.17r$ points. Thus each vertex is chosen with probability at most $1/(0.17r)$, and any two distinct vertices with probability at most $1/(0.17r)^2$. The expected number of edges inside $T$ is at most $0.00112/0.17^2$.

Call a required light row $C_i$ active if $i$ belongs to the support of some member of $P\cup T$. For every other required light row we can use its pivot. These pivots avoid $N[P\cup T]$ and are independent. They see no point of any active light row, since each member of $C_i$ has support exactly $\{i\}$.

At most $2k+4$ light rows are active because every support has size at most two. For each active $i$ the normalized number of edges to the other active rows is at most

$$
 \sum_{\substack{j\text{ active}\\j\ne i}}
 \big((1-\mu(C_i))(1-\mu(C_j))+\rho\big)
 \le 0.001+(2k+4)\rho<0.067^2/4.
$$

Here we used the total deficit bound, $k\le1030$, and $r\ge10^9$. Thus the selection lemma applies if every active row has at least $0.067r$ points outside $N[P\cup T]$. Call an active row blocked if it fails this condition. For each blocked row,

$$
 w_i=\sum_{y\in T}c_i(y)>0.999-0.78-0.067>0.15.
$$

Let $S$ be the set of required light indices in the supports of members of $P$. Then $|S|\le4$. Since $T\subseteq Y$, the expected number of blocked rows in $S$ is at most

$$
 \frac{\sum_{i\in S}\mathbb E w_i}{0.15}
 \le\frac{\sum_{i\in S}g_i}{0.17\cdot0.15}
 <\frac{0.0015}{0.17\cdot0.15}.
$$

For each blocked row $C_i$ outside $S$, choose a witness $y\in T$ with $i$ in its support. The expected number of incidences $(i,y)$ with $y\in T$ and $c_i(y)\ge0.09$ is at most $L_{0.09}/(0.17\cdot0.09)$. If the witness has $c_i(y)<0.09$, the other choices contribute more than $0.06$ to $w_i$. Therefore the number of rows in this last case is at most

$$
 \frac1{0.06}\sum_i
 \sum_{\substack{y\in T\\i\text{ in the support of }y}}
 \sum_{z\in T\setminus\{y\}}c_i(z).
$$

For each light $i$ there are $rm_i$ potential witnesses $y$ in $Y$, and $\sum_{z\in Y}c_i(z)=rg_i$. By the pair probability bound the expectation of the displayed expression is at most $\sum_i m_i g_i/(0.17^2\cdot0.06)$.

The expected number of edges inside $T$ plus the expected number of blocked rows is consequently less than

$$
 \frac{0.00112}{0.17^2}
 +\frac{0.0015}{0.17\cdot0.15}
 +\frac{0.009}{0.17\cdot0.09}
 +\frac{0.00007}{0.17^2\cdot0.06}<0.74.
$$

Some choice has neither an edge nor a blocked row. The pivots and the selection lemma now complete both extensions.

### Counting missing pairs by label

Write the rows as $R_1,\ldots,R_r$, with deficits $v_i=1-\mu(R_i)$ in $[0,0.048)$. Put

$$
 p_i(x)=|N[x]\cap R_i|/r,\qquad
 \Lambda(x)=\{i:p_i(x)\ge0.385\},\qquad U_i=\{x:i\in\Lambda(x)\}.
$$

Each member of $R_i$ has label $i$. Every vertex has a label with $p_i(x)\ge0.78$, since otherwise the first extension would give an independent set of size $r+1$. Vertices whose only label is $i$ form a clique, since the second extension would give such an independent set from any nonadjacent pair of them.

Let $M$ be the set of vertices with at least two labels. Write

$$
 b_i=\mu(U_i\setminus R_i),\qquad
 s_i=\mu((U_i\setminus R_i)\setminus M),\qquad
 h_i=\mu(R_i\cap M).
$$

Recall that $W(U)$, the number of missing pairs in $U$ divided by $r^2$, is at least $(1-\rho)(\mu(U)-1)$. If $b_i\ge0.16$, take $\lceil0.16r\rceil$ vertices of $U_i\setminus R_i$, of normalized size $p$. In their union with $R_i$ this bound gives

$$
 (1-\rho)(p-v_i)
 \le p(1-v_i-0.385)+p(p-\rho)/2.
$$

Thus $0.385p\le0.048+p(p+\rho)/2$, impossible for $0.16\le p\le0.16+\rho$. Hence $b_i<0.16$.

The outside vertices counted by $s_i$ form a clique and each sees at least $0.78r$ members of $R_i$. Applied to their union with $R_i$, the same bound gives

$$
 (1-\rho)(s_i-v_i)\le0.22s_i,\qquad s_i\le2v_i.
$$

Consequently, with $B_i=(b_i+s_i-\rho)/2$, we have $B_i-v_i<0.080$.

We now count the missing pairs in $U_i$. Each outside vertex whose only label is $i$ can miss only members of $R_i\cap M$ within the row. Each other outside vertex $x$ misses $(1-v_i-p_i(x))r$ row members. Among the outside vertices themselves, missing pairs have at least one endpoint in $M$, so their normalized count is at most

$$
 (b_i-s_i)s_i+(b_i-s_i)(b_i-s_i-\rho)/2=(b_i-s_i)B_i.
$$

It follows that

$$
 W(U_i)\le s_i h_i+
 \rho\sum_{x\in M\cap(U_i\setminus R_i)}
 \big(1-v_i-p_i(x)+B_i\big).
$$

Summing over $i$, each $x\in M$ contributes $\rho$ times a cost for each of its labels. For a label $i$ with $x\in R_i$ the cost is $s_i\le2v_i<0.096$. For every other label it is at most $1-p_i(x)+0.080$. Thus one label costs at most $0.300$, and all others cost at most $0.695$ each. Since $0.300+0.695<1-\rho$, the total cost for $x$ is at most $(1-\rho)(|\Lambda(x)|-1)$.

On the other hand, counting all labels on the $r^2+1$ vertices gives

$$
 \sum_i W(U_i)
 \ge (1-\rho)\left(\sum_i\mu(U_i)-r\right)
 =(1-\rho)\rho
 \left(1+\sum_{x\in M}(|\Lambda(x)|-1)\right).
$$

This strictly exceeds the upper bound just proved. The contradiction completes the proof. $\square$

## Sources and status

The question is [Erdős problem 617](https://www.erdosproblems.com/617) of Erdős and Gyárfás, [Split and balanced colorings of complete graphs](https://doi.org/10.1016/S0012-365X(98)00323-9). This argument draws on the line and extension methods of [Robert Sneiderman and OpenAI GPT-6.2 Astra's project](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff), including their [cutoff proof](https://github.com/Robby955/erdos-617-fixed-cases/blob/main/cutoff/proof/cutoff-190.md). We use the two possible support sizes to estimate the cost of changing only those pivots in conflict with a random independent set. The contact estimate (6) and the missing-pair count (7) then give the conditional bound (9).

The [arithmetic checker](audit9.py) verifies numerical inequalities with exact rational arithmetic. The graph arguments and the probabilistic reasoning require separate review. This argument gives no conclusion for $r<10^9$.
