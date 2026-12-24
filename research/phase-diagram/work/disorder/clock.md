# 由零场荷二盒和选择易轴量

研究推导，待复核。取三维最近邻 XY 的自由穷竭，$\beta_\chi\le\beta\le\beta_c$，在指数中增加 $u\sum_i X_i^2$，$u>0$，不加一次场。各式的易轴读数取零场自由极限。以下写
$$
 z_i=e^{\mathrm i\theta_i},\quad X_i=\cos\theta_i,\quad
 Y_i=\sin\theta_i,\quad U_i=\cos(2\theta_i),\quad
 Q(u)=\langle U_o\rangle_u,\quad
 H_u(x,y)=\langle z_xz_y\rangle_u .
$$
记 $G(x)=\langle z_o\bar z_x\rangle_0$，$K(x)=\langle z_o^2\bar z_x^2\rangle_0$，$k(r)=K(r e_1)$，$B_R=[-R,R]^3\cap\mathbb Z^3$，$Y_R=\sum_{B_R}K$。$Y_i$ 的符号下标为点，$Y_R$ 的下标为整数半径。因余弦 Ginibre，不加一次场给出的各个余弦下界也适用于 $h=0+$。

## 自定长度上的下界

若 $u^2 |B_R|Y_R\le1$，则
$$
      \boxed{\qquad Q(u)\ge c u Y_R .\qquad}                         \tag{1}
$$
取满足条件的最大整数 $R=R(u)$，则
$$
  u^2 R^3 Y_R\asymp1,\qquad Q(u)\ge c u Y_R\asymp \sqrt{Y_R/R^3}.
                                                                    \tag{2}
$$
这里 $u$ 充分小。$R(u)$ 只读零场荷二核。由[荷二与一访的盒和](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)，$Y_R\to\infty$，所以 $R(u)=o(u^{-2/3})$。另一边 $K\le G^2$ 且 $G(x)\le C/(1+|x|)$，故 $R(u)\ge c u^{-1/2}$。若已知 $k(r)\asymp r^{-q}$，$2<q<3$，则 $Q(u)\gtrsim u^{q/(6-q)}$，无需普通核的匹配上界。

确实，任取有限点集 $D$，只在 $D$ 加 $u U_i/2$。用 $S_D=\sum_D U_i$。求导积分、再按 Ginibre 恢复全空间易轴，给
$$
     1\le \langle e^{u S_D/2}\rangle_0
                  \le\exp\big(u |D| Q(u)/2\big).
$$
分子插入 $\cos(\theta_x+\theta_y)$，幂次展开的每项非负。保留一次项，再按 Ginibre 恢复全空间易轴，得
$$
 H_u(x,y)\ge \frac u4 e^{-u |D|Q(u)/2}
            \sum_{v\in D}\langle z_x z_y\bar z_v^2\rangle_0 .       \tag{3}
$$
先在有限自由盒、其后送全空间即可。若 $Q(u)\ge uY_R$ 已无需证明，反之取 $D=B_R,\ x=y=o$，指数中绝对值至多 $1/2$，即得 (1)。由[同侧比较](../../../ising-to-o-n/work/embedding/association/harmonic-array.md#全部谐波的同侧比较)，$Y_{2R}\le C Y_R$，故最大半径给 (2)。

## 易轴区分两种方向的距离

下面估计固定两点在非零易轴下的差。取 $0<\lambda<3/2$，$D_0\ge1$ 固定。二进半径 $R=2^j$ 满足
$$
    \max_{0\le i\le j}2^{-\lambda(j-i)}2^{3i/2}\sqrt{k(2^i)}
              \le D_0 R^{3/2}\sqrt{k(R)}
$$
时称为合格，正是[有限普通桥](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)的条件。对所有合格半径，$R\le |x-y|_\infty\le2R$，一致有
$$
 \boxed{\begin{aligned}
     G(x-y)-2\langle Y_xY_y\rangle_u
       &\ge c G(x-y)\min\{1,u R^3\sqrt{k(R)}\},\\
     2\langle X_xX_y\rangle_u-G(x-y)
       &\ge G(x-y)-2\langle Y_xY_y\rangle_u .
 \end{aligned}}                                                    \tag{4}
$$
常数允许依赖于 $\lambda,D_0,\beta$。这里**不要求** (1) 的小量条件。第二行只需把点积用 Ginibre 降到无易轴的值。所以 $H_u(x,y)$ 也有首行右边的下界。

第一行使用有限自由图上的时间表示。以 $G_\Lambda$ 记零场各向同性点积。用 $\langle Y_xY_y\rangle_0$ 的配对展开抽一条桥，按单纯形分配实际时间，记每点总时间为 $T_i$，$p_i=\sqrt{1-T_i}$。令 $L=\sum_iT_i$。有
$$
  \frac{2\langle Y_xY_y\rangle_u}{G_\Lambda(x-y)}
    =\mathbb E_{xy}\left[
       e^{-u L/2}
       \frac{\langle\exp((u/2)\sum_i p_i^2 U_i)\rangle_{0,p}}
            {\langle\exp((u/2)\sum_i U_i)\rangle_{0}}\right]
    \le\mathbb E_{xy} e^{-u L/2}.                                  \tag{5}
$$
此处 $G_\Lambda(x-y)$ 指在该盒内固定的 $x,y$ 的读数，有限盒不要求平移不变。下标 $0,p$ 表示仅留普通键，键强变成 $\beta p_i p_j$。给定桥，$Y$ 色时间占满其走过各点的相应份额，故 $U_i=2X_i^2-1$ 的条件表示是 $-T_i+p_i^2 U'_i$，$U'_i$ 按 $0,p$ 真空读取。这是[驻留恒等式](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)换色后的有限端版本，给出等号。分子的期望不超过分母，可对指数的幂级数逐项用余弦 Ginibre 增边。

取一小立方窗 $E$，边长是 $R$ 的固定小倍数，处处离两端均为 $R$ 阶。把 (5) 中的 $L$ 减为 $L_E=\sum_E T_i$。固定两端和 $R$，先送自由盒到无穷，对时间表取任意弱极限。由[桥的三点下界与时间矩 (1)、(2)、(6)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md)，
$$
          \mathbb E L_E\ge c R^3\sqrt{k(R)},\qquad
          \mathbb E L_E^2\le C R^6 k(R).
$$
故以统一正概率有 $L_E\ge c'R^3\sqrt{k(R)}$。取 $1-e^{-uL_E/2}$ 的期望即得 (4)。有限个小尺度可以用起点的一次停留，或对 $u=0$ 处的横向导数用正的三点矩并用振幅 FKG 得到。

## 全部零场返回时间

还可不用合格条件。在 (5) 取 $x=y=o$，$G_\Lambda(o,o)=1$，由 $2\langle Y_o^2\rangle_u=1-Q_\Lambda(u)$ 有
$$
    Q(u)\ge \mathbb E_{oo}(1-e^{-u L/2})
                  \ge c\,u\int_0^{1/u}\Pr_{oo}(L>s)\,ds.           \tag{6}
$$
这里可按任意有限窗的弱极限先读部分时间，再由单调收敛读全程。有限图中 $\mathbb ET_v=K_\Lambda(v)/2$，这由相同的单纯形读取或在 $v$ 只加一点二次势得到。因此任意这种全空间极限下 $\mathbb E L=\infty$。式 (6) 所需的是首个截断矩，(1) 则只读一个空间尺度上的未截断矩。

尽管 (4) 给出了易轴二点严格分离的尺度，纵向原始二点还含有截断部分。这里没有把这种分离解释成磁化平方的下界。
