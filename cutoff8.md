# A cutoff of $10^8$ for Erdős problem 617

[Typeset PDF](cutoff8.pdf) · [LaTeX source](cutoff8.tex) · [Project overview](README.md)

**Candidate partial result.** This AI-generated research draft addresses the [Erdős–Gyárfás balanced-coloring conjecture](https://www.erdosproblems.com/617). It has not been externally peer-reviewed or formally verified.

**Theorem.** If $r\ge10^8$ is an integer, then in every coloring of the edges of $K_{r^2+1}$ with $r$ colors, some $r+1$ vertices miss a color.

Call a coloring balanced if every $r+1$ vertices see every color. Assume there is such a coloring. We work with induced subgraphs of a single color at a time. Independent sets have size at most $r$, and so do cliques. Write $N[x]$ for a closed neighborhood and $N[F]=\bigcup_{x\in F}N[x]$. If $W_0(U)$ counts missing edges of the chosen color on $U$, then

$$
 W_0(U)\ge(r-1)(|U|-r). \tag{1}
$$

Indeed removing an endpoint of every edge of any one other color leaves at most $r$ points.

The first step produces a monochromatic clique of order $r$. Viewed in a different color, its points are independent and each point outside the clique touches just one or two of them. This makes it possible to change only a few representatives when extending a random independent set. The resulting estimates will produce $r$ large disjoint cliques. To recover the missing cliques we repeatedly choose a vertex with the smallest closed neighborhood among those still uncovered. Counting the missing pairs after assigning labels gives a contradiction.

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

Initially mark as heavy the indices with $a_i>0.0021$, or one arbitrary index if none qualify. As long as some unmarked index belongs to more than $r/65$ doubles with a marked index, mark it too. Each such step charges distinct doubles since both endpoints are then marked. There are at most 476 initial marks and 64 additions. Thus the final number $k$ of heavy indices satisfies $1\le k\le540\le542$. Call the other indices and their rows light. Unqualified sums indexed by $i$ below refer to light indices until the final count.

A double with two light support indices $i,j$ has more than $0.84r$ neighbors in at least one of $C_i,C_j$. Otherwise each row has at least $0.1579r$ nonneighbors of the double. All edges between the two sets would have to be present, since a nonedge would extend the double and the untouched pivots to $r+1$ independent points. This contradicts (2).

## 2. A bound on the size of independent sets

For any set $U$ define

$$
 D_U(y)=|N[y]\cap U|/r,\qquad
 \Phi(U)=2\mu(U)-\rho\sum_{y\in U}D_U(y).
$$

With $\epsilon=0.0037$, whenever $\mu(U)=l+d$, $l$ a nonnegative integer at most $607$ and $|d|\le1$,

$$
 \Phi(U)\ge l+d+|d|-d^2-\epsilon . \tag{3}
$$

For each of the $r-1$ other colors, Turán's theorem on its complement gives at least $r\binom l2+rd(l-\mathbf{1}_{d<0})$ edges. Subtract these from the complete graph. This gives (3) since the error is at most $(608)^2/r<\epsilon$.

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

Thus $m_i\le1/65$ by the marking rule, since every such member of $Y$ is a double with one heavy index. Also $\sum_i m_i\le1$.

For points outside $C_i$ with $c_i\ge0.84$, (2) bounds their normalized number by $0.00251$. Otherwise test a subset of normalized size $p\in[0.00251,0.00251+\rho]$ and use $0.84p\le0.0021+p(p+\rho)/2$. Thus $p_i<0.00251$, and (2) gives $0.838p_i\le a_i$. In particular $P\le A/0.838<1.2$ and $d>-0.20$. The normalized number of outside points with $c_i\ge0.066$ is less than $0.04999$. Indeed, testing a subset of normalized size $p\in[0.04999,0.04999+\rho]$ in (2) would give

$$
 0.066p\le0.0021(1-p)+p(p+\rho)/2,
$$

which fails throughout this interval.

### The cost of changing pivots

Here is the extension estimate used throughout the proof. Fix an independent set $F$, take $U\subseteq Y\setminus N[F]$, and draw $I$ by (4). We want to extend $F\cup I$ through all light rows, possibly exempting one row in advance. Let $b\in\{0,1\}$ count the exemptions. Specify a set $S$ of at most $s$ required rows including all required light indices in the supports of $F$. Fix $u,v>0$. In each row $C_i$ of $S$ suppose there are at least $ur$ choices in $C_i$ outside $N[F]$. For any other required row $i$ and any $y\in U$ with support containing $i$, suppose there are at least $vr$ choices in $C_i$ outside $N[F\cup\{y\}]$. Then

$$
 \begin{aligned}
 \Phi(U)&\le k+b-|F|+\frac{2}{u}\sum_{i\in S}g_i(U)
        +\frac{4}{v}\sum_i m_i g_i(U)\\
 &\quad+\frac{0.00000442}{2}\left(\frac{s}{u}+\frac2v\right)^2 .
 \end{aligned} \tag{5}
$$

The terms involving $S$ vanish when $s=0$.

To prove this, use the pivot in each required row outside $S$ whose index is absent from the supports of $I$. These pivots avoid all prescribed points and have no edges to any other light rows. For each remaining row outside $S$, designate one witness $y\in I$ with that index in its support. Conditional on $I$, choose points independently and uniformly from the lists described above, ignoring the other members of $I$ for now.

In a row of $S$, the probability the choice hits the closed neighborhood of $I$ is bounded in expectation by $2g_i(U)/u$ using (4). Elsewhere such a conflict requires a witness $y$ and another point $z\in I$. Summing $c_i(z)/v$ over all such ordered pairs, even those with undesignated witnesses, gives the second error term in (5) by (4). To count conflicts between two chosen rows, the normalized edge bound is $0.00000442$ by (2). Outside $S$ the probability that a row needs a witness is at most $2m_i$, and for two distinct such rows it is at most $4m_i m_j$, since the witnesses must be distinct. Summing over unordered pairs with the appropriate list denominators gives the last term in (5). Deleting one chosen point per conflict loses at most this total number of conflicts. The resulting independent set has size at most $r$, which gives (5) in expectation.

### Simultaneous control of the light contacts

For $U\subseteq Y$ with $\mu(U)=k+e$ and $|e|\le\gamma\le0.20$, put

$$
 \beta=\Phi(U)-k,\qquad M(U)=\sum_i m_i g_i(U).
$$

For any $s\le65$ light rows indexed by $S$,

$$
 2\sum_{i\in S}g_i(U)\le\beta+(\gamma+0.0021s)^2+\epsilon . \tag{6}
$$

Indeed applying (3) to their union with $U$ gives a lower bound $k+s-(\gamma+0.0021s)^2-\epsilon$, since $k+s\le607$. Each light clique contributes $1-a_i^2$ to $\Phi$ before subtracting twice its edges to previous sets. This gives (6).

Let $n=48$ or $65$. For nonnegative weights of sum at most one, each at most $1/n$, the weighted sum of the $g_i(U)$ is at most the average of the $n$ largest values. This follows by moving weight to larger values until the $n$ largest positions have absorbed all the weight. Apply this fact to $m_i$. With no prescribed points and $S=\varnothing$, we can use $v=0.1579$ in (5), since $c_i(y)<0.84$. Consequently

$$
 2n M(U)\le\beta+(\gamma+0.0021n)^2+\epsilon,\qquad
 \beta\le4M(U)/0.1579+0.000355 .
$$

For each choice of $n,\gamma$ write

$$
 \begin{aligned}
 R&=\frac{(\gamma+0.0021n)^2+\epsilon+0.000355}{2n-4/0.1579},\\
 B_*&=\frac{4R}{0.1579}+0.000355,\qquad
 G_s=\frac{B_*+(\gamma+0.0021s)^2+\epsilon}{2}.
 \end{aligned}
$$

Thus $M(U)\le R$, $\beta\le B_*$, and $\sum_{i\in S}g_i(U)\le G_s$ for $|S|\le s\le65$. In particular the average of the $n$ largest $g_i(U)$ is at most $G_n/n=R$.

If $d\ge0.005$, take $U\subseteq Y$ of order $kr+\lceil0.005r\rceil$. For $n=48$ and $\gamma=0.005+\rho$, (3) gives $\beta\ge0.010-0.005^2-\epsilon>B_*$, a contradiction. We now have $-0.20<d<0.005$, so these estimates apply to $U=Y$.

## 4. Sharpening the size estimate

For any point $x$ with a primary $i$, define its secondary score

$$
 \sigma(x)=\sum_{\substack{j\ne i\\ c_j(x)\ge0.066}}(c_j(x)-0.050)
$$

using only light indices. When $\sigma(x)<0.16$, there are at most nine terms and every other light contact is less than $0.21$.

### A missing pair forces many neighbors in the remainder

We use two sets of parameters. The first applies immediately and the second becomes available as the bound on $|d|$ improves.

$$
 \begin{array}{c|c|c|c|c}
 \text{Case}&\gamma_{\max}&n&\lambda&\nu\\ \hline
 1&0.200&65&0.50&0.08\\
 2&0.032&48&0.62&0.23
 \end{array}
$$

Suppose $|d|\le\gamma_{\max}$ and $x\in P_i,\ y\in C_i$ are nonadjacent with both secondary scores below $0.16$. Then $x$ has at least $\lambda r$ neighbors in $Y$ or $y$ has at least $\nu r$ neighbors there.

Otherwise put $F=\{x,y\}$, $U=Y\setminus N[F]$. Then $k-\gamma_{\max}-\lambda-\nu<\mu(U)<k+0.005$, so (3) gives

$$
 \Phi(U)> k-(\gamma_{\max}+\lambda+\nu)^2-\epsilon .
$$

In (5) exempt row $i$. Use as $S$ all other light indices in the two supports and those with a secondary contact at least $0.066$ at either point. Thus $s=24$ suffices. We can use $u=0.577$ since $0.9979-2\cdot0.21>0.577$, and $v=0.0259$ since $0.9979-2\cdot0.066-0.84=0.0259$. Bound the contact terms for $U$ by those for $Y$, using $\gamma=\gamma_{\max}$. In both cases

$$
 \frac{2G_{24}}{0.577}+\frac{4R}{0.0259}+
 \frac{0.00000442}{2}\left(\frac{24}{0.577}+\frac2{0.0259}\right)^2
 <1-(\gamma_{\max}+\lambda+\nu)^2-\epsilon.
$$

Since (5) adds this error to $k-1$, we have a contradiction.

### Accounting for the light primaries

For the case in use let $H$ be the set of points in the $P_i$ with at least $\lambda r$ neighbors in $Y$, and put $h=\mu(H)$. Let

$$
 L=\rho\sum_i\sum_{y\in Y:\ c_i(y)\ge0.31}c_i(y).
$$

Whenever $|d|\le\gamma\le\gamma_{\max}$, the estimates with the corresponding $n$ give

$$
 d\ge\frac{0.26}{0.31}L-0.16h-0.00151-\frac{1.2R}{\nu}. \tag{7}
$$

For each light row $i$ let $E_i$ be all points outside $C_i\cup P_i$ with $c_i\ge0.066$. In $C_i\cup P_i\cup E_i$ let $T_i$ be the normalized number of missing pairs between $P_i$ and $C_i$. Within $P_i$ there are at most $p_i^2/2$ normalized missing pairs. For each $x\in E_i$ there are at most $r(1-c_i(x)+0.04999)$ missing pairs to count, since $\mu(P_i\cup E_i)<0.04999$. Using (1) and rearranging gives

$$
 a_i-p_i\ge
 \rho\sum_{x\in E_i}(c_i(x)-0.050)
 -T_i-p_i^2/2-\rho p_i .
$$

Here we used $0.04999+\rho<0.050$ and dropped a nonnegative term $\rho a_i$.

When these inequalities are summed, the points of $Y$ contribute at least $(0.26/0.31)L$ and the points with a primary contribute their secondary scores in normalized units. A point of $P_i$ with score at least $0.16$ can pay for all its missing pairs to $C_i$, since $q_i-c_i(x)\le0.16$. A point in $C_i$ with that score can pay for all its missing pairs to $P_i$, since $p_i<0.00251$. Of the remaining missing pairs, those incident with $H$ cost at most $0.16h$ in total. The preceding missing-pair result covers every other such pair by a point in $C_i$ with at least $\nu r$ neighbors in $Y$. Their total cost is at most $\sum_i p_i g_i/\nu$.

Apply the averaging bound after (6) to the weights $p_i/1.2$, which have sum at most one and each are at most $1/n$. The last cost is at most $1.2R/\nu$. Finally $\sum_i(p_i^2/2+\rho p_i)<0.00151$, giving (7).

### Repeated improvement

For $J\subseteq H$ of normalized size $z$, the edges from $J$ to $Y$ give

$$
 \Phi(Y\cup J)\le\Phi(Y)+2z-2\lambda z\le k+B_*+2(1-\lambda)z .
$$

Take $z_0>\gamma$ with $z_0+\gamma+\rho<1$. If $h\ge z_0$, we can take $|J|=\lceil z_0r\rceil$. Applying (3) to $Y\cup J$, and using monotonicity of $2u-u^2$ for $0\le u\le1$, gives

$$
 2(z_0-\gamma)-(z_0-\gamma)^2-\epsilon\le B_*+2(1-\lambda)(z_0+\rho).
$$

In each line below this inequality fails, proving $h<z_0$. In that line we also have $0.16z_0+0.00151+1.2R/\nu<\gamma_{\rm next}$, so (7) gives $d>-\gamma_{\rm next}$. Since $d<0.005$, we can pass to the next line.

$$
 \begin{array}{c|c|c|c}
 \text{Case}&\gamma&z_0&\gamma_{\rm next}\\ \hline
 1&0.200&0.580&0.115\\
 1&0.115&0.290&0.058\\
 1&0.058&0.150&0.032\\
 2&0.032&0.065&0.015\\
 2&0.015&0.035&0.009\\
 2&0.009&0.023&0.0068\\
 2&0.0068&0.019&0.006
 \end{array}
$$

By the last line and (7), $(0.26/0.31)L<d+0.006$. Taking $\gamma=0.006$, $n=48$ in the estimates following (6) gives

$$
 |d|<0.006,\quad
 \sum_i m_i g_i<0.00022,\quad
 \sum_{i\in S}g_i<0.005\quad(|S|\le5). \tag{8}
$$

### Conditioning on two points

Let $Z$ consist of the points of $Y$ with every light contact less than $0.31$. Writing $\mu(Z)=k+d'$, we have $d'\le d$ and

$$
 d'\ge d-L/0.31>d-(d+0.006)/0.26>-0.038
$$

using $d<0.005$. For any independent $F\subseteq Z$ with $j=|F|\le2$ and $U\subseteq Z\setminus N[F]$, we claim

$$
 \Phi(U)\le k-j+\eta_j,\qquad
 (\eta_0,\eta_1,\eta_2)=(0.0014,0.0175,0.043). \tag{9}
$$

In (5) take no exemption, and use for $S$ the light indices in the supports of $F$. Take $s=j$, $u=0.9979-0.31j$, and $v=u-0.31$. By (8) the total error is at most

$$
 \frac{2\cdot0.005\mathbf{1}_{j>0}}{u}
 +\frac{4\cdot0.00022}{v}
 +\frac{0.00000442}{2}\left(\frac j u+\frac2v\right)^2
 <\eta_j .
$$

## 5. Recovering the missing rows

Recall that $1\le k\le542$ and $|d'|<0.038$. By (3),

$$
 \Phi(Z)\ge k-(0.038)^2-0.0037>k-0.0052. \tag{10}
$$

Write $D_y=D_Z(y)$ for $y\in Z$. We first show

$$
 \begin{aligned}
 D_y&>0.95 &&\text{for all }y\in Z,\\
 \mu((N[x]\cup N[y])\cap Z)&>1.93
 &&\text{for nonadjacent }x,y\in Z.
 \end{aligned} \tag{11}
$$

If $D_y\le0.95$, then $Z\setminus N[y]$ contains a set $U$ of order $(k-1)r+\lceil0.011r\rceil$, since $1-0.95-0.038>0.011+\rho$. By (3) this would give $\Phi(U)>k-1+0.0175$, contrary to (9) with $F=\{y\}$. For a nonadjacent pair $F=\{x,y\}$ we have $k\ge2$ by (9) on the empty set. If the union in (11) had normalized size at most $1.93$, its complement in $Z$ would contain a set of order $(k-2)r+\lceil0.030r\rceil$, since $2-1.93-0.038>0.030+\rho$. Again (3) contradicts (9), this time with $j=2$.

Let $V=\{y\in Z:D_y\le1.10\}$ and $z=\mu(Z\setminus V)$. For any subset $J\subseteq Z\setminus V$ of normalized size $u$, removing it gives

$$
 \begin{aligned}
 \Phi(Z\setminus J)-\Phi(Z)
 &=2\rho\sum_{y\in J}(D_y-1)-\rho\sum_{y\in J}D_J(y)\\
 &\ge0.20u-u^2 .
 \end{aligned}
$$

By (9) and (10) the difference is below $0.0014+0.0052=0.0066$. If $z\ge0.043$, take $J$ of size $\lfloor0.043r\rfloor$, giving $0.20u-u^2\ge0.20(0.043-\rho)-(0.043)^2>0.0066$. This proves $z<0.043$. In particular the same estimate with $J=Z\setminus V$ shows $\Phi(V)\ge\Phi(Z)$. Also, by (11), nonadjacent vertices in $V$ have fewer than $(2\cdot1.10-1.93)r=0.27r$ common closed neighbors in $Z$.

### Choosing the next clique

We construct a family of disjoint maximal cliques of $V$, each of size greater than $0.76r$. At each stage, if some vertex of $V$ is uncovered, choose an uncovered $x$ minimizing $D_x$ among all uncovered vertices of $V$. Put $S=N[x]\cap Z$, $a=\mu(S)$, $b=e_*(S,Z\setminus S)$. By (9) with $F=\{x\}$ and (10),

$$
 1-0.0227<\Phi(Z)-\Phi(Z\setminus S)
 =2a-a^2+2W(S)-2b .
$$

Since $2a-a^2\le1$, we have $b<W(S)+0.01135$.

Let $c$ be the normalized number of vertices of $S$ already covered. For each previous maximal clique $Q$, the vertex $x$ misses some member of $Q$, so $|S\cap Q|<0.27r$ by the common-neighbor bound. Each covered point of $S$ therefore sends at least $(0.76-0.27)r=0.49r$ edges to $Z\setminus S$, giving $b\ge0.49c$.

All other vertices of $S$ have $D_y\ge a$, either by the minimum choice of $x$ or because they lie in $Z\setminus V$. Covered vertices have $D_y>0.95$. Hence

$$
 a^2-2W(S)+b=\rho\sum_{y\in S}D_y
 \ge a^2-(a-0.95)c\ge a^2-0.15c .
$$

Combining the two bounds yields

$$
 b<0.0227+0.15c\le0.0227+(0.15/0.49)b,
 \qquad b<0.033. \tag{12}
$$

Let $K_x$ consist of the points of $S\cap V$ with at least $0.69r$ closed neighbors in $S$. It contains $x$, and each pair of its members has at least $(2\cdot0.69-1.10)r=0.28r$ common closed neighbors in $Z$. Thus $K_x$ is a clique. Each point of $S\cap V$ outside $K_x$ sends more than $0.26r$ edges to $Z\setminus S$ by (11). Therefore

$$
 \mu(K_x)\ge a-z-b/0.26>0.95-0.043-0.033/0.26>0.76 .
$$

Extend $K_x$ to a maximal clique in $V$. Any two intersecting cliques of $V$ of size greater than $0.76r$ have intersection larger than $(2\cdot0.76-1.10)r=0.42r$, since their union is contained in the closed neighborhood of a common point. Their union would itself be a clique by the common-neighbor bound. Thus the new maximal clique cannot meet a previous one, since it contains the uncovered point $x$. Continuing until $V$ is covered gives the desired partition.

### Counting the recovered cliques

Let $N$ be the number of cliques, $q'_1,\ldots,q'_N$ their normalized sizes and $C_{\mathrm{new}}$ the normalized count of edges between them. We have $N\ge k$, since $\mu(V)=k+d'-z>k-0.081$ and $q'_i\le1$. Because each part is a clique,

$$
 k-0.0052<\Phi(Z)\le\Phi(V)
 =N-\sum_{i=1}^N(1-q'_i)^2-2C_{\mathrm{new}} .
$$

Suppose $N>k$. Choose one point independently and uniformly from each clique, and let $T$ be the set of choices. The expected number of edges inside $T$ is at most $C_{\mathrm{new}}/0.76^2$. We extend through the light rows as in (5). Use the pivot in every light row whose index is absent from all the supports in $T$. For every other light index $i$, designate a witness $y\in T$ supported on $i$, and choose independently and uniformly a point in $C_i\setminus N[y]$. There are more than $(0.9979-0.31)r>0.68r$ choices.

For any specified pair of distinct points of $V$ the probability that both belong to $T$ is at most $1/(0.76r)^2$. For each $i$ there are at most $rm_i$ possible witnesses, and $\sum_{x\in V}c_i(x)\le rg_i$. Hence the expected number of edges from the chosen light points to $T$ is bounded by $\sum_i m_i g_i/(0.76^2\cdot0.68)$, by summing over ordered pairs consisting of a witness and a different point of $T$. Distinct light indices require distinct witnesses, since $T\subseteq Y$. Using (2) as in (5), the expected number of edges among the light points is bounded by $0.00000442/(2\cdot0.76^2\cdot0.68^2)$. Altogether the expected number of edges among the $N+r-k$ choices is less than

$$
 \frac{N-k+0.0052}{2\cdot0.76^2}
 +\frac{0.00022}{0.76^2\cdot0.68}
 +\frac{0.00000442}{2\cdot0.76^2\cdot0.68^2}<N-k ,
$$

where the last inequality holds at $N-k=1$ and the coefficient of $N-k$ is less than one. For some choice, deleting one endpoint per edge leaves more than $r$ independent vertices. This contradiction gives $N=k$.

Call these $k$ cliques the new rows. The inequality for $\Phi(V)$ now implies

$$
 C_{\mathrm{new}}<0.0026,\qquad
 q'_i>0.92\quad(1\le i\le k). \tag{13}
$$

## 6. Completing the contradiction

Keep the $r-k$ light cliques and the $k$ new cliques as our $r$ rows. Write them as $R_1,\ldots,R_r$ with $v_i=1-\mu(R_i)$. For a vertex $x$, write

$$
 p_i(x)=|N[x]\cap R_i|/r,\qquad
 \Lambda(x)=\{i:p_i(x)\ge\tau_i\},
 \qquad
 \tau_i=\begin{cases}
 0.31&\text{for a light row},\\
 0.40&\text{for a new row}.
 \end{cases}
$$

Call the indices in $\Lambda(x)$ the labels of $x$. Every row member has its own label.

### Extending through the rows

We will prove two facts.

* Every vertex with at most three light labels has a label with $p_i(x)\ge0.78$.
* All vertices with the same sole label form a clique.

If the first fact fails, prescribe a violating vertex. If the second fails, prescribe a nonadjacent pair with the same sole label and exempt the row of that label. In both cases write $F$ for the prescribed set and require every row except the possible exemption. Our goal is to extend $F$ by adding one vertex from each required row. This gives $r+1$ independent vertices in either case.

In a required new row, $N[F]$ excludes at most $0.78r$ points in the single-vertex case. In the pair case it excludes fewer than $2\cdot0.40r=0.80r$ points. Hence (13) gives more than $0.12r$ available vertices in every required new row. Choose independently and uniformly one available point in each, and write $T$ for the set of choices. The expected number of edges in $T$ is at most $0.0026/0.12^2$.

Let $S$ consist of the required light indices in the supports or labels of points of $F$. Then $|S|\le5$, since a single vertex has at most two support indices and at most three light labels, and the pair has no required label. In each row of $S$, more than $(0.9979-0.78)r>0.217r$ points avoid $N[F]$. Here the pair excludes fewer than $2\cdot0.31r$ points. In every other required light row, $N[F]$ excludes at most $0.62r$ points. If $y\in T$ has this index in its support, more than $(0.9979-0.62-0.31)r>0.067r$ points avoid $N[F\cup\{y\}]$, since $T\subseteq Z$.

As in (5), use the pivot in every required light row outside $S$ whose index is absent from all supports in $T$. For each remaining row outside $S$, designate one witness in $T$ with that support index. Conditional on $T$, choose independently and uniformly from the lists just described, avoiding $N[F]$ throughout and also the designated witness where there is one. A point is chosen for $T$ with probability at most $1/(0.12r)$, and two distinct points with probability at most $1/(0.12r)^2$. Thus the conflict count from (5), using (8) and (13), bounds the expected total number of edges among the choices by

$$
 \frac{0.0026}{0.12^2}
 +\frac{0.005}{0.12\cdot0.217}
 +\frac{0.00022}{0.12^2\cdot0.067}
 +\frac{0.00000442}{2}
 \left(\frac5{0.217}+\frac1{0.12\cdot0.067}\right)^2<1 .
$$

The four terms respectively count edges within $T$, edges from $T$ to rows in $S$, edges from $T$ to rows with a witness, and edges among light choices. In particular the third term uses a witness and a distinct point in $T$, and the last uses that two distinct witnessed rows require two distinct witnesses. Some choice has no conflict, proving both facts.

### Counting missing pairs by label

Every vertex has a label by the first fact. Let $U_i=\{x:i\in\Lambda(x)\}$ and let $M$ consist of the vertices with multiple labels. Write

$$
 b_i=\mu(U_i\setminus R_i),\qquad
 s_i=\mu((U_i\setminus R_i)\setminus M),\qquad
 h_i=\mu(R_i\cap M).
$$

For every subset of $U_i\setminus R_i$ of normalized size $p$, (2) gives

$$
 \tau_i p\le (1-\rho-p)v_i+p(p+\rho)/2 .
$$

For light rows $v_i\le0.0021$, so $b_i<0.008$ by testing a subset of size $\lceil0.008r\rceil$ if possible. For new rows $v_i<0.08$, so $b_i<0.22$ by testing $\lceil0.22r\rceil$ points. Taking $p=b_i$ in the latter case also gives $b_i\le v_i/(0.2899+v_i)$.

The outside vertices counted by $s_i$ form a clique. Their sole label has $p_i(x)\ge0.78$ by the first fact. Applying (1) to their union with $R_i$ gives

$$
 (1-\rho)(s_i-v_i)\le0.22s_i,\qquad s_i\le v_i/0.779 .
$$

With $B_i=(b_i+s_i-\rho)/2$, we have $B_i-v_i<0.004$ for light rows and $B_i-v_i<0.080$ for new rows. Indeed in a new row,

$$
 B_i-v_i\le\frac12\left(\frac{v_i}{0.2899+v_i}+\frac{v_i}{0.779}-2v_i\right)<0.080 ,
$$

since the expression increases on $[0,0.08]$ and its value at $0.08$ is less than $0.080$.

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

Summing over $i$, each $x\in M$ contributes $\rho$ times a cost for each label. For a label with $x\in R_i$ this is $s_i<0.103$. For an outside label the cost is at most $1-p_i(x)+0.004$ for a light row and $1-p_i(x)+0.080$ for a new row. Thus every label costs at most $0.694$.

If $x$ has at most three light labels, one label costs at most $0.300$ by the first fact. Since $0.300+0.694<1-\rho$, the total cost is at most $(1-\rho)(|\Lambda(x)|-1)$. If $x$ has at least four light labels, the same bound follows from $4\cdot0.694<3(1-\rho)$ and $0.694<1-\rho$.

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

The [arithmetic checker](audit8.py) verifies numerical inequalities with exact rational arithmetic. The graph arguments and the probabilistic reasoning require separate review. This argument gives no conclusion for $r<10^8$.
