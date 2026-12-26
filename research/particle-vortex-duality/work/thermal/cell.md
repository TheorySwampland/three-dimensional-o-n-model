# 用单位电荷通量累加每格的热差

**条件推导，待复核。** 对 $\beta_c=\beta_\chi$ 的三维最近邻自由 XY，给出把[真实升温](hot.md)接到严格正质量的一个局部判据。参照 Ising 的[临界小盒比较](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cell.md)和[周期升温](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/mass.md)。这里的整面读数来自内部角变分，省去有符号实场的分隔面、二点比的好尺度挑选及行列式的线性下界。XY 的[双副本行列式](../../../ising-to-o-n/work/large-charge/disorder.md#零场四腿)原本只给平方除以二荷读数，[逐键恢复的有符号变分](../../../ising-to-o-n/work/large-charge/positivefailure.md)也不能照搬。

## 只需比较一层上的两种外源

取[体形变](volume.md#尺度与输入)的尺度及局部预测，暂不要求任何分离极限。记 $Z_x=e^{i\theta_x}$，$G_\beta(x-y)=\mathbb E_\beta Z_y\bar Z_x$，$A_R=X_R/R^3=v_R^2$，$T_R=R^3/\lambda_R=R^3p_R$。先令大整数 $R$ 为 $60$ 的倍数。对每个 $o\in R\mathbb Z^3$，取 $D_o$ 为两端都在 $Q_{R/20}(o)$ 的正向键，写
$$
        S_o=T_R^{-1}\sum_{e\in D_o}\varepsilon_e,\qquad
        \varepsilon_e=s_{e^-}\cdot s_{e^+}-\mathbb E_c(s_{e^-}\cdot s_{e^+}).
$$
所有 $D_o$ 内减键 $\theta/T_R$，其余键仍临界，取自由态 $\mathbb E_\theta$。令 $\mathbb E_*$ 是只把当前 $D_o$ 恢复临界的自由态，仍依赖 $R,\theta,o$。在 $Q_{4R/5}(o)$ 内它有临界规格。写 $\Sigma_o=\partial Q_{3R/4}(o)$ 为格点内边界，给出其全部自旋。

以下两项是附加条件。

* **通量片的外预测。** 取任一坐标为时间 $e_t$。令 $U_o$ 是所有正时间键之和，每键插入 $j_e/R$，起点时间相对 $o$ 在 $[R/4,R/3)$，其余两个坐标相对 $o$ 在 $[-R/2,R/2)$。要求在临界规格中，给出此片的 $R/20$ 邻域之外的全体自旋时，$|\mathbb E[U_o\mid{\rm out}]|\le C$。例如[单流的 $l^{-2}$ 外预测](insertion.md#额外输入)已足够，每键先在半径 $R/40$ 作预测即可。该邻域与热盒 $D_o$ 不交。条件期望上确界可按有限外层连续密度逐个记录使用。
* **单层外源比较。** 取 $x=0,y=nR e_t$，整数 $n\ge6$。只对 $o_t=jR$，$2\le j\le n-2$，及任意横向格心要求下式。存在固定 $C,\theta_0>0$，对每个 $0\le\theta\le\theta_0$，
  $$
  \boxed{\quad
      \left\|\mathbb E_*\big[Z_y\bar Z_x-G_*(x,y)\mid s_{\Sigma_o}\big]
                   \right\|_{L^1(\mathbb P_*)}
      \le C\, H_o,\qquad H_o=\operatorname{Cov}_*(\cos(\theta_y-\theta_x),S_o).
  \quad}                                                          \tag{1}
  $$
  $G_*(x,y)=\mathbb E_* Z_y\bar Z_x$，$H_o\ge0$ 由 Ginibre。实部的条件是[Ising 单外键比较](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/thermal-seam/thermal.md)的一种弱形式。这里还要控制正弦外源的投影，不能从余弦协方差非负直接推出。没有要求任意外图、一层以上的记录或相对于临界态的逐图样密度比。即使 $H_o$ 很小，仍要求按这个实际热差支付。**(1) 尚未对 XY 证明。**

记 $m(\beta)=-\lim_{l\to\infty}l^{-1}\log G_\beta(le_t)$。在以上输入下，
$$
 \boxed{\begin{aligned}
    G_{\theta}(0,nR e_t)&\le G_c(nR e_t)
                  \exp[-c\theta(n-3)]\qquad(0\le\theta\le\theta_1),\\
    R\,m(\beta_c-t/(3T_R))&\asymp 1,\qquad
       \chi(\beta_c-t/(3T_R))\asymp X_R
                 \quad(0<t_-\le t\le t_+<\infty).
 \end{aligned}}                                                   \tag{2}
$$
第一行是周期小盒模型，$\theta_1>0$ 一致。第二行是全部格距上的真实均匀升温。因而轴向指数长度 $\xi$ 与二阶矩长度均可比于 $R$。一般 $\tau\downarrow0$ 时
$$
            \tau\,\xi(\beta_c-\tau)^3 p_{\xi(\beta_c-\tau)}\asymp1. \tag{3}
$$

## 恢复一格再作小剂量

固定其余热盒。以 $\mathbb E_*$ 为基点，在 $D_o$ 内减 $z/T_R$。令
$$
   W(z)=\exp[-z S_o-z^2\mathbb E_c S_o^2/2],\qquad
   A(z)=\frac{\mathbb E_*[(Z_y\bar Z_x-G_*)W(z)]}{\mathbb E_* W(z)}.
$$
方差用临界全格。对 $|z|\le1$，
$$
        |\mathbb E_*[W(z)\mid s_{\Sigma_o}]|\le C_1.                 \tag{4}
$$
这是[体配对估计 (6)–(8)](volume.md#只需处理近邻的一对)只涉及热标签的条件版本。所有标签在半径 $R/20$ 以内，第三近距离可截在 $R/4$，故投影小盒完全位于临界内区。给出这些小盒外的自旋，内部独立且用同一临界核，逐组上界和未变温临界收缩不变。再条件到指定外层、积分求和即得 (4)。此处控制的是复条件期望的模，未使用 $|W(z)|$ 的一致积分界。

小固定复盘内分母模至少 $1/2$。给定 $\Sigma_o$ 后内外独立，由 (1)、(4) 得 $|A(z)|\le C H_o$。而 $A(0)=0$，$A'(0)=-H_o$，后式用角反号。Cauchy 估计遂给充分小的固定 $\theta_1\le\theta_0$，对 $0\le\theta\le\theta_1$，
$$
  \operatorname{Cov}_\theta(\cos(\theta_y-\theta_x),S_o)
                         =-A'(\theta)\ge H_o/2 .                   \tag{5}
$$
这是当前小盒的偏导，求导时其余小盒保持不动。有限格点改动后重新归一化恰为相应自由耗尽态。

另一方面，在真实 $z=\theta$ 处 $W(\theta)>0$。给定通量片邻域以外的自旋，$W$ 已确定，故通量片外预测及 (4) 给
$$
       |\mathbb E_*[U_o W(\theta)\mid s_{\Sigma_o}]|\le C .
$$
在 $\mathbb E_\theta$ 下片内键仍为 $\beta_c$，故 $U_o$ 正是实际流。再用 (1) 的虚部及实分母下界，
$$
     |\mathbb E_\theta[U_o\sin(\theta_y-\theta_x)]|
       \le C H_o
       \le C'\operatorname{Cov}_\theta(\cos(\theta_y-\theta_x),S_o).
                                                                    \tag{6}
$$
这一步利用片与热盒分离，免去了流热重合输入。实际上只须在 (1) 中分别对 (4) 的条件函数和此处的条件函数有相应配对上界。

## 逐层累加

对固定 $R,n$、每个分隔 $x,y$ 的过键面 $P$，在周期耦合的全格自由态中，
$$
    \sum_{e\pitchfork P}
       \mathbb E_\theta[j_e(B)\sin(\theta_y-\theta_x)]=G_\theta(x,y).
                                                                    \tag{7}
$$
面法向指向 $y$。先在格点面右侧截一个大长方体，含 $y$ 不含 $x$，转动其中全部自旋。除目标面外，其他五面送到距离 $l$，每条边配对的绝对值至多 $C_{x,y} l^{-2-2\eta}$，用[正交色跨组配对 (1)](../../../ising-to-o-n/work/os/cluster.md#结论)于两枚各色一腿的正弦，并把二点增至[临界严格幂 (1)](../../../ising-to-o-n/work/large-charge/magneticpower.md#结论)。所以误差消失，同样也给目标面的绝对可和性。这一步不要求图关于所取面反射。

固定 $j$，对全部横向 $o$ 求和，通量片无隙铺满 $R/12$ 个整面。由 (7)，(6) 左边之和至少为 $G_\theta(x,y)/12$。再对 $j=2,\ldots,n-2$ 求和，得
$$
  \sum_o \operatorname{Cov}_\theta(\cos(\theta_y-\theta_x),S_o)
                            \ge c(n-3)G_\theta(x,y).                \tag{8}
$$
对有限自由盒的 $\log G$ 在 $[0,\theta]$ 上积分。右端的逐胞项非负，先只保留有限批胞，取自由极限及 Fatou，再扩大到全部胞。局部期望对温度参数可测，固定两点二点为正。由 (8) 得 (2) 第一行。这里没有先对无限图取参数导数。

均匀减 $t/(3T_R)$ 至少包含每个小盒的 $\min(t_-/3,\theta_1)/T_R$ 减量。Ginibre 得到质量下界，对 $R$ 非上述整倍数时改用固定倍数可比的最近刻度并减小剂量常数。上界及 $G_{\rm hot}(v)\gtrsim v_R^2$ 于 $|v|\le R$ 来自[短距保正](hot.md#小窗定量稳定性)。轴向对数凸及位置压缩给 $|v|\ge R$ 时 $G_{\rm hot}(v)\le C v_R^2 e^{-c|v|/R}$，分壳求和得剩余断言。最后因 $T_l/T_s\gtrsim(l/s)^{3-d_0}$、相邻二幂倍率有界，取首个 $T_R\ge1/\tau$ 的二幂得 (3)。

## 与可见谱底的区别

本页不自动给出 $\lim R m(\beta_R(t))$ 与固定磁律测得的质量相等。由[层谱检验](../mass/limit.md#一个二阶矩与一个层谱检验)，还要排除极小谱权。下列额外的**单端**判据足够，既不需要二端有符号恢复，也不牵涉 (1) 的复差。

在齐次 $\beta=\beta_R(t)$ 上取任意半径 $R$ 的格盒 $D=Q_R(o)$，对距 $o$ 至少 $3R$ 的点 $x$，设
$$
       \|\mathbb E_\beta[Z_x\mid s_D]\|_2
                    \le C\,G_\beta(x-o)/v_R .                    \tag{9}
$$
常数在 $t$ 的正紧段一致。若 (9) 成立，对任意 $l\ge4R,\ n\ge l+4R$，
$$
       g_\beta(n)\le C (l/R)^2
                      \frac{g_\beta(l)}{v_R^2}\,g_\beta(n-l),
               \qquad g_\beta(n)=G_\beta(ne_t).                   \tag{10}
$$
事实上，从 $0$ 到 $ne_t$ 的普通桥必碰 $\partial Q_l$，该面可以 $O((l/R)^2)$ 个上述盒覆盖，各中心在面上。对每盒的命中质量用[空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)、Cauchy、(9) 及位置压缩，得到单盒上界 $C g_\beta(l)g_\beta(n-l)/v_R^2$。空轴预测可先在有限盒应用再取极限。对固定 $D$，条件期望的分子、分母作为 $s_D$ 的函数等度有界且分母离零，因只涉及有限个出界键，故沿自由耗尽对该固定集合的预测二阶矩也收敛。迭代 (10)，配合轴向正转移，得到
$$
  \left|-\log \frac{g_\beta(l)}{v_R^2}-l m(\beta)\right|
                              \le C+2\log(l/R).                    \tag{11}
$$
下盖来自 (10) 的指数率，上盖用 $g_\beta(l)\le g_\beta(\lfloor R\rfloor)e^{-(l-\lfloor R\rfloor)m}$ 及 (2)。

现在附加[升温磁律](hot.md#同一原列的结论)的分离极限输入。对紧支非负概率窗 $\psi$ 及 $\psi_n(\cdot)=\psi(\cdot-ne_t)$，用一范数及最大范数轴值夹住两窗的点对，再用 (11)，可得
$$
 \left|-\frac1n\log\mathbb E_{\beta_R(t)}
               [\Phi_R^1(\psi)\Phi_R^1(\psi_n)]
                       -R m(\beta_R(t))\right|
         \le C_\psi(1+\log n)/n.
$$
先固定 $n$ 取磁极限，再令 $n\to\infty$，即得同一原列的质量极限与可见磁质量相同。允许 $t_R\to t>0$，故正温差紧段上一致。若没有 (9)，本页仍保留 (2)–(3) 的结论。
