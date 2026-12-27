# 任意外角给出局部偏差时每个内切口都须有大配分比

**研究推导，待复核。** 三维最近邻 XY，$\beta_\chi$。用[几何分层的高阶预测](../centerstep/geometric.md)、[自由参考下的最后一层](../centerstep/infimum.md)及[全尺度曲率](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)。本页不要求[双切口反向](../centerstep/peel.md#设定)。记 $\pi$ 为全格自由态，$Q_r$ 为立方盒，$S_R=\partial Q_R$。以 $b_r$ 表仅删去 $Q_r$ 穿壁边的指数乘子，相对于 $\pi$ 归一为均值一。定义
$$
              V_{r,R}(y)=\pi(b_r\mid s_{S_R}=y).
$$
各有限表用连续版本。对固定的局部事件 $H$ 和 $\epsilon>0$，若给定 $S_R$ 的任意角表 $y$ 后
$$
              |\pi(H\mid s_{S_R}=y)-\pi(H)|\ge\epsilon ,
$$
则有 $c>0,r_0<\infty$，**对所有** $r_0\le r\le R/2$ 同时有
$$
             \boxed{\qquad
              \log V_{r,R}(y)\ge c(\log r)^{5/2}.
                    \qquad}                                     \tag{1}
$$
常数可依赖 $H,\epsilon$。因此对任意 Gibbs 态 $\eta\ne\pi$，
$$
           \boxed{\qquad
             \log L_\eta(Q_r)\ge c_\eta(\log r)^{5/2}
                  \qquad(r\ge r_\eta).
             \qquad}                                             \tag{2}
$$
$L_\eta$ 为[删点比](../radial/growth.md)。若 $\eta$ 极端，则在 $\eta$ 几乎每一份样本上，对所有充分大 $R$，同时对 (1) 的全部 $r$ 都有该下界。

## 单次预测

取 $t=\lfloor r/4\rfloor$，令 $q_r$ 为 $Q_r$ 上的自由律。取
$$
 A_t=\left\{x\in(\mathbb S^1)^{S_t}:
             |\pi(H\mid s_{S_t}=x)-\pi(H)|\ge\epsilon/2\right\}.
$$
取 $r$ 充分大使 $H$ 的支撑在 $Q_{t-1}$ 中。按[自由盒最后一层的矩](../centerstep/infimum.md#包含待测盒的所有自由参考)和[几何分层 (2)](../centerstep/geometric.md#可增长的预测阶数)，
$$
                         q_r(A_t)\le C e^{-c_1(\log r)^{5/2}} .
$$
这里检验仍减全格平均，核由给定 $S_t$ 后的分隔决定，不随外图改变。

给 $S_R=y$ 后 $A_t$ 的概率至少为 $\epsilon/2$，由再对 $S_t$ 取条件和局部事件有界。按[联合删边比较 (9)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)，
$$
       \pi(s_{S_t}\in dx,s_{S_R}\in dy)
               \le C q_r(s_{S_t}\in dx)\ V_{r,R}(y)\pi(s_{S_R}\in dy).
$$
仅删 $Q_r$ 的一圈出边。该圈到两个读数的余量都至少为固定倍的 $r$，按固定片数及全尺度曲率付费。两份角表的密度连续，故可对每个 $y$ 使用。两式合并得 (1)。

若 $\eta\ne\pi$，取 $H$ 使两态相差 $2\epsilon>0$。在每个充分大的 $R$，触发 (1) 的角表在 $\eta$ 下至少有 $\epsilon$ 的概率，由 DLR。又
$$
              E_\eta V_{r,R}= \eta(b_r)=L_\eta(Q_r).
$$
首等号因 $b_r$ 支于 $S_R$ 以内，第二个等号由于删穿壁边后内盒是共同自由图，再删掉全部内边的因子在两态抵消。取 $R=2r$ 即得 (2)。若 $\eta$ 极端，局部事件的外部条件均值依逆鞅和尾平凡几乎处处趋于 $\eta(H)$。此条件均值只需 $S_R$，故得逐样本结论。

## 仅对一枚平移后的孔

还有同一外角下的多处要求。若固定 $\delta>0$，对每个中心 $z$ 和每个 $r\le R/4$ 只要
$$
  z+Q_{2r}\subset Q_{R-1},\qquad
  |\pi(\tau_z H\mid s_{S_R}=y)-\pi(H)|\ge\delta ,
$$
其中 $\tau_z H$ 为事件平移，就有 (1) 对该孔成立，统一于 $z$。证明只平移内层和切口。若若干孔的二倍盒互离，单个结论并不表示删孔乘子的**联合**均值为单孔下界之积。
