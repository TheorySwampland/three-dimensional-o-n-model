# 按球估计开路访问与横向质量的上极限

在三维最近邻 XY 模型的 $\beta=\beta_\chi$ 处取自由穷竭，沿用[重访估计](repeated.md)的记号。零场点积记为 $G(x)$，$g(r)=G(r e_1)$，
$$
 Q_r=[-r,r]^3\cap\mathbb Z^3,\qquad X_r=\sum_{Q_r}G(x),\qquad
 Y_r=\sum_{x\in Q_r,\ x_1=0}G(x).
$$
齐次正场 $h$ 沿第一自旋分量，$M$ 是磁化，$\chi=M/h$，$m$ 是横向二点函数沿第一坐标的指数质量，$A=1+\chi m$。

## 结论

无须预设临界指数，对每个 $p<16/25$，
$$
 \boxed{\displaystyle
 \limsup_{h\downarrow0} M(h)^p\,\chi_T(h)m_T(h)=+\infty.}                \tag{1}
$$
与[按点计重访](repeated.md)相比，关键在于半径 $b$ 的球内，按当前磁化加权的总访问数可以用 $X_b$ 加上对数损失控制。近似最不利的幂次出现在单层磁化率增长指数为 $4/7$ 时。这里只把指数用作迭代上界。

具体的估计如下。若 $1/2\le\alpha<1$ 且 $g(r)\le C_\alpha(1+r)^{-2+\alpha}$，则充分小的 $h>0$ 下，只要
$m A^{1/\alpha}\le1/8$，对所有整数 $R\ge1$ 都有
$$
 \boxed{\displaystyle
 Y_R\le C\left[R^2M^2+
       A^{\,3-1/\alpha}\big(\log(2+A)\big)^3\right].}                    \tag{2}
$$
常数可依赖 $\alpha,C_\alpha,\beta_\chi$。在 $\alpha=1$ 时，已有[全格的初始估计 (2)](repeated.md)，第二项换成 $A^2\log(2+A+R)$ 即可。

## 给定进入状态的球内访问

在大自由盒内从原点运行[吸收过程](absorption.md)。写 $a^n$ 为进入第 $n$ 步时的参数，$z_n$ 为当前位置，$\mathcal F_n$ 为决定本步是否吸收之前的历史。当前边、场分别为 $\beta a_v^n a_w^n$ 和 $h a_v^n$，相应磁化和横向核记作 $m_{a^n}$ 和 $K_{a^n}$。定义
$$
 \ell_n=m_{a^n}(z_n)/M\in(0,1]
$$
于每个仍存活的时刻。终点记为 $Z$。

令 $B=x+Q_d$ 与大盒相交，$d\ge1$。任取存活时刻 $n$，若 $z_n\in B$，则
$$
 \mathbb E\!\left[\sum_{j\ge n}\mathbf1_{\{z_j\in B\}}
              \,\middle|\,\mathcal F_n\right]
 \le \delta^{-1}\Pr(Z\in B\mid\mathcal F_n)
 \le \frac{C X_{2d}}{\ell_n},\qquad
 \delta=(1+6\beta\chi)^{-1}.                                             \tag{3}
$$
所有时刻求和仅计真实访问，包括末次。第一步是逐次使用立即吸收的下界 $\delta$，再用塔性质。第二步用条件终点律
$h a_y^n K_{a^n}(z_n,y)/m_{a^n}(z_n)$，以及横向核随场下降和零场增边给出的 $2K_{a^n}(z_n,y)\le G(y-z_n)$。这些式子允许可选的入球时刻，允许此时按已知信息指定 $B$。

固定 $s\in(0,1]$。只计 $z_j\in B$ 且 $\ell_j\ge s$ 的访问。每次在这样的时刻，条件于当前历史，未来再有至少
$L=\lceil 2 C X_{2d}/s\rceil$ 次这样访问的概率至多 $1/2$。在首次、首次以后的第 $L$ 次、再以后的第 $L$ 次依次使用 (3) 和 Markov 不等式，得到从任意指定时刻起的条件尾
$$
 \Pr\!\left(\#\{j\ge n:z_j\in B,\ \ell_j\ge s\}>lL
         \,\middle|\,\mathcal F_n\right)\le 2^{-l}
 \qquad(l=1,2,\ldots).                                                   \tag{4}
$$
如果当前状态还不满足条件，就从第一次满足时开始。这里用的是未来访问的次数，不需要对两次进入之间离球多久作出估计。

## 同一个首达记录上的全部球

取 $J=\lfloor1/m\rfloor$，取二进整数 $b$ 满足
$A^{1/\alpha}\le b<2 A^{1/\alpha}$，所以 $b\le J$。按[全程远层选择](repeated.md)取充分远的第 $t$ 层和大自由盒，记
$H=\chi^{-1}\sum_{y_1\ge t}K_h(0,y)$。抵达该层且首达点 $i$ 离盒壁足够远的事件 $E$ 满足 $\Pr(E)\ge H/2$，并有
$$
 \Pr(Z_1=t)\le C m H,\qquad
 \mathbb E V_{t-k}\le C A H\quad (0\le k\le J),                          \tag{5}
$$
其中 $V_l$ 计全程在第 $l$ 层的访问次数。离壁裕量先按 $R$ 选到未削弱的零场贴片和至少为 $Y_R-1$。再取足够大的自由盒确保以上性质。以下 $\tau$ 是首次抵达第 $t$ 层的时刻，$k_n=t-(z_n)_1$ 在 $n<\tau$ 时为正整数。

记 $U=\log(2+A)$。除去总概率至多 $H/16$ 的事件，所有二进 $1\le r\le b$ 同时满足
$$
 \sum_{n<\tau:\,|z_n-i|_\infty\le r}\ell_n\le C X_{4r} U^2
 \qquad\text{在 } E \text{ 上}.                                          \tag{6}
$$
为证明此式，先由 (5) 将 $1\le k_n\le b$ 的总访问数截在 $C_0 A b$，使坏概率至多 $H/32$。考虑所有这样的候选时刻 $n$。给定 $\mathcal F_n$，对每个二进 $r\le b$ 用 (4) 于以 $z_n$ 为心的半径 $2r$ 盒。取 $s=2^{-j}$，$0\le j\le j_*$，令 $j_*$ 是使 $2^{-j_*}\le1/(C_0 A b)$ 的最小非负整数。取 $l=\lceil C_1 U\rceil$。候选时刻的期望数至多 $C A b H$，半径和阈值对的个数至多 $C U^2$。因此在不预知 $i$ 时对所有候选作条件并界，坏事件总概率至多
$$
 C A b H U^2\, 2^{-\lceil C_1 U\rceil}\le H/32
$$
只需取固定的 $C_1$ 足够大。这里候选条件只看时刻 $n$ 的历史，未对 $E$ 或访问总数截断作条件化。

现在若 $i+Q_r$ 在 $\tau$ 前被访问，取其中第一次访问的时刻 $n$。它必为候选，且整个球包含在 $z_n+Q_{2r}$ 内。所有 $\ell_j<2^{-j_*}$ 的访问贡献之和至多一，其余按上述二进阈值分组，每组至多贡献 $C X_{4r} U$。求和即得 (6)。

## 核的累计损失

由 $G(x)\le g(|x|_\infty)$ 和假设，$X_{4r}\le C r^{1+\alpha}$。按球壳求和，(6) 给出
$$
 \sum_{n<\tau:\,|z_n-i|_\infty\le b}\ell_n G(i-z_n)
 \le C U^2 \sum_{r\le b,\ r\ {\rm 二进}}r^{-1+2\alpha}
 \le C U^3 b^{-1+2\alpha}.                                               \tag{7}
$$
对 $1\le k_n\le b$ 且距离大于 $b$ 的部分，使用上述近层总数截断，贡献至多 $C A b^{-1+\alpha}$。对于 $b<k_n\le J$，由 (5) 和 Markov 不等式，再丢弃至多 $H/32$ 的概率，贡献同样至多 $C A b^{-1+\alpha}$。对于 $k_n>J$，由[远层返回次数估计 (9)](repeated.md)，在每个 $B=2^jJ$ 到 $2B$ 的时间带内同时至多有 $C\chi[mB+\log(2+A)+j]$ 次访问，代价至多 $H/32$。乘 $C B^{-2+\alpha}$ 求和，贡献至多 $C U A J^{-1+\alpha}$，这里用 $\alpha<1$。因为 $b\asymp A^{1/\alpha}$，合并得
$$
 \sum_{n<\tau}\ell_n G(i-z_n)\le C U^3 A^{2-1/\alpha}.                   \tag{8}
$$

由 (5) 和非负鞅最大不等式，除去至多 $H/8$ 的事件，可在每一步同时要求
$\Pr(Z_1=t\mid\mathcal F_n)\le C m$。各次丢弃的总概率小于 $\Pr(E)$，故存在满足所有条件的首达记录。取 $S=(i+Q_R)\cap\{y_1=t\}$。从起点到 $\tau$ 时刻，整个第 $t$ 层尚未削弱，所以
$$
 \sum_{y\in S} K_{a^n}(z_n,y)
 \le \ell_n\chi\Pr(Z_1=t\mid\mathcal F_n)
 \le C\ell_n A.
$$
如[重访估计](repeated.md)末段，初始时刻有
$Y_R-1\le C R^2 M^2+2\sum_{y\in S}K_{\mathbf1}(i,y)$。逐步用[单点损失 (3)](deletion.md)及零场增边，得
$$
 Y_R\le 1+C R^2 M^2+C A\left(1+\sum_{n<\tau}\ell_n G(i-z_n)\right).
$$
代入 (8) 即证 (2)。

## 幂次迭代

若有 $0<p<16/25$ 使所有小场上 $A\le C M^{-p}$，则由[磁化下界](../lee/transverse.md)知 $\chi\ge c M^{-2}$。因此对每个 $1/2\le\alpha\le1$ 都有 $m A^{1/\alpha}\le C M^{2-3p}\to0$。

从 $\alpha=1$ 的红外上界出发。在任一已知的上界指数 $\alpha\in[1/2,1]$ 处，置
$$
 d=p(3-1/\alpha),\qquad F(\alpha)=\frac{2d}{2+d}.
$$
用 (2) 或 $\alpha=1$ 的初始估计，给每个充分大的 $R$ 选 $M=R^{-2/(2+d)}$。该选择可行，因为 $M$ 连续且 $M\to0$。有 $Y_R\le C R^{F(\alpha)}\log^3(2R)$，由 $Y_R\ge cR^2 g(R)$，每个严格大于 $F(\alpha)$ 的指数都可用于下一步。条件 $F(\alpha)<\alpha$ 等价于
$$
 p<\frac{2\alpha^2}{(2-\alpha)(3\alpha-1)}.
$$
在 $[1/2,1]$ 上右侧最小值为 $16/25$，出现在 $4/7$。故当前指数与 $F(\alpha)$ 的平均数给出一次统一正量的下降。在有限次后会得到严格小于 $1/2$ 的指数，这与[镜面折叠的结果](../os/reflection.md) $Y_R\ge c\sqrt R$ 矛盾。这就证明了 (1)。

当前结论仍沿场强子列，且三次压强需要的下界 $\chi m\gtrsim(\chi M)^{2/3}$ 依赖于 $\chi$ 的实际大小。本文尚未得到这个界。
