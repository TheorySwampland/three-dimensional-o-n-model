# 倒根在整个可见值域上的空间模数

**研究推导，待复核。** [振荡计数](oscillation.md)只在按时间先后取的各段内比较。现按辅助桥走过的胞分组，允许隔开任意长时间再回来。用终点选窗的条件均值作一份新鞅，得到每胞的最大误差平方和。

## 结论

沿用[倒根过程](oscillation.md#过程)的三维临界条件与定标。固定有限 $N\ge3$，先取偶周期磁化率端点的相应热力学极限，W，宽二荷纪录 $3/2<\rho<2$ 或可积纪录。主桥给出的额外根参数 $a\ge\delta>0$，辅助桥可见轨迹 $X$ 在终止后恒定，$S$ 为方差上冲倒数的平方根。仍用 $D(r)\asymp\Phi(r)/r^3$。在任一确定有限时段 $[0,L]$，

* 若 $\limsup_{r\downarrow0}\Phi(r)D(r)=\infty$，则几乎每份样本上有一份定义在 $\overline{X_{[0,L]}}$ 上的连续函数 $B$，使
  $$
                     S_t=B(X_t)\qquad(0\le t\le L).
  $$
  特别也同时有 $S_{t-}=B(X_{t-})$。
* 若 $\Phi(r)\ge c r^\beta$，$0<\beta<3/2$，则 $B$ 对每个 $0<\gamma<3/2-\beta$ 都是 $\gamma$ 阶 Hölder 连续，常数依赖样本。

此处 $B$ 可以依赖**整条**辅助桥，没有将它确定为主桥报告的函数。

## 单胞条件最大值

先限于有限确定时间表，保留[两次切口](../returnpath/compare.md#一枚根的两次读数)的极限报告。对 $K\Subset\{F>0\}$，在一张边长 $r$ 的网格上取与 $K$ 相交的胞 $A$，以 $A^+$ 记同心五倍开胞。$r$ 充分小。取 $0\le g\le F$，$g/F$ 在 $A^+$ 及其半径 $r$ 邻域内为一，在同心十倍胞外为零。设 $\varphi=g(X_\zeta)/F(X_\zeta)$，$\zeta$ 是辅助桥寿命。对时刻 $s$ 及当时的已读资料 $\mathcal H_s$，记 $M_s=\mathbb E[\varphi\mid\mathcal H_s]$。则在 $X_s\in A^+$ 时，
$$
        M_s\ge c_K\Phi(r),\qquad
        \mathbb E[\varphi(S_\zeta-S_s)^2\mid\mathcal H_s]
                                   \le C_\delta r^3 h_s.           \tag{1}
$$
首式同[靠近一次的费用](oscillation.md#靠近一次的费用)，已终止时用 $M_s=1$。第二式直接用[真实终点的条件界 (1)](../returnpath/tip.md#按辅助桥终点测试)，因主桥的终窗预报在这个胞只付 $C_\delta r^3$。各式可用于有限表内任意停时。

在原测度上乘 $\varphi$，不归一，记为 $\mathbb P_g$。在此新测度下
$$
             Z_s=\mathbb E_g[S_\zeta\mid\mathcal H_s]
$$
是平方可积鞅。确实 $S_\zeta^2=T_\zeta$ 的均值由 $T+h$ 的上鞅界控制。设 $\sigma$ 为首次 $X_s\in A^+$ 的表值，无则失败。固定 $H>0$。只在成功且 $h_\sigma\le H$ 时作以下估计，记该事件为 $E_\sigma$。

由 Doob 二次极大不等式及 (1)，
$$
 \begin{aligned}
    \mathbb E_g\left[\mathbf1_{E_\sigma}
             \sup_{s\ge\sigma}|Z_s-S_\sigma|^2\right]
       &\le4\mathbb E[\mathbf1_{E_\sigma}\varphi
                                      |S_\zeta-S_\sigma|^2]\\
       &\le C_\delta r^3 H\,\mathbb P(E_\sigma).
 \end{aligned}
$$
选择 $E_\sigma$ 上、$X_s\in A^+$ 时第一次 $|Z_s-S_\sigma|$ 大于给定门槛的表值。在所选成功事件上由 (1) 首式，原测度的质量至多为新测度质量除以 $c_K\Phi(r)$。对门槛积分后得到
$$
   \mathbb E\left[\mathbf1_{E_\sigma}
         \sup_{X_s\in A^+}|Z_s-S_\sigma|^2\right]
                      \lesssim_{K,\delta}\frac H{D(r)}
                                                \mathbb P(E_\sigma).
$$
这里 $\mathbb P_g$ 下的极大值可用 $\sigma$ 以后的所有表值，而原测度只取这个胞内的表值。由 (1) 两式和条件 Jensen，在胞内还逐次有
$$
                    |Z_s-S_s|^2\le C_{K,\delta} h_s/D(r).
$$

## 全部胞

写 $E=\{\sup_s h_s\le H,\ X_{[0,L]}\subset K\}$，上确界可按一份包含有限表的稠密表取。以 $\omega_A$ 表所有 $X_s\in A^+$ 的 $S_s$ 值的振幅，空集记零。上节两式相加后逐胞求和，得
$$
            \boxed{\quad
             \mathbb E\left[\mathbf1_E\sum_A\omega_A^2\right]
                       \lesssim_{K,L,\delta}
                              \frac H{\Phi(r)D(r)} .
                \quad}                                               \tag{2}
$$
事实上 $\sum_A\mathbb P(E_\sigma)$ 至多为所有走过的五倍胞的数目均值。按[空间位移计数 (4)](oscillation.md#空间位移的计数)从最近所选位置移动超过 $r$ 就再取一项。任一所取点附近半径 $r$ 的球只遇到有界多个五倍胞，故计数的均值至多 $C_L/\Phi(r)$。

令有限表加密。先取稠密表上的所有读数，再由右连续性扩到全部时刻，$A^+$ 开且可预先加入末点 $L$。因空间距离小于 $r$ 的任意两点必同时落在某个 $A^+$ 中，(2) 控制
$$
                \sup_{s,t:\ |X_s-X_t|<r}|S_s-S_t|^2 .
$$
在第一个假设下，选 $r\downarrow0$ 使 (2) 右边趋零，得一致连续性及同点取同值。在第二个假设下取二进 $r$，右边再乘 $r^{-2\gamma}$ 后可和，得到所述 Hölder 模数。最后按[放大终窗](oscillation.md#靠近一次的费用)耗尽 $K$ 与 $H$。由一致连续性延拓到空间闭包即可。
