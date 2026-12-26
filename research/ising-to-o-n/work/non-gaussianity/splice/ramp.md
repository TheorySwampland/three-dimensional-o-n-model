# 逐点留一的精确坐标梯度与符号预测

**研究推导，待复核。** 用[割上的方向与内部振幅](../onset/radius.md)的一组磁窗。以下把割内的一小部分格点改用低方差可见坐标观测，余下格点仍然精确给出。用[移动噪声带](../../../../phase-diagram/work/contraction/ramp.md)的方差微分，另在每点单独比较两类观测，得到**全部内点**的同一梯度预算。这样原来少一项预算的内部振幅也已包括在内。还要估计留下的符号预测与未观察平面的二点之积。

## 模型与报告

三维零场最近邻单位球面，任意固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[周期极限态](../../continuity/sphere.md)，先热力学后格距。取[宽二荷纪录](../twoplane/regular.md)，指数 $3/2<\rho<2$，不要求 W。令
$$
 V=(s^1,\ldots,s^{N-2}),\qquad X=s^1,\quad Z=s^{N-1},\quad
 g_R=\langle s_0\cdot s_{Re_1}\rangle,\qquad L=\log(2+R).
$$
取非负光滑概率窗 $f$ 支在以零为中心的半径 $c_0 R/2$ 盒上，用相应格点概率，令 $U=s(f)/\sqrt{g_R}$。这里用体窗。取 $r\in[c_0R,2c_0R]$ Lebesgue 均匀，$c_0$ 为充分小的固定常数，
$$
 S=S_r=\{i:\ell_i=|i+Re_1|_\infty\le r\},\qquad
 d_i=1+r-\ell_i\quad (i\in S).
$$
各点预先独立选 $\varepsilon_i\in\{0,1\}$，取一的概率为小常数 $p_0>0$。给出 $S$ 内全部 $\varepsilon_i$ 以及
$$
 Y_i=V_i+\sqrt{\tau_i}\,\xi_i,\qquad
 \tau_i=\varepsilon_i L^{-16}
                  \left(1-\frac{\log d_i}{2L}\right),
$$
各 $\xi_i$ 是独立标准高斯，与选点、自旋独立。设 $\mathcal F$ 是这些读数，按固定的 $r$ 计算
$$
 H=\mathbb E[U^1\mid\mathcal F],\qquad
 T_i=\mathbb E[Z_i U^{N-1}\mid\mathcal F] .
$$
下文 $\operatorname{Av}$ 平均 $r$，$\mathbb E$ 包括选点。偏导固定其它所有报告和掩膜，精确坐标在开单位球内求导。

## 全部梯度

有
$$
 \boxed{\qquad
 c\le \operatorname{Av}\mathbb E H^2\le C,\qquad
 \operatorname{Av}\sum_{i\in S}d_i^{-1}\mathbb E|\nabla_{Y_i}H|^2
                      \le C L^{21}/R .
 \qquad}                                                           \tag{1}
$$
第一项由中心附近同尺度的第一可见轴体积线性预测。轴值在固定比例小邻域内的下界和盒内上界见[两端估计](../twoplane/average.md)，噪声在该定标下的方差至多 $C/(R^3 g_R)$。

固定掩膜，令 $r$ 增大。新收进一层时信息只增，在层间由方差微分有
$$
 \frac{d}{dr}\mathbb E[H^2\mid\varepsilon]
      =\frac1{2L^{17}}
          \sum_{\varepsilon_i=1,\,i\in S}
                       d_i^{-1}\mathbb E[|\nabla_{Y_i}H|^2\mid\varepsilon] .
                                                                    \tag{2}
$$
确实固定其余读数，分子和分母对该方差都满足半热方程，微分分子平方除以分母的积分并分部即得。真实信号有界，固定 $R$ 时可逐项计算。故 (1) 的第二式在噪声点上成立且对数只需十七次。

### 逐点比较

固定 $i$，先给出全部其它报告和其余掩膜。$V_i$ 的条件密度 $\pi$ 相对开单位球的均匀概率上下有固定正界。确实余维二时投影先验即此均匀律，局部作用一致有界。写
$$
 k(v)=\mathbb E[U^1\mid V_i=v,\text{ 其它报告}],\quad
 W=V_i+\sqrt{\tau}\,\xi_i,\quad
 h(W)=\mathbb E[k(V_i)\mid W],\qquad L^{-16}/2\le\tau\le L^{-16}.
$$
对任意固定 $A>0$，有一致的
$$
       \int|\nabla k|^2d\pi\le
                   C_A L^4\,\mathbb E|\nabla h(W)|^2+O_A(R^{-A}).
                                                                    \tag{3}
$$

先说明 $k$ 及一阶导数都能用同一份总次数 $n=O_A(L)$ 的多项式 $P$ 及其导数逼近，误差 $O_A(R^{-A})$。去掉 $i$ 的星，按其它报告后的概率积分。再接星并在 $i$ 的隐平面上取圆周平均，接入的因子是
$$
 e^{v\cdot b}
     \sum_{l\ge0}\frac{[(1-v\cdot v)|c|^2/4]^l}{(l!)^2},
$$
$b,c$ 是邻场在可见块、隐平面的投影，模一致有界。因 $i$ 不在目标支撑，插入 $U^1$ 的积分 $B$ 和不插入的 $D$ 都整，在固定半径四的复多圆盘上一致为 $O(R)$、$O(1)$，用 $g_R\gtrsim R^{-2}$。在实球上 $0<c_1\le D\le C_1$。以
$$
             C_1^{-1}B\sum_{j=0}^{\lceil C_A L\rceil}
                                              (1-D/C_1)^j
$$
逼近 $k=B/D$，在实球上一阶也有指数精度。它在复多圆盘上至多为 $R^{O_A(1)}$，再将 Taylor 级数截到充分大的 $C_A' L$ 阶即可。

球上任一次数至多 $n\ge1$ 的多项式有
$$
            \|\nabla P\|_{L^2(\pi)}\le C n^2\|P\|_{L^2(\pi)} .
$$
只须用体积测度。沿每个坐标方向在整条弦 $[-a,a]$ 上作 Legendre 展开，有
$\int(a^2-t^2)|P'|^2\le n(n+1)\int |P|^2$，来自 Legendre 微分方程。因此全球带权 $1-|v|^2$ 的梯度平方可控。对每根半径上任一次数至多 $n$ 的 $Q$，在 $[1/2,1]$ 上再用 Legendre 展开和标准 Legendre 多项式的模至多一，得 $\sup|Q|^2\le C n^2\int_{1/2}^1 |Q|^2$。故距边界小于 $c/n^2$ 的球壳只占每个梯度分量平方积分的至多一半，取 $c$ 足够小即得所需比较。

迭代此估计并减掉常数，对 $\xi_i$ 的高斯矩用 Taylor 展开可得
$$
 \|P(W)-P(V_i)\|_2
      \le\sum_{l=1}^n\frac{(C n^2\sqrt{l\tau})^l}{l!}
                 \|P(V_i)-\mathbb E P(V_i)\|_2
      \le C n^2\sqrt{\tau}\,\sqrt{\operatorname{Var}P(V_i)}.
$$
因此以 $P(W)$ 作估计，$\|k(V_i)-h(W)\|_2$ 至多为
$o(1)\sqrt{\operatorname{Var}k(V_i)}+O_A(R^{-A})$。全方差公式给
$\operatorname{Var}k(V_i)\le2\operatorname{Var}h(W)+O_A(R^{-2A})$。
对 $h$ 用球与高斯的 Poincaré 不等式，得 $\operatorname{Var}h(W)\le C\mathbb E|\nabla h(W)|^2$。球上的版本只需比较均匀律，取独立两点，沿线段作差再平方，在线段的前半、后半分别固定终点、起点作线性换元，Jacobi 代价有界。最后将球上多项式的梯度估计用于 $P-\mathbb E P(V_i)$ 即得 (3)。

因为 $\varepsilon_i$ 与其它所有报告独立，(3) 恰是 $\varepsilon_i=0$ 时的梯度平方同 $\varepsilon_i=1$ 时的比较。在 (2) 上逐点补齐并取足够大的 $A$，证得 (1)。这一证明也容许 $p_0$ 随尺度变化，只需将第二项的上界乘 $1/p_0$。

## 分组与翻号

在 $S$ 内将每个噪声点与它所有在 $S$ 内的邻点并为一组，取传递闭包；其余点各自一组。组碰到 $S$ 的内边界时称为边界组。对任何内部组，可同时翻转本组全部 $Y_i$ 的第一分量。这样做时
$$
         H,\ T_j\ (j\in S)\quad\text{不变} .
$$
在给定精确坐标后的积分中，对本组的噪声点实际可见坐标也作同样变换。每条接到噪声点的边都在组内。跨组边两端的可见坐标均精确，变化的可见作用是常数，故与分母相消。相同的理由适用于 $T_j$，因为其中两轴只在隐平面。

对每个内部组按固定规则选一个代表点，$\sigma_C$ 为该点报告第一分量的符号。给出 $\mathcal F$ 中除这些整体符号以外的资料 $\mathcal I$，其条件律为
$$
   \Pr(\sigma\mid\mathcal I)\ \propto\
     \exp\left(\beta_*\!
       \sum_{\substack{i\sim j,\ i,j\in S\\ C(i)\ne C(j)}}
              \bar Y_i^1 \bar Y_j^1 \sigma_{C(i)}\sigma_{C(j)}\right).
                                                                    \tag{4}
$$
这里 $C(i)$ 是所在组，边界组符号固定为一，$\bar Y_i^1=Y_i^1\sigma_{C(i)}$。求和每条无向边一次。上式来自刚才不相消的跨组常数。两组之间的合并强度允许为负。若取足够小的固定 $p_0$，除任意负幂例外，各组直径为 $O(L)$。确实同组噪声点在距二以内邻接的图中连通，出现一条自避链的概率用每步的有界选择数乘 $p_0$ 即可。

令 $m_i=\mathbb E[\sigma_{C(i)}\mid\mathcal I]$。则
$$
 \boxed{\qquad
      \operatorname{Av}\sum_{i\in S} d_i\,
                     \mathbb E[T_i^2 m_i^2]\ge c R/L^{21}.
 \qquad}                                                            \tag{5}
$$
确实同时旋转 $X,Z$，取 $X'=Z,\ Z'=-X$，噪声不转。对 $H U^{N-1}$ 微分给
$$
       \mathbb E H^2=\sum_{i\in S}
                         \mathbb E[T_i\,\partial_{Y_i^1}H] .
$$
在精确点由单点表示的导数有界，在低方差点可用条件协方差除以方差，均可在固定 $R$ 下微分。乘子 $T_i$ 非负，给定全格可见坐标后用隐平面铁磁圆周的二点非负即可。$\sigma_{C(i)}\partial_{Y_i^1}H$ 是 $\mathcal I$ 可测的。故右边可先以条件均值 $m_i$ 替换翻号符号，再对读数、半径和地点同时作 Cauchy 并用 (1)，即得 (5)。

## 需要在哪些深度改进

由[未读平面的两个矩](../../../../phase-diagram/work/contraction/projection.md#未读平面的矩)，这里
$$
                   \mathbb E T_i^2\le C g_R^{2/3}.
$$
确实一阶至多 $C\sqrt{g_R}$，四阶至多 $C g_R$，内盒与目标窗相隔固定比例。$T_i$ 是全格可见坐标下相应二点的条件均值。因而深度不超过 $D$ 的各项在 (5) 中至多 $C R^2 D^2 g_R^{2/3}$。

例如设某列有 $g_R\le R^{-\lambda}$，$9/5<\lambda<2$。任取 $0<\delta<\lambda/3-1/2$。必有二进数 $D\in[R^\delta,R]$ 使
$$
 \frac{1}{R^2 D}\operatorname{Av}\!\!\sum_{D\le d_i<2D}
      \mathbb E[T_i^2 m_i^2]
             \gtrsim \frac{1}{R D^2 L^{22}} .
$$
左边不能在这些深度一致小于 $R^{o(1)}g_R^{2/3}D^{-\lambda}$，因为 $1-2\lambda/3+2-\lambda<0$。若改为 $p_0=R^{-\epsilon}$，只在 (5) 及最后一式右边补乘 $R^{-\epsilon}$，取足够小的固定 $\epsilon>0$ 仍有同一推论，此时各组直径在任意负幂例外以外只需固定常数。还可将 $\lambda$ 换成不同的深度幂 $\gamma$，只需 $\gamma>3-2\lambda/3$ 且 $\lambda>3/2$，其中 $\delta$ 与掩膜代价照此再选。

这里给出的是联合二次矩的必要条件。尚未得到这一类深度上界。直接只控制未观察平面的二点，会丢掉内部符号的代价。即使另有 $m_i$ 的无权二次矩估计，也要注意它与 $T_i$ 读的是同一表。
