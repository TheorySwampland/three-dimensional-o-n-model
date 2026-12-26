# 临界二荷给出的真实邻温响应上界

研究推导，待复核。三维最近邻，固定 $N\ge2$。沿用[两枚外腿](outer.md)的记号及其常数，在临界零场定义
$$
    \Theta(t)=\min\big(\{1\}\cup
                 \{\theta_r:1\le r\le c' t^{-\kappa}\}\big),
                            \qquad 0<t\ll1 .
$$
$c'$ 固定充分小。写 $M_\beta(h)$ 为真实齐次正场的磁化，$\chi(\beta)$ 为零场周期极限的**点积**二点和，发散时取 $1/\chi=0$。所有式子只用 $\beta_*$ 是首次发散点，不要求发散集为区间。

## 真实温度的结论

全部分量数都有
$$
 \boxed{\qquad
     M_{\beta_*}(h)\ \ge\ c h^{5/11}\Theta(h)^{-6/11}.
        \qquad}                                                      \tag{1}
$$
若 $2\le N\le4$，在 $|\beta_i-\beta_*|\le t$，$0<h\le t$ 时，还有
$$
 \boxed{\begin{aligned}
   \left|\frac h{M_{\beta_1}(h)}-\frac h{M_{\beta_2}(h)}\right|
     +\left|\frac1{\chi(\beta_1)}-\frac1{\chi(\beta_2)}\right|
          &\le C|\beta_1-\beta_2|\Theta(t),\\
   |\partial_\beta P_{\beta_i}(h)|
          &\le C M_{\beta_i}(h)^2\Theta(t),\\
   \chi(\beta_*\pm t)&\ge c[t\Theta(t)]^{-1} .
 \end{aligned}}                                                      \tag{2}
$$
这里 $P_\beta(h)$ 是每点增压。最后一行在右侧可和时也有内容。它仍允许存在磁化率有限的右邻点。

若 $\inf_r\theta_r=0$，则 (1) 给 $M_{\beta_*}(h)/h^{5/11}\to\infty$，(2) 给相应分量数下 $t\chi(\beta_*\pm t)\to\infty$。若 $\Theta(t)\le C t^\epsilon$，两者都有严格幂次增益。举例，设
$$
           p=\limsup_l\log_l(l^3 b_l),\qquad
                 x_-=\liminf_l\log_l X_l .
$$
当 $p<x_-$ 时，选 $2<\rho<3$，由 $X_l\gtrsim l$ 及 $m(r)\le C_\eta r^{\max(3-\rho,p+\eta)}$ 得此幂次条件。只要求 $p<\limsup_l\log_l X_l$ 时，也有 $\inf_r\theta_r=0$。在 XY，直接由[全方向二荷比的严格幂降](../../../ising-to-o-n/work/xy-cft/drift/cone.md#全部方向和全部远腿的相对幂降)就有幂次条件。确实对 $l\le r$ 用 $l^3 b_l\lesssim l^{-\delta} X_l$，将最大值在 $l=r^\epsilon$ 分开。小端直接用 $b_l\lesssim1$，贡献至多 $C r^{2-\rho+\epsilon\rho}$，另端至多 $C r^{-\epsilon\delta}$。这里不在更大分量数假设这种幂降。

反过来，全部 $N$ 下即便只在**某一列** $h\downarrow0$ 有 $M_{\beta_*}(h)\le C h^{5/11}$，对每个固定 $3/2<\rho<3$ 仍必有
$$
                         r^3 B(r)\gtrsim_\rho X_r
                              \quad\text{对全部 }r\ge1 .            \tag{3}
$$
特别在每个 $B(r)\le C_0 b_r$ 的二荷纪录都有 $b_r\asymp X_r/r^3$，由 $b_r\lesssim g_r\lesssim X_r/r^3$。这不需要[全部小场取到同一上指数](record.md#在磁化率端点取到五比十一上指数的必要条件)。

## 证明

记 $A_{ij}=\langle X_iX_j-Y_iY_j\rangle_{\beta,h}$。由[两枚外腿 (2)](outer.md#真实正场与真实零场)和同号上界，有限周期上 $|\beta-\beta_*|\le t,\ 0<h\le t,\ L^{-1}\le t$ 时
$$
        0\le A_{00},A_{0,e_1}\le C\Theta(t) M^2 .
$$
此处减小 $c'$ 以吸收 $3^\kappa$。同号上界可由[弱场谐波的幂次比较](../disorder/average.md)及[近邻的有界步移动](outer.md#两次使用同一枚外腿)得到。取 $\beta=\beta_*$，送大周期，由[全分量弱场下界 (1)](../disorder/average.md#任意分量数下的弱场幂次下界)，$A_{00}\ge c h^{5/6} M^{1/6}$。合并即为 (1)。

现在取 $N=3,4$。在有限周期，按[倾斜投影的倒数界 (2)](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#一均匀场)，
$$
    |\partial_\beta M|\le C A_{0,e_1}/h,\qquad
    |\partial_\beta M|\le C\partial_h A_{0,e_1} .
$$
第二式积分于场得 $|\partial_\beta P|\le C A_{0,e_1}$。对 $N=2$，写 $K_{ij}=\langle Y_iY_j\rangle$，则
$\partial_\beta M=3\partial_h(A_{0,e_1}+2 K_{0,e_1})\ge0$ 用 Ginibre。$K$ 随正场不增，因为给定各点 $|X_i|$ 后两轴符号独立，半径律有格条件，正场配分比逐坐标不减，$Y$ 条件二点不增。另一方面 $h\partial_h A_{0,e_1}\le 2 A_{0,e_1}$，用[圆周的同号比较](../disorder/average.md#角模型的局部导数)的两枚同号标签。因此前两式也都成立。

得到 $|\partial_\beta(h/M)|\le C\Theta(t)$。在 $\beta$ 上积分，保留正场或在固定体积先令 $h\downarrow0$ 得 $h/M\to N/\chi_L$。随后送偶周期，零场倒数用[周期磁化率的可和判据](../../../ising-to-o-n/work/phase-diagram/susceptibility.md)，可和时有一致指数尾，不可和时用非负性和局部收敛。真实键能极限按[长短键检验](../response/criterion.md)识别，得到 (2)。

## 对固定记录上的弱侧

对全部有限 $N$，若保留实际 $hX$ 记录、仅把正交活动块的逆温改为 $\beta-\delta$，在上面同一范围可把[实际场腿步数 (4)](../percolation/field.md#轴外正场下的冻结磁化率)写成
$$
     S\ge \Xi^\perp_\delta(h)
         \ge S\exp[-C\delta\Theta(t) S],
           \qquad S=M_\beta(h)/h,\quad 0\le\delta\le\beta/2 .
$$
这是 (1) 的外腿估计在另一处的应用。将此处 $S$ 改为另一温度的真实值，仍须处理记录重权。上面 (2) 在二至四分量独立地用到了真实热导数比较。
