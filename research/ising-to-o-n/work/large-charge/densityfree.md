# 两条独立重配链的共同访问与全尺度普通平方泡图

**研究稿，待复核。** 三维零场最近邻铁磁 XY，在自由态磁化率阈值 $\beta_\chi$ 工作。记 $a=0$，$|x|=|x|_\infty$，$Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 g(r)=G(re_1),\quad X_R=\sum_{Q_R}G,\quad
 A_R=X_R/R^3,\quad \mathcal B_R=\sum_{Q_R}G^2.
$$
本页不作四点 Wick 反设，不假设二点幂律或统一增长。

## 结论

取物理源 $a-b$ 的一份有向流，加一份独立真空流。按各自有源配分归一，每条有向边重数 $m$ 的权为 $(\beta_\chi/2)^m/m!$。叠加箭头，在各点连同外腿均匀配对入出半边，记唯一开迹为 $\gamma_b$。另用完全独立的两份流和配对取 $\gamma'_c$，允许 $b=c$。记
$$
 N_R=\#\left(Q_R\cap\gamma_b\cap\gamma'_c\right).
$$
每个点只计一次，计入原点。先取固定端点、固定 $R$ 的自由盒极限。还允许任一端点是无穷远，此时用下文证明唯一的单端极限。

存在只依赖模型的 $c_0>0$，置
$$
 L_b=c_0\,|b|\frac{G(b)}{g(\lfloor |b|/4\rfloor)},\qquad
 L=\min(L_b,L_c),\qquad L_\infty=\infty.
$$
当 $|b|\to\infty$ 时，$L_b\to\infty$。若 $G(b)\ge\kappa A_{|b|}$，则 $L_b\ge c_\kappa |b|$。对于 $1\le R\le L$、$0<t\le1/2$，
$$
 \boxed{\qquad
 \Pr\{N_R\le t\mathcal B_R\}\le\frac{C}{\log(1/t)},\qquad
 \Pr\{N_R\ge t^{-1}\mathcal B_R\}\le C t^2 .
 \qquad}                                                         \tag{1}
$$
常数不依赖任何端点、$t$ 或 $R$。对两条独立的无穷远重配链还有
$$
 \boxed{\qquad \lim_{R\to\infty}\frac{\log N_R}{\log\mathcal B_R}=1
                       \quad\text{几乎处处}.\qquad}                 \tag{2}
$$
因此在每个可用半径，普通平方泡图不仅是共同访问数的均值量级，还是一致双侧概率量级。证明按泡图在各壳的对数增量选择权重，近壳二访直接用累积泡图，远壳的协方差保留首项系数一。这与[单链的跨壳估计](tailorder.md)有别，所有内壳均参与，允许各壳自身的二点质量相差很大。

## 任意方向的单端与双端

先说明[端点唯一性与独立性](endpointkernel.md)可以去掉合格列条件。由[临界反射 (2)](../os/reflection.md)、[零红外振幅 (1)](residuezero.md)和位置比较，
$$
 G(x)\ge c(1+|x|)^{-2},\qquad G(x)=o(|x|^{-1}).
$$
[联合谱锥 (1)](../ward/flux/cone.md)给出，当 $n=|b|$，$|h|\le n/8$ 时，
$$
 |G(b+h)-G(b)|\le C |h| g(\lfloor n/4\rfloor)/n .                 \tag{3}
$$
取达到最大坐标的轴作时间。时间和横向位移引起的谱乘子差的模至多 $C|h|E e^{-(n-|h|)E}$，故可用 $C|h|/n$ 乘轴向四分之一距离读数。于是 $L_b\to\infty$，并且对每个固定 $h$ 都有 $G(b+h)/G(b)\to1$。若 $G(b)\ge\kappa A_n$，由位置比较 $g(\lfloor n/4\rfloor)\le C A_n$ 即得所述线性下界。

在[端点唯一性文](endpointkernel.md)先只保留左端读数 $U$。任意远端下固定边的一致各阶矩由[有源指数矩](twotrail.md)给出。对固定 $x,y$，该文 (2) 右侧的极限只用 $G(x-b)/G(b),G(y-b)/G(b)\to1$，故该文同一列内壳的归一访问平均仍在 $L^2$ 中趋一。该文 (5) 最后一行此时只需
$$
 \limsup_{|b|\to\infty}
 |\Pr_{b-y}(\bar U)-\rho(U)|\le C_U A_r
                 \qquad (r\le |y|<2r).
$$
确实，对 $\bar U$ 的中性 Fourier 荷团与 $b-y$ 使用该文跨组估计，每项至少付一根到 $y$ 的短腿 $O(A_r)$ 和一根到 $b$ 的长腿，后者除以 $G(b-y)$ 后趋于一。取极限时 $r$ 已固定，固定读数支撑内所有位移可同时比较，标签数的多项式由 Fourier 系数吸收。故该文 (4)–(6) 的左端计算给出同一个稀疏单端律，再由二项稀疏的单射性得到相同的物理单端律 $q$。

右端平移到原点并反向箭头。对于每个固定 $y$，源 $b-y$ 的右端读数由刚证的单端唯一性收敛到 $q$ 的相应读数。检验该文 (5) 最后一行时，跨组连接的长腿终点均在 $b$ 的固定邻域，与 $G(b-y)$ 的比仍由 (3) 趋于一。短腿仍付 $C A_r$，极限后的常数与 $r$ 无关。前两行只用中性聚簇。于是同文的双端论证给出任意方向上的联合极限 $q\otimes q$。由唯一性和格点对称性，$q$ 也在立方对称下不变。特别地，沿轴取真实镜面时，右端可按中垂面反射回来。

给定单端流再加真空和局部配对，根迹是无穷步列，因局部度数有限、每个副本只用一次且图内没有负外腿。对每个固定位置 $x$，访问可由有限前缀逼近。用[两次访问文的逆向切段](densityescape.md)，在访问 $x$ 前已经到 $|v|=l>2|x|+2$ 的概率上极限，先取 $b$ 远，至多为
$$
 C\limsup_{|b|\to\infty}\sum_{|v|=l}
 G(v-x)\left(G(v-x)+G(v)G(x-b)/G(b)\right)
 \le C' l^2g(\lfloor l/2\rfloor)^2=o(1).
$$
这是翻转从 $v$ 到 $x$ 的和方向段，再用复 Wick 上界。留在固定球内的步数由边重数控制。固定端点取自由极限时可用单访对远球面求和，同样得到趋零的界，常数可依赖端点。这里及下文每次用到复 Wick 上界都是有限格点不等式，不要求标度极限高斯。

## 跨壳协方差

记 $w_b(x)=G(x-b)/G(b)$，无穷远时取一。缩小 $c_0$，由 (3) 的同一谱乘子证明，在 $|x|,|y|\le4L$ 上有
$$
     1/2\le w_b(x),w_c(x)\le2,\qquad
     |w_b(x)-w_b(y)|+|w_c(x)-w_c(y)|\le C|x-y|/L .                  \tag{4}
$$
事实上时间方向仍取原端点的最大坐标，两个时间均至少原端距的一半。令 $H(x)=w_b(x)w_c(x)$。设 $I_x$ 为两条链均访 $x$ 的指标。由[单访与二访](../ising-i/trace.md)保留几何平均的那一行，有
$$
 \begin{aligned}
 \mathbf E I_x&=G(x)^2 H(x),\\
 \Pr\{x,y\in\gamma_b\}
 &\le G(x-y)\left(\sqrt{G(x) w_b(y)}+\sqrt{G(y) w_b(x)}\right)^2.
 \end{aligned}                                                      \tag{5}
$$
当 $x=y$ 时用一访也满足上界。

令 $r=2^i$，$V_i=\{r\le |x|<2r\}$，$i\ge0$，置
$$
 T_i=\sum_{x\in V_i} I_x,\qquad d_i=\sum_{V_i}G^2,\qquad
 B_{-1}=1,\quad B_i=1+\sum_{k=0}^i d_k=\mathcal B_{2^{i+1}-1}.
$$
记 $\bar d_j=\sum_{k=\max(0,j-4)}^j d_k$。由 $g(|x|_1)\le G(x)\le g(|x|)$，$\mathcal B_{2R}\le C\mathcal B_R$。具体地，外球中的每个格点按坐标绝对值除以六向下取整并还原符号，所得点的一范数至多为原最大范数，重数有绝对上界。相同的径向比较在 $R=2^j,\ j\ge4$ 时还给 $R^3 g(R/2)^2\le C\bar d_j$，只需取 $R/16\le|x|<R/8$。

由 (4)、(5)、独立性和 $2^i\le L$，
$$
 \mathbf E T_i^2\le C\sum_{x,y\in V_i}G(x-y)^2(G(x)^2+G(y)^2)
                      \le C' d_i B_i .                             \tag{6}
$$
在 $r=2^i, R=2^j\le L, j\ge i+4$ 时，还有
$$
             \operatorname{Cov}(T_i,T_j)
                   \le C\sqrt{r/R}\,d_i\bar d_j .                  \tag{7}
$$
确实，$x\in V_i,y\in V_j$ 时，由[单点预测 (6)](../continuity/prediction.md)，
$G(y)/G(x)\le g(R)/g(6r)\le C r/R$。两条链各自使用 (5)，得到
$$
 \mathbf E I_x I_y\le
       G(x)^2G(x-y)^2 H(y)(1+C\sqrt{r/R}).
$$
固定 $x$，在 $y$ 和中平移 $-x$。平移前后两壳的对称差至多 $C rR^2$ 个点，均在距原点至少 $R/2$ 处，故核平方和的误差至多 $C(r/R)\bar d_j$。由 (4)，$|H(y+x)-H(x)H(y)|\le Cr/L$，权的改变再付 $C(r/R)d_j$。从而
$$
 \sum_{y\in V_j} G(x-y)^2H(y)
 \le H(x)\sum_{y\in V_j} G(y)^2 H(y)+C(r/R)\bar d_j .
$$
代回以 (5) 减去乘积主项再求和，得到 (7)。这里只需要协方差的上界。

## 按泡图增量加权

令
$$
 \lambda_i=\frac{\log B_i-\log B_{i-1}}{d_i},\qquad
 Z_{m,n}=\sum_{i=m}^n\lambda_i T_i,\qquad
 h_{m,n}=\log(B_n/B_{m-1}) .
$$
由固定倍增，$1/B_i\le\lambda_i\le C/B_i$。对任意 $0\le m\le n$、$2^n\le L$，
$$
 \boxed{\qquad |\mathbf E Z_{m,n}-h_{m,n}|\le C,\qquad
             \operatorname{Var} Z_{m,n}\le C h_{m,n}.\qquad}       \tag{8}
$$
第一式由 (4)–(5) 与 $\sum_{i\le n}2^i/L\le2$，双无穷远端时误差为零。第二式中相距至多三个指标的项由 Cauchy–Schwarz 和 (6) 求和，至多 $C\sum_{i=m}^n d_i/B_i$。远项按 (7) 至多
$$
 C\sum_{i=m}^n\frac{d_i}{B_i}
    \sum_{j=i+4}^n 2^{-(j-i)/2}\frac{\bar d_j}{B_j}
       \le C' h_{m,n} .
$$
这说明即使 $d_i/B_i$ 很小，仍可累积整个对数增量。

令 $R_n=2^{n+1}-1$。取 $0<t<1/2$，只需考虑 $t B_n\ge1$，否则共同起点已排除低分。选最小 $m\ge0$ 使 $B_m\ge \sqrt t B_n$。则 $h_{m,n}\ge\tfrac12\log(1/t)$，而在 $N_{R_n}\le t B_n$ 上，
$$
       Z_{m,n}\le C N_{R_n}/B_m\le C\sqrt t .
$$
故 (8) 与切比雪夫给第一项低尾，$t$ 未充分小时放大常数。上尾直接对整球使用 (6) 的点对求和，得 $\mathbf E N_{R_n}^2\le C B_n^2$。一般 $R\le L$ 的下尾取不超过它的最大 $R_n$，用固定倍增并将 $t$ 放大常数倍。上尾同样直接对整球求和。此即 (1)。

当两条链的远端都趋于无穷，$\mathcal B_R\to\infty$ 由[临界反射](../os/reflection.md)。取最小 $R(k)$ 使 $\mathcal B_{R(k)}\ge\exp(k^2)$，固定倍增使 $\log\mathcal B_{R(k)}=k^2+O(1)$。固定 $\epsilon>0$，在 (1) 用 $t=\mathcal B_{R(k)}^{-\epsilon}$，两侧误差对 $k$ 可和。由 Borel–Cantelli、可数取 $\epsilon\downarrow0$、在相邻 $R(k)$ 间单调夹逼，得到 (2)。

## 普通链能沿用的部分

[发散势文](densityescape.md)中，有限正削弱和固定背景的长腿极限、重配链的前缀后二访及双换根判据也无需 Wick 反设。长腿极限第一式仅用本页单端唯一性。该文 (4) 第二式中两远点绝对误差为 $O(G(z)G(w))$。设 $m=\min(|z|,|w|)$，$M=\max(|z|,|w|)$。若 $M\le2m$，由零红外振幅和 $G(z-w)\gtrsim M^{-2}$ 即得相对误差趋零。若 $M>2m$，由 (3) 的单步界沿至多 $3m$ 步求和，长点与两点差的 $G$ 值相差至多 $C m M^{-2}$，故长点的 $G$ 值除以 $G(z-w)$ 至多 $1+C m$。再乘短点的 $o(1/m)$ 即可。

若 $\limsup_{|b|\to\infty}K(b)/G(b)^2>0$，普通链的前缀后界及两条普通链反复相遇同样无需 Wick 反设。取 $b_j$ 使 $K(b_j)\ge\kappa G(b_j)^2$。对每个固定 $z$，在该文普通一访下界中改取 $b=b_j+z$，则 $K(z-b)=K(b_j)$。先固定足够远的 $z$，再令 $j\to\infty$，由本页 (3) 和有限削弱导数界可用原证明的 Gram 下界。单端唯一性保证按 $z$ 重新选远端给出同一极限。访问时间截断只用红外振幅为零。因此该文 (5) 及两探针反复相遇的鞅证明均适用。

本页 (1)–(2) 的定量结论针对两条独立的单荷加真空重配链。尚未把它们的相遇概率传给同一双流中的四阶亏损，也没有由此推出 $\mathcal B_R\lesssim X_R^2/R^3$。对实际镜面根调用[根迹密度](rootdensity.md)时仍使用该文的 Wick 反设。
