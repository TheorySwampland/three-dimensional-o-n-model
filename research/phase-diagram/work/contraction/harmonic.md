# 先在条件角图上把实场谐波退回原点

研究推导，待复核。取[停场](stopping.md)的三维最近邻模型，任意固定 $N\ge3$，$m_*=0$，$\beta\in\mathcal D_N$。保留两轴 $X,Y$，$z_i=X_i+\mathrm iY_i$，其余全格坐标记作 $V$，$V$ 的**零场**律为 $P_0$。给定 $V$ 后，在角图上加 $t X_b$，非负表 $b$ 有限支撑，$t\ge0$。记
$$
 \begin{aligned}
      r_i&=|z_i|,\quad
      C_k(i,t)=\langle e^{\mathrm i k\theta_i}\rangle_{t,V},\quad
            k_i=\langle X_i X_b\rangle_0,\\
      U_i(t)&=\langle X_i\rangle_{t,V}/t
                =\langle Y_iY_b\rangle_{t,V},\quad
      U(t)=\sum b_i U_i(t) .
 \end{aligned}
$$
零点按连续延拓。这里 $k$ 是谐波次数，$k_i$ 是无条件的物理单轴核行。

## 固定振幅律的估计

对任意正整数 $k$，
$$
    \boxed{\quad
       \mathbb E_{P_0} [r_i^k C_k(i,t)]\le (t k_i)^k,\qquad
          \mathbb E_{P_0} C_k(i,t)\le C_{k,N,\beta}(t k_i)^k .
       \quad}                                                       \tag{1}
$$
因此在 $0<t\|b\|_\infty\le1$ 时，
$$
    \boxed{\qquad
      \mathbb E_{P_0}[-U'(t)]\le C t^{1/5}\sum_i k_i^{16/5},\qquad
      \mathbb E_{P_0} U_i(t)^4\le k_i^2/t^2 .
          \qquad}                                                  \tag{2}
$$
从而[停场平方界 (7)](stopping.md#三四分量)适用于**全部** $N\ge3$，即对该页的盒窗 $f$ 与任意格点 $j$ 有
$$
             \mathbb E K_V(j,f)^2\lesssim R^{-13/9}u^{14/9}.
                                                                    \tag{3}
$$
对这一改进无需控制似然。原来的[条件协方差方差界 (8)](stopping.md#全部外平面记录的协方差涨落)仍可另行使用。

## 同号腿的比较

在每张角图上，由[实场射线微分](../disorder/average.md#角模型的局部导数)中对任意同号单项式的证明，
$$
             t\partial_t C_k(i,t)\le k C_k(i,t) .
$$
也可在[两张源表的比值](../anisotropy/harmonic.md#改变场强的两个界)里把常量表换成 $b_j r_j$，比较 $k$ 个连续比值的乘积。于是
$$
      r_i^k C_k(i,t)\le
             \frac{(t/2)^k}{k!}
                  \langle z_i^k\bar z_b^k\rangle_{0,V} .           \tag{4}
$$
确实将 $C_k(i,t)/t^k$ 退回到零场，分母配分的常数项为一，分子第一次可能非零的项需要 $k$ 枚负腿，恰为右侧的系数。还有一种直接读法，把 $k$ 枚正腿分别走到场腿，余图的配分比随真实同向场增加而不增，见[选出贯穿迹 (3)](../neutrality/release.md#选出实际贯穿迹)。固定半径的自由角图均可这样计算，有限支撑场重权后送自由极限。

现在才用 $P_0$ 平均，(4) 右边的无场矩恰还原为 $N$ 分量的物理矩。由[真空同号抽对](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)，
$$
          \langle z_i^k\bar z_b^k\rangle_0
                   \le k!\langle z_i\bar z_b\rangle_0^k
                   =k!(2k_i)^k .
$$
这给 (1) 首式。给定其它半径，$C_k(i,t)$ 随 $r_i$ 不减，且在原零场中 $r_i\ge1/2$ 的条件概率有正底。第一条只用角图 Ginibre，第二条由单点条件密度的一致下界。因此单个半径的同向协方差不等式给次式。这里没有比较加场前后的整张振幅分布。

## 应用

[条件角模型的微分式](../disorder/average.md#微分后的路径传播)在每张表给
$$
       -U'(t)\le C t^{-3}
                     \sum_i C_3(i,t)^{4/5} C_4(i,t)^{1/5}.
$$
这里将端点半径并入场的点权，逐点场不超过一即可。对固定表先在自由盒计算，沿体积极限左侧的导数由有限窗重权连续得到，右边的单位谐波非负且随盒扩大不减。以 $P_0$ 平均，按 Hölder 及 (1) 得 (2) 首式。次式由角图双角比较
$\langle X_i\rangle_{t,V}^4\le r_i^2 C_2(i,t)$ 及 (1) 直接给出。

最后取[两盒的真实源](stopping.md#真实场与条件场)，$\max k_i\lesssim\alpha$ 且 $\sum k_i^{16/5}\lesssim\Delta$。原[二进分段](stopping.md#三四分量)只用 (2)、$\mathbb E U_i(t)\le k_i$ 和零场四阶矩，端点 $t_{**}=\Delta^{-5/6}$ 仍满足 $t_{**}\|b\|_\infty\le1$。故该证明和末尾的逐点平移直接给 (3)。当 $\Delta\ge1$ 时照旧用一次矩与无场四次矩插值。
