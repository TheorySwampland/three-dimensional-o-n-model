# 全质量轴上每个有旋窗的严格响应

**研究推导，待复核。** 使用[真实质量改权](../gauge/thermal.md)、[回到有隙区](../gauge/return.md)及[压强可微点唯一性](../gauge/unique.md)。下文对任意齐次质量的任一周期聚点成立，即使该点压强不可微也适用。要点是将某个局部一阶量为零的假设，传给任意大的有限区域上的实轴改权。再用已知的有隙区比较，不要求所研究的质量本身有隙。

## 结论

取固定 GG 处方、$\kappa>0$、所需的充分小 $d,e>0$，$\epsilon=d5^{-N}$。真实细格作用在同一中心上加 $\frac12 t_N\epsilon^2\sum\rho_x^2$，$t_N\to t\in\mathbb R$。先逐层取周期热力学聚点再去格距。$\mathbb P$ 表所得任一联合聚点，$T$ 取共同的中心，$Y$ 按动能归一，单位磁通 $J=eY/(2\pi)$。给定非空实质量紧段 $I$，以及实 $L^2$ 向量窗的非空紧集 $\mathcal K$，其中
$$
                        P_T h\ne0\qquad(h\in\mathcal K)
$$
指到横向场的投影。可以只取一窗，无需光滑或紧支。记
$$
     Q_{\mathbb P}(h)=\mathbb E_{\mathbb P}Y(h)^2,\qquad
     Z_{\mathbb P}(h)=\mathbb E_{\mathbb P}\cos Y(h) .
$$
则存在同一个有限物理方盒 $B$ 和 $c>0$ 使一切 $t\in I$、$\mathbb P$ 及 $h\in\mathcal K$ 满足
$$
  \boxed{\begin{aligned}
        -\operatorname{Cov}_{\mathbb P}(Y(h)^2,T(\mathbf1_B))&\ge c,\\
          \operatorname{Cov}_{\mathbb P}(\cos Y(h),T(\mathbf1_B))&\ge c .
  \end{aligned}}                                                     \tag{1}
$$
可以把 $\mathbf1_B$ 换成任一大于等于它的非负有界紧支窗。给每个 $s<t$ 任取对应的两份周期聚点 $\mathbb P_s,\mathbb P_t$，包括极限单侧律。于是
$$
 \boxed{\begin{aligned}
           Q_{\mathbb P_t}(h)-Q_{\mathbb P_s}(h)&\ge c_I (t-s),\\
           Z_{\mathbb P_s}(h)-Z_{\mathbb P_t}(h)&\ge c_I (t-s),
                  \qquad s,t\in I,\quad h\in\mathcal K .
 \end{aligned}}                                                      \tag{2}
$$
常数允许依赖 $\mathcal K,\kappa,d,e$。这两项为单侧增量界，未断言每份曲线没有跳跃。另有每个紧段上的**压强强凸性**
$$
          \boxed{\qquad P(t)-c'_I t^2/2\text{ 在 }I\text{ 上凸。}\qquad}
                                                                    \tag{3}
$$
这里 $P$ 是[仿射减除的全轴压强](../diagonal/bulk.md)。特别没有开区间能维持不变的平均标量密度或某一有旋磁通窗的二点值。

## 径向序识别零响应

先取固定 $h$。令 $D=Y(h)^2$ 或 $1-\cos Y(h)$。二者非负。有限格中给定全部模长后，
$$
                  d(\rho)=\mathbb E[D\mid\rho]
$$
随每一 $\rho_i$ 不增。余弦情形见[逐键单调性](../gauge/return.md#径向序给联合比较)，二次矩由 $2(1-\cos(uY(h)))/u^2$ 在 $u\to0$ 的极限得到。条件核在选定的源下只依赖模长，与标量的单点质量无关。由[径向 FKG 格条件](../gauge/limit.md#热场的全律)，任意有限盒 $B$ 中的 $W=T(\mathbf1_B)$ 在以 $D$ 偏置后的边缘律受原律随机上控。也就是对每个有界连续不减函数 $F$，
$$
               \mathbb E[D F(W)]\le(\mathbb E D)\mathbb E F(W).
                                                                    \tag{4}
$$
先在有限格取共同中心的 $T_N$。该插入的系数非负，减去常数不动单调性。按[联合紧性及指数界](../gauge/thermal.md#结论)传两次极限，先用光滑磁通窗，随后按 $L^2$ 逼近。对有界盒指示函数使用格胞近似。整个论证也给 $\operatorname{Cov}(D,T(f))\le0$ 于任意非负有界紧支窗。

若 $\operatorname{Cov}(D,W)=0$，则
$$
                \mathbb E[D e^{z W}]
                       =(\mathbb E D)\mathbb E e^{z W}
                             \qquad(z\in\mathbb C).                  \tag{5}
$$
事实上 $\mathbb E D=0$ 时自动成立。否则将 (4) 中偏置边缘除以 $\mathbb E D$。两分布函数有序，且均值相同。其非负差的积分为零，故两律相同。由指数矩得到 (5)。这一步利用了条件于模长的序，单凭两个随机变量协方差为零没有此推论。

假设对每个离散半径的原点方盒都没有严格响应，则每个这样的盒都满足 (5)。对任意固定实 $\sigma$ 取 $z=(t-\sigma)/(2e)$。以原权改动盒内质量到 $\sigma$ 后的 $D$ 均值始终为原值。令方盒耗尽，由[有隙回归](../gauge/return.md#结论)，对所有受控的 $\sigma$ 都有
$$
                        \mathbb E_{\mathbb P} D=\mathbb E_\sigma D .
                                                                    \tag{6}
$$
这里先固定 $\sigma$ 再耗尽。磁通二次矩随此极限收敛，由所有改权律的同一次高斯上界。也就允许 $h$ 为一般 $L^2$ 窗。

## 在有隙区选两个不同的值

当 $\sigma\to-\infty$，受控质量的单流隙至少是 $\sqrt{(t_e^\diamond-\sigma)/(4\kappa)}$ 的固定正倍数，由[校准重标](../diagonal/crossover.md#结论)。[磁通谱](../gauge/spectrum.md#从法向读数取零横动量)的总质量至多一。因此对固定 $h\in L^2$，由支配收敛 $Q_\sigma(h)\to0$，且 $1-Z_\sigma(h)\to0$。

在中心质量 $\sigma=0$，质量谱非零，故每个所述 $h$ 的方差严格为正。再证 $1-Z_0(h)>0$。反设 $Y(h)$ 只取 $2\pi\mathbb Z$ 值。对固定单位向量 $n$，令 $g_s=\tau_{sn} h-h$。由平移不变性，$Y(g_s)$ 也只取这些值。于是
$$
           4\pi^2 Q_0(g_s)\le \mathbb E_0 Y(g_s)^4
                                     \le C\|P_T g_s\|_2^4 .          \tag{7}
$$
但 $Q_0(g_s)\ge c_h\|P_T g_s\|_2^2$ 对充分小 $s\ne0$ 成立。选一固定环带 $a\le |p|\le A$，$0<a<A<\infty$，上面 $\int|p\cdot n|^2|P_T\widehat h|^2>0$。故 $\|P_T g_s\|_2^2$ 在该环带的贡献至少 $c_h s^2$，在 $|p|<a$ 的贡献至多 $a^2s^2\|h\|_2^2$。$|p|\ge a$ 上谱乘子有固定正下界，证明了该估计。$\|P_T g_s\|_2$ 趋零但始终非零，违反 (7)。因此 (6) 对两个 $D$ 均不可能。

## 局部常数和全空间增量

取包含 $I$ 的一个稍大紧段。其所有允许周期聚点的集合在局部联合源收敛下紧。对变动质量取收敛子列，再由每层依次逼近有限个源得到同一极限点。矩的紧性与延拓用[实质量紧集上的估计](../gauge/thermal.md#从压强到全部紧支窗)。每个固定盒的 $-\operatorname{Cov}(D,W)$ 对此集合与 $\mathcal K$ 连续，且随盒增大不减。由上两节每个点在某个盒上严格为正，有限覆盖给共同盒及共同常数。这样得到 (1)。

对任一 $s$ 的聚点，局部升质量 $v\mathbf1_B$ 的 $D$ 响应在 $v=0$ 的斜率为 $-\operatorname{Cov}(D,W)/(2e)$。在固定实小段二阶导数一致有界，由 (5) 左右所用的同类指数矩及 Jensen 分母下界即可。故某个共同 $v_*>0$ 使 $0<v\le v_*$ 时此增量至少 $cv/(4e)$。在原格同时把全空间质量升到 $s+v$ 只会使 $D$ 期望更大。若 $P$ 在 $s+v$ 可微，沿给出 $s$ 的那一列比较后，该较大质量的聚点由[唯一性](../gauge/unique.md#结论)确定，故有上述斜率下界。要达到任意两个端点 $s<t$，可取中间分点均为可微点、网格小于 $v_*$ 的分割。最后一段的右端若为折点，先逼近到任意靠近它的可微点，再由右端聚点本身的实现列反向比较。送分点趋于右端，加总得到 (2)。

最后取一枚所述 $h$。由 (1)、Cauchy–Schwarz 及磁通四阶上界，
$$
            \operatorname{Var} T(\mathbf1_B)\ge c''>0
$$
在整个紧段上成立。在 $P$ 有二阶 Taylor 展开的点用[压强的方差上界 (6)](../gauge/thermal.md#导数作为正测度)，得
$$
                P''(t)\ge c''/(4e^2|B|).
$$
凸函数的二阶分布导数是非负测度，绝对连续部分的密度即几乎处处的二阶导数。奇异部分仍非负，所以此下界给出 (3)。本证明未由强凸推出压强处处可微。
