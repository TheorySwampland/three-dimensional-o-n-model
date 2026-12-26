# 首段的产生算子与完整预测

**研究推导，待复核。** 沿用[首次穿割](landing.md)的有限图和两种割法。允许标记首达前缀。下面的平方误差只由**一次过割**支付，保持真实的割面记录和右半部可见坐标。特别地，从无标记首段正权与右侧格点自旋作线性组合，可以近似整份磁窗预测。权本身依赖记录。

## 三个向量

令 $\chi$ 为首达前缀上的实 Hilbert 空间值函数，逐份范数至多一。先取有限维。对割边 $e=(i,\theta i)$ 置
$$
              F_{t,e}^\chi=\tfrac12\sqrt{J_e}\,L_a^\chi(f,i).
$$
只在记录的 $y_e^X$ 方向上放这个向量，其余分量填零。略去 $\chi$ 上标。用标准高斯下的伴随微分
$\delta_\lambda U=\sum_e(y_e^X U_e-\partial_{y_e^X}U_e)$，记
$$
 \begin{aligned}
   H_t&=e^{-t} B_a^{-1}\delta_\lambda(B_a F_t),\\
   W_t&=\sum_e \sqrt{J_e}\,F_{t,e} X_{\theta i},\\
   \widehat W_t&=\sum_e\sqrt{J_e}\,F_{t,e} h_b(i).
 \end{aligned}                                                       \tag{1}
$$
$W_t$ 使用右侧的真实可见坐标，$\widehat W_t$ 为给定记录的条件均值。零分母处填零。若 $\chi=1$，有
$$
                H_t=h_a(f)=\mathbb E[X_f\mid\xi].                  \tag{2}
$$

设 $S(f)$ 如[一次过割式 (1)](landing.md#精确首达式)，$\mathcal B(f)=2\langle X_fX_{\theta f}\rangle$。有
$$
 \boxed{\begin{aligned}
  \mathbb E |H_t|^2+2\int_0^t\mathbb E\|D_y H_s\|^2ds
     &=\tfrac12\int\!\langle\chi(\omega),\chi(\overleftarrow\omega)\rangle
                                 \,d\mu_{f,\theta f}
      \ \le\ \mathcal B(f)/2,\\
  \mathbb E\|F_t\|^2+2\int_0^t\mathbb E\|D_y F_s\|^2ds
     &\le S(f)/2,\\
  \int_u^{u+1} e^{2t}\mathbb E |H_t-W_t|^2dt
     &\le 3S(f)/4\qquad(u\ge0).
 \end{aligned}}                                                     \tag{3}
$$
每个时刻按该时刻的真实联合律取期望。$\omega$ 是从左起首达，$\overleftarrow\omega$ 是从右起首达后反射，遇到同一条割边也保留两份报告。最后一行可以把平方误差分成 $|H_t-\widehat W_t|^2$ 及给定记录的 $W_t$ 方差。

## 产生一根割边腿

写 $Y^\diamond(n)$ 为标准实高斯关于 $e^{hy-h^2/2}$ 的第 $n$ 个 Hermite 多项式，生成级数系数为 $Y^\diamond(n)/n!$。有
$$
              (y-\partial_y)Y^\diamond(n)=Y^\diamond(n+1).
$$
在 $B_a(X_f)$ 中对所有高斯因子按该式展开，可见坐标每一份 $r$ 次项有 $r$ 根有标号的实腿。计数因子原样保留。

在半图内按实配对，从 $f$ 的单根实腿出发，必连到一根 $X$ 色割腿。将这一步按出边 $e$ 分类，末腿有其所在位置的次数种选择。扣去这条路，其作用除首段实际时间以外恰是把余下的第 $n$ 个 Hermite 多项式提升到第 $n+1$ 个，并乘 $a_e$。原先的 $(n+1)!$ 已被末腿的选择改成 $n!$。用 $\sqrt2$ 实腿计的首段质量须除以二，给出的正是 (1) 中 $B_a H_t$ 的式子。所有余下标号都带扣路后的实际半径，故可见高斯部分确实是剩余半径下的 Hermite 生成函数，见[首次穿割的二次项](landing.md#精确首达式)。未筛选时即得 (2)。使用计数割时，也可在未见平面上按正负箭头积分，它们与 $X$ 色腿正交。给每条首段乘 $\chi$ 仍可逐系数使用上述描述。

与镜像半图拼接时，实 Hermite 多项式的配对要求两侧同色次数相同，内积 $n!$ 正好允许任取一份两侧腿的双射。从左、右两端先各读到第一条割边。两份首段没有共用过半图内的点，它们的割腿可恰被配到一起，也可在两个不同的割边副本上。在任何一种情况下，贴合后的普通桥都唯一恢复这两个前缀。故若对侧也用 (1)，互换 $a,b$、改用 $g,\zeta$，记为 $H_{-t}^{g,\zeta}$，便有
$$
   \mathbb E_{P_t}\langle H_t,H_{-t}^{g,\zeta}\rangle
      =\tfrac12\int\langle\chi(\omega),\zeta(\overleftarrow\omega)\rangle
                                    \,d\mu_{f,\theta g}.              \tag{4}
$$

可以先按次数求每个系数，再用 (4) 在 $t=0$ 的正级数估计绝对值。固定计数时在紧集和高斯范数中均可展开，因给定半径的线性指数的参数有界，$B_a F_t$ 是这种指数的有界测度积分。半图内路径的时间单纯形使级数绝对收敛。计数求和可在配完两侧可见腿以后用正的隐藏角权，去掉 $\chi,\zeta$ 以后总质量有限。这也给出 $t=0$ 时 $H_0$ 的平方可积性。

## 同一组 Mehler 演化

保留计数，只在 $y$ 上作用标准 Mehler 算子 $Q_t$。按[两侧平滑](landing.md#精确首达式)及产生算子的交换式 $Q_t\delta_\lambda=e^{-t}\delta_\lambda Q_t$，
$$
       B_a F_t=Q_t(B_c F_0),\qquad B_a H_t=Q_t(B_c H_0).
$$
其中 $c_e=\sqrt{J_e}$。因此对 $U_t=H_t$ 或 $F_t$，
$$
    \mathbb E_{P_t}\|U_t\|^2+2\int_0^t
                \mathbb E_{P_s}\|D_yU_s\|^2ds
                                =\mathbb E_{P_0}\|U_0\|^2.            \tag{5}
$$
直接对 $B_a B_b\|U_t\|^2$ 积分分部即可。每个固定计数下，实际分母 $B_a$ 可从下用正常数乘 $e^{-C|y|}$ 控制，因积分可见坐标使用的是正测度。零权计数略去。故可先对每一项作光滑微分，最后按非负平方求和。用 (4) 和[一次过割](landing.md#精确首达式)在中心的两个值，得到 (3) 的前两行。

## 固定两侧的可见自旋

按同一份正的联合律抽左右可见坐标、计数和报告。令 $\eta_e=y_e-a_e V_i-b_e V_{\theta i}$。给定两侧可见自旋与计数，$\eta$ 为标准独立高斯。由 (1) 逐项计算，
$$
    e^t(H_t-W_t)=\sum_e[\eta_e^X F_{t,e}-\partial_{y_e^X} F_{t,e}]
                  +\sum_e a_e F_{t,e}\,[X_i-h_a(i)] .
$$
给定记录和右侧可见自旋，最后一和的条件均值为零。因此 $e^t(H_t-W_t)$ 正是右边第一个和向这些资料的条件投影。先条件 Jensen，再用[高斯散度恒等式](../schur/curl.md#散度)，得
$$
 \begin{aligned}
   e^{2t}\mathbb E|H_t-W_t|^2
       &\le \mathbb E\|F_t\|^2+
           \mathbb E\sum_{e,l}
              \langle\partial_{y_e^X}F_{t,l},\partial_{y_l^X}F_{t,e}\rangle\\
       &\le \mathbb E\|F_t\|^2+\mathbb E\|D_y F_t\|^2 .
 \end{aligned}
$$
积分并用 (5) 即得 (3)。其中 $D_y$ 在全部可见报告坐标取导。有限维结果再按坐标截断可用于可分 Hilbert 空间。

在[临界窗](landing.md#临界应用)上，$\mathcal B(f)$ 一致有界。故 $u$ 大时 $W_t$ 及 $\widehat W_t$ 在 $u\le t\le u+1$ 的均方中都以 $O(e^{-u})$ 的二阶范数误差逼近 $H_t$。若单穿质量趋零，则固定 $u$ 即可。不带前缀时，给出真实割面以后 $H_t$ 是归一化远磁窗的完整预测。
