# 普通二点和与单臂的乘积纪录

**研究稿，待复核。** 三维最近邻临界自由 XY，取磁窗 Wick 反设 W。沿用[普通单臂](arm.md)记号，置 $r_i=2^i$，
$$
   A_i=r_i^{-3/2}X_{r_i},\qquad
   L_i=r_i^{3/2}P(r_i e_1),\qquad
   v_i=r_i^{3/2}b_{r_i},\quad w_i=v_i^2,\qquad J_i=A_i L_i .
$$
$d_R$ 为[普通窗亏损](../intersection/record.md)的等权盒读数。记 $p_+=\limsup_R\log_R X_R$，本页研究 $p_+>3/2$ 的分支。允许存在纯接触协方差子列。以下 $\log$ 取底二。

## 结论

固定 $0<2\kappa<\sigma<p_+-3/2$。称 $j$ 为本页的纪录，若 $2^{-\sigma j}J_j$ 不小于此前各值。这样的指标有正上密度。所有充分大的纪录处 $R=r_j$ 一致有
$$
 \boxed{\begin{aligned}
       X_s/X_R&\lesssim(s/R)^{3/2+\kappa}\qquad(1\le s\le R),\\
       b_s/b_R&\lesssim(R/s)^{7/4},\qquad L_j\asymp v_j,\qquad
                   g_R\asymp X_R/R^3,\\
       d_R &\gtrsim (1+w_j)^{-(3/2-\kappa)/(2\kappa)} .
 \end{aligned}}                                                      \tag{1}
$$
特别 $w_j\to\infty$，无需平滑或移动半径。这里第二行的比较同样只用于 $1\le s\le R$。

还可以作以下两种选择。

1. 在正上密度的纪录中，有越来越长的向外区间满足 $X_{2^lR}/X_R\ge 2^{\epsilon l}$，其中 $\epsilon>0$ 固定。这些尺度的任一磁极限都无接触项且全空间质量无穷。因而若局域，只能是**纯无质量**自由核。
2. 对任意固定 $p_+-3/2<\lambda<1$，仍在同一类纪录中可另选无穷列，使 $J_{j+l}/J_j\le 2^{\lambda l}$ 对全部 $l\ge0$ 成立。该列的任一磁极限都**没有无质量原子**。因而若局域，只能是单一正质量。

两种选择均可使用[完整磁链](../branch/identity.md)、[起点时间低尾](volume.md#起点快离)和[单臂两次插入](second.md)。任一非局域情形已能使用[分隔带零时间检验](../clock/screen.md)。若全部局域，两种选择给出不同的半径列，不能把它们合并成一个矛盾。第二种可以从第一种各自向后移动而得。

### 乘积的上指数

由[荷二次幂判据](../../large-charge/chargecriterion.md)和[单臂驻留 (1)](../../xy-threshold/dormant/residence.md#结论)，$\max(v_i,L_i)\le2^{o(i)}$。于是
$$
                       \limsup_j\log J_j/j=p_+-3/2 .                \tag{2}
$$
核实下界。取任意 $\sigma<\sigma'<p_+-3/2$，选 $2^{-\sigma' i}A_i$ 向上破纪录的指标 $n$。此时 $g_{r_n}\asymp X_{r_n}/r_n^3$，且 $A_n=\max_{i\le n}A_i$。由[跨过平台 (1)](../../embedding/association/transit.md#结论)，从固定起点到 $n$ 有 $t_{r_n}\gtrsim 2^{-o(n)}/A_n$。其中指数折扣的平方和为 $2^{o(n)}$，用刚才的 $v_i,L_i$ 上界。故 $L_n\gtrsim 2^{-o(n)}$，得到 (2)。因为 $J_{i+1}/J_i\le C$，由 $X$ 的固定倍率上界及 $P$ 轴向不增可知，沿某列 $N\to\infty$ 在 $[1,N]$ 至少有 $cN$ 个本页纪录。

## 从乘积到两种合格性

取任一本页纪录 $j$，令 $h\le j$ 最大化 $2^{-\kappa i} A_i$。由[普通纪录自动合格](record.md)在 $r_h$ 取 $\delta=3/2+\kappa$，可用 $\rho=7/4$，所以
$$
        V_h:=\max_{i\le h}2^{-(h-i)/4}v_i\lesssim L_h,\qquad
        U_h:=\max_{i\le h}2^{-(h-i)/4}A_i=A_h .
$$
同样记 $U_j,V_j$。由[平滑荷比 (1)](../../large-charge/chargeratio.md)及[单臂上界 (1)](../../embedding/association/residence-power.md#结论)，
$$
          L_j\lesssim V_j\lesssim U_j V_h/U_h
                          \lesssim 2^{\kappa(j-h)} L_h .
$$
又 $A_j\le2^{\kappa(j-h)}A_h$，故
$$
                  2^{\sigma(j-h)} J_h\le J_j
                                \lesssim 2^{2\kappa(j-h)}J_h .
$$
因 $\sigma>2\kappa$，$j-h$ 一致有界。固定倍率比较及 $h$ 的最大性把 $A$ 的向内界传给 $j$。再用一次[普通纪录自动合格](record.md)，即得 (1) 前两行。对有界的 $h$ 可直接扩大所有常数。

## 只用实际单臂的一次修正

取 $R=r_j$ 在前两行成立的半径，写 $r=2^k\le R$。由[普通磁窗时间积分 (6)](../intersection/record.md#两尺度式)可得
$$
 \boxed{\quad
 1\lesssim \frac{g_r}{a_R}d_R
    +\frac{v_j}{A_j}\sum_{i\le k} A_i L_i
    +\frac{v_j^2}{A_j^2}\sum_{i\le k} A_i^2
    +\frac{X_r}{X_R}v_j^2 .
 \quad}                                                             \tag{3}
$$
说明与原有平滑荷二和的区别。在该式 (6) 中仍用 $f=\mathbf1_{Q_R}, S=Q_{\lfloor R/2\rfloor}$。对于 $|y|\le4R$，直接用[普通单臂三角上界 (3)](../../embedding/association/three-shell.md#不同根的一次损失)，
$$
 \begin{aligned}
 H_{xf}(y)&\lesssim X_R P(y-x)+R^3 b_R G(y-x),\\
 H_{ff}(y)&\lesssim R^3 b_R X_R .
 \end{aligned}
$$
确实 $\sum_{|z|\le5R}P(z)\lesssim R^3 b_R$，将 (1) 第二行用于[单臂上界](../../embedding/association/residence-power.md#结论)后分壳求和。$G(y-x),P(y-x)$ 可分别上控以在最大范数距离的轴值，用[一访位置比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)。径向不增的两个核中一个截在距离 $r$，卷积在中心重合时最大。因此
$$
   \max_{u\in S}\sum_{x\in S,\ |x-u|<r}G(u-x) H_{xf}(y)
     \lesssim X_R\sum_{i\le k} A_i L_i
                   +R^3 b_R\sum_{i\le k} A_i^2 .
$$
零距用第一层常数吸收。这部分代回所引 (6) 并除以 $R^3 X_R^2$，正给 (3) 中的两项和。$|y|>4R$ 时照[远区](../intersection/record.md#远区)用 $V_j\lesssim v_j$ 即得最后一项。此处 $G$ 表格点二点，全部时间积分仍在原图，未用磁链的极限公式。

现在 $\sum_{i\le k}A_i L_i\lesssim J_j(r/R)^\sigma$，$\sum_{i\le k}A_i^2\lesssim A_j^2(r/R)^{2\kappa}$。所以
$$
                1\lesssim (R/r)^{3/2-\kappa}d_R+
                                         v_j^2(r/R)^{2\kappa}.
$$
取 $r$ 为 $c_*R(1+w_j)^{-1/(2\kappa)}$ 以下的最大二次幂，$c_*$ 充分小。上述量因 $w_j\le R^{o(1)}$ 在充分大 $j$ 时超过一。吸收末项得到 (1) 第三行。W 给 $d_R\to0$，故所有这些纪录都有 $w_j\to\infty$。

## 防止有限总质量

取有至少 $cN$ 个纪录的 $[1,N]$，去掉首尾各 $cN/8$ 个指标。在余下纪录中，将有某个 $1\le l\le N-j$ 满足
$$
                          X_{2^l r_j}< 2^{\epsilon l} X_{r_j}
$$
的称为坏。取最小的坏纪录及其任一见证区间，删掉此区间内全部纪录，依次重复。所选区间内部不交。每个区间长度 $l$ 至少为 $c_1/\epsilon$，因为每个纪录 $j$ 都有 $X_{2r_j}\ge (1+c_2)X_{r_j}$，由 (1) 前两行及固定倍率比较。区间中若最后一个纪录为 $i$，用其向内界得
$$
                (3/2+\kappa)(i-j)\le C+\epsilon l.
$$
故每个区间最多删去 $C'\epsilon l$ 个纪录，常数与 $\epsilon$ 无关。选定足够小的 $\epsilon>0$ 后，至少 $cN/2$ 个纪录仍在，向外下界可用的长度均至少 $cN/8$。取这些剩余指标沿 $N\to\infty$ 的并，即有第一种选择，取子列极限后每个固定 $l$ 都可用。

## 防止无质量原子

从第一种选择的任一纪录 $j_0$ 向后最大化 $2^{-\lambda i}J_i$，由 (2) 知可取到。所得 $j$ 仍为本页纪录，因 $\lambda>\sigma$。于是对任意固定 $l\ge0$，
$$
                     J_{j+l}/J_j\le 2^{\lambda l}.
$$
以 $M(t)$ 表磁极限在 $Q_t$ 上的质量，归一使 $M(1)=1$，轴向磁核仍按原来的 $g_R$ 定标。由[单臂形状 (1)](flat.md#结论)，在 $t=2^l$ 处的极限为
$$
          \lim_R J_{j+l}/J_j=M(t)G(te_1),\qquad
                         M(t)G(te_1)\le t^\lambda .
$$
这里 $J_j=X_R P(Re_1)$，无需知道荷二极限的纯二荷余项。若有无质量原子，$M(t)\gtrsim t^2$，$G(te_1)\gtrsim 1/t$，违反 $\lambda<1$。这给出第二种选择。若两种选择之间的指标距离沿某列有界，则可保持第一种向外下界至固定常数，所得同一磁极限已是非局域。若只能得到单质量核，则这个距离必须趋于无穷。
