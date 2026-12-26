# 同一个化学势下用全部距离的两窗

研究推导，待复核。三维最近邻铁磁单位球面，任意固定有限 $N\ge3$，$\beta\in\mathcal D_N$，$m_*=0$。沿用[两窗曲率](terminal.md)的 $G,X_R,g$，其中 $g$ 是单平面的化学势体增压。设
$$
      v_R=1+X_R/R,\qquad
      d_R=\begin{cases}
         1 & (N=3,4),\\
         1+\log(1+\log v_R)& (N\ge5).
      \end{cases}
$$
则每个充分大的整数 $R$ 都有
$$
   \boxed{\qquad
       X_R\,g(1/R)^{3/8}\,d_R^{5/4}\ \ge\ c .
      \qquad}                                                       \tag{1}
$$
特别地，若 $g(\mu)\lesssim_\epsilon |\mu|^{3-\epsilon}$ 对每个 $\epsilon>0$ 成立，则
$$
           \liminf_{R\to\infty}\log_R X_R\ \ge\ 9/8 .
$$
此条件尚未证明。(1) 在低盒和尺度上加强了[固定距离的下界](terminal.md#结论)。在高盒和尺度上仍可直接用[棋盘的三次对数界](../neutrality/tile.md)。

## 同一实场下的两种截断

固定 $R$，记 $b=g(1/R)$。由[棋盘的下界](../neutrality/tile.md)和[化学势增压 (4)](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)后的上界，$0<b\lesssim R^{-2}$。取 $h>0$ 使
$$
           h M(h)=h^2\chi(h)=b,\qquad F=\chi(h)/X_R .
$$
$M$ 是齐次实场下的体均值，$H$ 是实场体增压。以 $T$ 记同一场的横向单轴二点，$\xi^2=\sum_x |x|_2^2 T(x)/(6\chi)$。在[联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)取 $\mu=1/(2R)$，用 $H(2h)\le4b$，得到 $\xi\lesssim R$。因而
$$
          F\lesssim 1+\log v_R,\qquad
          F\lesssim1\quad(N=3,4).                                   \tag{2}
$$
后者直接在 $Q_{A R}$ 取横向总和的一半，用[三四分量逐点比较](../disorder/stiff.md#正场下的两类路径)及[滑动红外](../disorder/overlap.md#取零场和正场的几何平均)。

对一般分量，在[两场重叠 (4)](../disorder/overlap.md#取零场和正场的几何平均)用[实际二阶矩的指数尾 (5)](../response/scale.md#截面的宽度取实际二阶矩的立方根)。令 $D=\max\{R,(\chi\xi^2)^{1/3}\}$，由 Cauchy 有
$$
   \chi\lesssim
       \sum_x (1+|x|_\infty^2/R^2)^{-1}
                                  e^{-c|x|_\infty/D} G(x)
       \lesssim X_R[1+\log_+(D/R)] .
$$
确实，第二个因子上 $\sum_x(1+|x|_\infty^2/R^2)e^{c|x|_\infty/D}T(x)\lesssim\chi$，在 $Q_R$ 内的指数有常数上界，盒外用二阶矩。最后一项在 $Q_R$ 外分二进壳，用 $X_l\lesssim(l/R)^2 X_R$。因 $D^3/R^3\lesssim 1+v_R F$，吸收 $\log_+ F$ 得 (2)。

## 每个距离给出一个递推项

令 $j\ge1$ 为二的整数次幂，$S=jR$。在 $S$ 上取[相对曲率的两窗](terminal.md#结论)，以 $B_S$ 为原图无场的单轴跨窗均值，$\Delta_S=S^{-1/5}v_S^{8/5}\asymp S^{-9/5}X_S^{8/5}$，则
$$
         c S^3 G(8S e_1)/X_S\le B_S\lesssim 1 .
$$
这里只用[轴值下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)给 $X_S\gtrsim S$。取
$$
    t=a\min\big\{(B_S/\Delta_S)^{5/6},
                           \ h e^{\mu S}\sqrt{S^3 X_S}\big\},
               \qquad \mu=1/(2R),
$$
$a$ 充分小。仍以原零场的平面半径律计算，在 $Q_{\lceil A S\rceil}$ 的自由角图上取两端曲率，$A$ 固定充分大。则
$$
                      \pi\mathcal T\gtrsim t^2 B_S .                 \tag{3}
$$
这是[两窗的 (4)–(5)](terminal.md#同一份振幅在加场前后)保留实际 $B_S$ 的形式。加场费用至多 $C t^{6/5}\Delta_S\le C a^{6/5} B_S$，出盒费用至多 $C B_S/A$，两项均可吸收。$t\lesssim S^{1/6}$ 保证逐点场强可用。这里不取条件高概率结论，前述证明的期望估计无需 $v_S\le S^{1/15}$。

在[不丢掉实场增压的铺砌](../response/screen.md#不丢掉加实场的增压)中，给定半径表后，用[两枚端子 (2)](../neutrality/release.md#两枚端子)代替只留两枚场腿。两窗上均有 $|x_1|\ge2S$，故
$$
                  h e^{2\mu S}
                   \ge e^{\mu S/2}t/\sqrt{S^3 X_S}.
$$
在移去偏移的角图保留两窗上符号相反的增长荷，端角参数取 $\mu S$，小盒内对无场无偏移的配分比至少为 $\exp[(\mu S)^2\mathcal T/2]$。按上述铺砌及 Jensen，结合 (3)，
$$
 \begin{aligned}
        b&\gtrsim g(2\mu)+H(2h)
               \gtrsim S^{-3}(\mu S)^2 t^2 B_S\\
         &\gtrsim j^2\min\big\{
                   B_S^{8/3}X_S^{-8/3},
                   \ h^2 e^j X_S B_S\big\}.
 \end{aligned}                                                       \tag{4}
$$
每个 $j$ 分别在固定盒上读出体极限。同一 $h$ 与同一 $\mu$ 适用于所有 $j$。

写 $x_j=X_{jR}/X_R$。由轴向反射及轴值不增，
$X_{16S}-X_{8S}\lesssim S^3G(8S e_1)\lesssim X_S B_S$。
(4) 的两项中至少一项不超过 $C b$。除以 $X_R$，用 $b/h^2=\chi(h)$，得到
$$
       \boxed{\quad x_{16j}-x_{8j}
             \lesssim (b^{3/8}X_R) j^{-3/4}x_j^2
                             + e^{-j} F .\quad}                     \tag{5}
$$

## 不能在全部壳层同时收缩

选一个二进数 $J\asymp 1+\log(1+F)$，使
$\sum_{j\ge J} e^{-j} F\le1$，仍按二进数求和。由滑动红外及 (2)，
$$
                x_{8J}\le C J^2,\qquad J\lesssim d_R .
$$
若 $b^{3/8}X_R J^{5/4}$ 足够小，则 (5) 递推给出每个二进 $l\ge8J$ 都有 $x_l\le C_1 J^2$。确实先选 $C_1$ 大于初值常数和指数项总常数之和的两倍。在此前的 $x_{8j}\le C_1 J^2$ 时，用 $x_j\le x_{8j}$，所有第一项之和至多
$$
               C b^{3/8}X_R J^{-3/4} C_1^2 J^4
                        \le C_1 J^2/2 .
$$
这就逐步封闭。对固定 $R$，这与 $X_s\gtrsim s$ 矛盾。代回 $J$ 即得 (1)。这里的发散只用在固定温度，不需要发散集合为区间。
