# 对数距离的极小圆盘和谱边系数

**条件定理，研究推导待复核。** 取[二次正则变化时的两份横向流](logarithm.md#尺度)的 (1) 与全部尺度。记
$$
          B_2=\frac{4a}{9\pi},\qquad
          r_*=(8B_2/h)^{1/4},\qquad K_2=\sqrt{2h B_2}.
$$

## 极小流

[两份极限作用量 (3)](logarithm.md#结论) 的唯一极小流在两侧及几乎处处的 $0<s<1$ 均相同，
$$
   \boxed{\quad
        \rho(s,z)=\frac{2}{3\pi r_*^2}
                     \left(1-\frac{|z|^2}{3 r_*^2}\right)_+,\qquad
                          u(s,z)=z\rho(s,z)/2 .
   \quad}                                                          \tag{1}
$$
极小值为 $K_2$。由此[真实带荷磁通的双份读数](logarithm.md#结论)在速度 $L^3\Lambda(D)$ 指数集中到这两份值。这里仍是先送第一重倍率 $L$ 和格距层，再送 $D$。

证明可用[各截面的恒等式 (7)](logarithm.md#平面逼近)直接消去 $j$，最优 $j=0$。对任一片，给定均方根半径 $r$，由[径向二阶矩的支撑线](shape.md#径向二阶矩)取 $p=2$，最小费用为
$$
                     h r^2/8 + B_2/r^2 .
$$
唯一最优 $r$ 为 $r_*$，片费用为 $K_2/2$，两份之和如上。

## 距离与谱边

记 $H(D)=M(D)-hD$，$B_{\rm spec}$ 为[绝对质量带](spectral.md#不除以二点的能带)的费用。则
$$
      \boxed{\quad
           H(D)\sim K_2\Lambda(D),\qquad
           B_{\rm spec}(h+\delta)\sim K_2\Lambda(D_\delta).
      \quad}                                                       \tag{2}
$$
第一式于 $D\to\infty$，第二式于 $\delta\downarrow0$，其中 $D_\delta$ 取 $\Lambda(D_\delta)/D_\delta=\delta$ 的充分大解。$a$ 是选择尺度时的参考系数，换 $a$ 会按反平方根改动 $\Lambda$ 的主项，乘积的实际读数不变。

第一式是[极小值收敛](logarithm.md#结论)。由[尺度式 (2)](logarithm.md#尺度)，$D\Lambda'(D)/\Lambda(D)=\ell(D)/\Lambda(D)\to0$，所以大解存在唯一，且对 $D\ge D_\delta$ 有 $\Lambda(D)\le\Lambda(D_\delta)(D/D_\delta)^{1/2}$。考查 $\sup_D[H(D)-\delta D]$。对固定 $C>(2K_2+1)^2$，$D>C D_\delta$ 的贡献非正，剩余由 $H(C D_\delta)\sim K_2\Lambda(D_\delta)$ 控制。下界用 $D=\eta D_\delta$，固定 $\eta>0$ 再趋零，得到第二式。未用导数的等价渐近。

例如假设 $F(s)\sim a s^2(\log(1/s))^{-\eta}$，$\eta\le2$。在大 $t$ 直接取
$$
        r(t)=\sqrt t\,(\log t)^{-\eta/4},\qquad
        \Lambda(D)\sim
            \begin{cases}
                (\log D)^{1-\eta/2}/(1-\eta/2),&\eta<2,\\
                \log\log D,&\eta=2.
            \end{cases}
$$
此时 $\log D_\delta\sim\log(1/\delta)$，故第二式只须把第一式中的 $D$ 换成 $1/\delta$。通常的二次余项给 $M(D)-hD\sim \sqrt{8ah/(9\pi)}\log D$。若另用平台右边的磁压强 $G((h+\delta)e_1)\sim c\delta^2$ 来给输入，则 $a=1/(4c)$，系数为 $\sqrt{2h/(9\pi c)}$。
