# 二至四分量有序态的全部局部标量长波

在三维最近邻零场单位球面铁磁上，$N=2,3,4$，固定 $0<\beta<\infty$。取任意正磁化 $m e_X$ 的平移遍历 Gibbs 态 $\nu$，记 $K$ 为固定 $e_X$ 的正交群。则[有限窗定理 (1)](local.md#定理)在这里也成立。即对任何固定有限窗的 $L^2(\nu)$ 读数 $F$，
$$
 \lim_{R\to\infty}
 \left\|S_R(F;f)-\frac1m\sum_a d_a(F)S_R(Y_a;f)\right\|_2=0 ,
$$
其中 $S_R$ 是 $R^{-5/2}$ 标度的中心化平移场，$Y_a$ 为正交横轴，$d_a$ 为平均转动导数。任意有限组有强 Schwartz 对偶上的联合依律收敛及二阶矩收敛。

证明使用两个条件方向系及振幅的正关联。除了[局部非标量的横向极限](../continuity/observable.md)，只须证明全部 $K$ 不变读数有零长波。下文说零长波，先指单位立方体指示测试的二阶范数趋零。平移、变换尺度、有限个立方体线性组合及[最大相关](../continuity/maximal.md)的二阶界便给出任意 Schwartz 测试的同一结论。

## 两个方向系

分解为正交两组 $P,Q$，下表列出维数。

| $N$ | $P$ | $Q$ |
| --- | --- | --- |
| $2$ | $1$ | $1$ |
| $3$ | $1$ | $2$ |
| $4$ | $2$ | $2$ |

令 $P$ 含磁化方向。写 $r_i=|Ps_i|^2$，$P,Q$ 的单位方向分别记为 $e^{\mathrm i\theta_i},e^{\mathrm i\phi_i}$，一维时角只取 $0,\pi$，即为 Ising 符号。$P$ 的实轴取 $X$。振幅为零的事件概率为零，角度可任意定义。由[单点球谐比较](../embedding/association/harmonic.md)及[二分量的单点论证](../continuity/transverse.md#圆周的单点论证)，
$$
                       r \text{ 有零长波}.                           \tag{1}
$$
另由[纵向消失](../continuity/transverse.md)，$X$ 也有零长波。

所有条件比较先在[同温度同向非负场有限图](../continuity/face.md)上作。给定 $r$，两方向系独立。$P$ 为边强 $J_{ij}\sqrt{r_i r_j}$ 和非负场 $h_i\sqrt{r_i}$ 的 Ising 或 XY，$Q$ 为边强 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$ 的零场 Ising 或 XY。非负场可看作接到共同固定角零的鬼点。两系对任意整数角词的余弦有非负期望，两个余弦的协方差非负，且各余弦均值随任一方向耦合不减。分别用 Ising 的 Griffiths 不等式和 XY 的双角展开，见[条件方向比较](../embedding/association/longitudinal.md#两个窗口的协方差)。因此
$$
       c_p(r)=\mathbb E[\cos(p\cdot\theta)\mid r]\ \text{递增},\qquad
       b_q(r)=\mathbb E[\cos(q\cdot\phi)\mid r]\ \text{递减}.
$$
这里 $p,q$ 是任意有限支撑整数列，递增、递减均逐坐标且允许等号。$r$ 的边缘满足[振幅 FKG 格条件](../embedding/association/rank.md#适用范围)。所有仅含固定有限自旋的比较都可过局部极限，即使读数依赖角度，因不连续集仅在零概率的端点上。不会把有限图的非局部条件均值直接传入无限图。

任意固定有限窗上的振幅多项式 $A(r)$ 也有零长波。确实可选 $C$ 使 $C\sum_{i\in D}r_i\pm A$ 均递增。把二者用同一盒的非负平移权求和，正关联给出
$$
    \operatorname{Var}\!\left(\sum_x A_x\right)
             \le C^2 \operatorname{Var}\!\left(\sum_{x,i\in D}r_{x+i}\right).
$$
由 (1) 即得。此处及下文未标权的和均取同一有限立方体。对 $A$ 的固定窗 $L^2$ 逼近，可由最大相关一致传到长波。

## 任一方向系的中性词

先把 $P,Q$ 中任选一组记为第一组，令其平方振幅为 $u$，角为 $\alpha$，第二组的角为 $\zeta$。故 $u=r$ 或 $1-r$，它仍正关联。写
$$
          C_{ij}=\sqrt{u_i u_j}\cos(\alpha_i-\alpha_j),\qquad
          B_{ij}=\sqrt{(1-u_i)(1-u_j)}\cos(\zeta_i-\zeta_j).
$$
取 $F=\cos(p\cdot\alpha)$。下文先固定任意 $p$。给定 $u$，$F$ 的条件均值递增，且 $C_{ij}$ 与 $F$ 的条件协方差非负，$B_{ij}$ 与 $F$ 的条件协方差为零。

用[一次径向分部积分及降耦](../embedding/association/longitudinal.md#一次径向分部积分)，把该文的远端测试换为 $F$。写出需要的变化。$F$ 在固定两组方向时与 $u$ 无关，因此没有微分测试项。以 $u_i(1-u_i)$ 乘 Gibbs 权作分部积分，Beta 先验使两端项为零，送局部极限后场项趋零，得到
$$
   N\operatorname{Cov}(u_i,F)
      =\beta\sum_{j\sim i}\operatorname{Cov}
                             ((1-u_i)C_{ij}-u_i B_{ij},F).
$$
这里 $N$ 是总分量数，先验中常数项在中心化后抵消。令 $D^+_{ij}=u_i+(1-u_i)C_{ij}$，$D^-_{ij}=u_i-u_i B_{ij}$。两者与 $F$ 的协方差非负，由条件协方差和条件均值递增即可。故
$$
          0\le\operatorname{Cov}(D^+_{ij},F)
                      \le (N/\beta+12)\operatorname{Cov}(u_i,F).
$$
对 $U_\epsilon=\min(1,(1-u_i)/\epsilon) C_{ij}$，$0<\epsilon<1$，$D^+_{ij}-\epsilon U_\epsilon$ 和 $u_i+\epsilon U_\epsilon$ 也与 $F$ 协方差非负，因为条件方向余弦的均值在 $[0,1]$ 内。记
$$
      \mathcal C_R(H,F)=R^{-5}\sum_{x,y}
                              \operatorname{Cov}(H_x,F_y)
$$
为两个长波读数的协方差。由 (1) 及 Cauchy，$\mathcal C_R(u_i,F)\to0$，所以 $\mathcal C_R(U_\epsilon,F)\to0$。再由固定支撑的最大相关界送 $\epsilon\downarrow0$，得到
$$
                         \mathcal C_R(C_{ij},F)\to0
                                     \qquad(j\sim i).                \tag{2}
$$

固定有限组格边 $E$ 和 $0\le d_e\le\beta/2$。有
$$
 \left|\operatorname{Cov}\!\left(
          \exp(-\textstyle\sum_{e\in E} d_e C_e),F\right)\right|
            \le C_E\sum_{e\in E} d_e\operatorname{Cov}(C_e,F).        \tag{3}
$$
说明与[原降耦估计](../embedding/association/longitudinal.md#降低纵向块的有限组键)的衔接。固定振幅，令方向耦合从 $J_e\sqrt{u_i u_j}$ 降到 $(J_e-sd_e)\sqrt{u_i u_j}$，$s\in[0,1]$。在原证明 (6) 中，可以把第二个方向边余弦换成任意 $F$，同样有
$$
 0\le\operatorname{Cov}_s(\cos(\alpha_i-\alpha_j),F)
       \le e^{2\sum_e d_e}
                    \operatorname{Cov}_0(\cos(\alpha_i-\alpha_j),F).
$$
对 XY，双角展开用 $\alpha=\xi+\psi,\alpha'=\xi-\psi$。余弦差的两份乘积给两个相同的正弦乘积，按各方向边耦合展开后每项为实积分的平方。这对任意整数词都成立。Ising 同样用双副本，固定两份符号的逐点乘积后，剩余一份是仅保留乘积相同端点的加倍耦合图。两个符号词的差相乘，只有两词在乘积符号下都为负才有贡献，此时是四倍剩余符号词，未归一高温展开系数非负。两种情形的配分比均至少为 $e^{-\sum_e d_e}$。这就给所示比较。

沿 $s$ 积分得到 (3) 的条件协方差部分。对该指数权的条件均值 $w(u)$，原降耦估计的逐坐标微分不涉及测试 $F$，给 $C_E\sum d_e\mathbb E(C_e\mid u)\pm w(u)$ 递增。与 $\mathbb E(F\mid u)$ 用 FKG，再以全协方差合并，即得 (3)。换组后另一方向系可能有非负场，但其耦合及场随 $u$ 递减，以上符号都保留。

由 (2)–(3)，任意固定边列表 $e_1,\ldots,e_l$ 满足
$$
                 \mathcal C_R\Big(\prod_{a=1}^l C_{e_a},F\Big)\to0. \tag{4}
$$
列表可重复。事实上把各因子换为 $(1-e^{-\delta C_e})/\delta$，取 $l\delta\le\beta/2$，展开并用 (3)，再由固定窗二阶界令 $\delta\downarrow0$。

对 XY 取 $\sum_i p_i=0$，对 Ising 取 $\sum_i p_i$ 为偶数。这称为中性。用有限条定向路径将正负单位荷配对，Ising 只需把奇重数点两两相连。得到一份边列表，使 $\prod_a C_{e_a}$ 的角词展开含 $A(u)F$ 的一项，系数至少 $2^{-l}$，其中 $A(u)=\prod_a\sqrt{u_{i_a}u_{j_a}}$。其余各项都是非负系数乘同一振幅和某个角词余弦，均与 $F$ 的任意平移协方差非负。这给 $\mathcal C_R(AF,F)\to0$。以 $\min(1,A/\epsilon)$ 替换 $A$，仍为非负且至多放大 $1/\epsilon$ 倍，因为 $A-\epsilon\min(1,A/\epsilon)=(A-\epsilon)_+$ 递增。$A>0$ 几乎处处，固定窗二阶界允许送 $\epsilon\downarrow0$，所以
$$
                 \cos(p\cdot\alpha)\ \text{有零长波，若 $p$ 中性}.      \tag{5}
$$
常数词直接满足结论。

## 含磁化方向的一组

在 $P$ 组去掉中性限制。先说明 $A(r)\cos(p\cdot\theta)$ 对中性 $p$ 仍有零长波，只要 $A\in[0,1]$ 为固定有限窗的连续递增函数。在有限图上，把 $F=\cos(p\cdot\theta)$ 的盒求和乘入 $A$。给定 $r$，各项条件协方差非负，故条件方差不超过不乘 $A$ 时的条件方差。条件均值为 $A c_p$，而 $A+c_p\pm A c_p$ 均递增。FKG 给出条件均值的和的方差至多为 $A+c_p$ 的和的方差。再用全方差公式，$\sum_x c_{p,x}$ 的方差不超过 $\sum_x F_x$ 的方差。这样得到仅涉及局部读数的界，传入极限后用 (5) 和振幅结论即可。连续振幅可直接用多项式逼近。

令 $F+\mathrm iH=\exp(\mathrm i p\cdot\theta)$。XY 可用共轭使 $n=\sum_i p_i\ge0$，Ising 取 $n\in\{0,1\}$ 为总荷的奇偶值，此时 $H=0$。取边长 $b$ 的盒内平移平均，记为 $F_b,H_b$，同一盒内自旋平均写作 $Z_b=\bar X_b+\mathrm i\bar Y_b$，其中 $Y$ 为 $P$ 内另一个坐标，Ising 取零。则
$$
                  J_b=\operatorname{Re}((F_b+\mathrm iH_b)\overline Z_b^{\,n})
$$
对固定 $b$ 是有限多个中性余弦词乘递增振幅的实线性组合，故有零长波。又因所有量模有界，
$$
       \|J_b-m^n F_b\|_2\le
             C_n\big(\|\bar X_b-m\|_2+\|\bar Y_b\|_4^2
                                  +\|H_b\|_4\|\bar Y_b\|_4\big)
                            =o(b^{-1/2}).
$$
第一项用纵向零长波。$\bar Y_b$ 用[自旋高斯支配](../continuity/ergodic.md)，$H_b$ 用[横轴反号奇读数的矩界 (3)](../continuity/observable.md#任意权的矩界)，二者的四阶范数均为 $O(b^{-1/2})$。按[最大相关](../continuity/maximal.md)，半径 $O(b)$ 的读数在长波和的二阶界中只付 $O(\sqrt b)$。先固定 $b$ 送 $R$，此时 $F_b$ 与 $F$ 的平移和只差边界项，再送 $b\to\infty$，得
$$
               \cos(p\cdot\theta)\ \text{对任意整数词都有零长波}.     \tag{6}
$$

## 两组的乘积

取 $F=\cos(p\cdot\theta)$ 任意，$H=\cos(q\cdot\phi)$ 中性，$A(r)\in[0,1]$ 为递增振幅单项式。在有限图上，给定 $r$，两方向独立，$\operatorname{Cov}(F_x,F_y\mid r)$ 及 $\operatorname{Cov}(H_x,H_y\mid r)$ 均非负。由
$$
 \begin{aligned}
 \operatorname{Cov}(F_xH_x,F_yH_y\mid r)
     &=\operatorname{Cov}(F_x,F_y\mid r)\mathbb E(H_xH_y\mid r)\\
     &\quad+c_{p,x}c_{p,y}\operatorname{Cov}(H_x,H_y\mid r)
 \end{aligned}
$$
知乘入 $A_xA_y$ 后，上界仍可取两个单组协方差之和。条件均值是 $A c_p b_q$。$A,c_p$ 递增，$b_q$ 递减，三者在 $[0,1]$ 内，所以
$$
                        A+c_p-b_q\ \pm A c_p b_q
$$
均递增。用 FKG 后，条件均值之和的方差至多为 $\sum_x(A_x+c_{p,x}-b_{q,x})$ 的方差。后者由三角及全方差控制。综上，
$$
       \operatorname{Var}\Big(\sum_x A_x F_x H_x\Big)
       \le 4\sum_{U\in\{A,F,H\}}\operatorname{Var}\Big(\sum_x U_x\Big).
$$
右侧三项按标号计。传至无限态，由 (1)、(5)、(6) 得 $A F H$ 有零长波。

最后任一 $K$ 不变局部读数可以在固定窗的 $L^2$ 下用这些乘积的有限和逼近。确实振幅多项式和各点角字符的乘积在振幅与方向的紧乘积空间上稠密。按 $P$ 内固定 $X$ 的反射、$Q$ 内共同正交群分别平均，$P$ 留下任意角词的实部，$Q$ 留下中性角词的实部。对一维组只需按相应符号群解释。平均是 $L^2$ 收缩，极点处角度的任意选择无碍。固定窗的最大相关二阶界传递逼近误差，故全部 $K$ 不变局部读数长波为零。与[非标量定理](../continuity/observable.md)合并，按[高分量证明的收尾](local.md#合并)即得开头的结论。
