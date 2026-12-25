# 三枚零向量与全弱端的选择

**有限图推导，待复核。** 取任意有限零场铁磁球面图，分量数 $N\ge3$，允许各点半径不同。结论也可在至少三根空轴、其余轴有实线性场的图上使用。这里把[非线性本征值](../slow/circuit.md#计算同圈的费用)中依靠 XY 单调性的比较改用不同零向量的交错，再把求本征值的步骤改成逐点删除。由此能在保留三次时间的同时，让**所有弱端的真实概率**都有统一正下界。不假定磁窗渐近高斯。

## 三圈的比较

沿用[四枚零向量的约定](cycle.md#记号与结论)，$Y,Z,U$ 为三根空轴的实际坐标乘 $\sqrt2$，$z=(Y+\mathrm iZ)/\sqrt2$。取任意非负窗 $a,b,c$，包括点窗。记
$$
   G_{ab}=\langle Y_aY_b\rangle=\langle z_a\bar z_b\rangle,
   \qquad B_a(b,c)=\tfrac12\langle z_a^2\bar z_b\bar z_c\rangle,
   \qquad K_{ab}=B_a(b,b)=K_{ba}.
$$
令 $L_{abc}$ 为三对有标签的[指定普通桥](../traceaxis/active.md#普通链的绝对时间) $ab,bc,ca$ 共同使用同一余图的质量。每一端按所在窗加权，位置可重合。则
$$
 \boxed{\qquad
       L_{abc}\le \big[\sqrt{K_{ab}K_{ac}}+B_a(b,c)\big]G_{bc}
                   \le 2B_a(b,c)G_{bc} .
       \qquad}                                                     \tag{1}
$$

先记录一个可重复使用的交错式。对任意有限枚标签 $j$ 各取非负窗 $f_j$ 和平面单位向量 $e_j$，写
$$
    X_j=Y_{f_j}+\mathrm i e_j\cdot(Z_{f_j},U_{f_j}),
    \qquad d_{jk}=1-e_j\cdot e_k .
$$
如[四圈比较](cycle.md#四圈比较)，任一混合矩按配对展开，每对的权是 $d_{jk}$ 乘普通桥权，故非负且 $d_{jj}=0$。固定一枚标签 $a$，令 $H=\sum_{j\ne a} r_j X_j$，$r_j\ge0$。有
$$
    [t^{2l+2}]\langle X_a^2 e^{tH}\rangle
      \le \tfrac12\langle X_a^2 H^2\rangle
                    [t^{2l}]\langle e^{tH}\rangle\qquad(l\ge0).
                                                                    \tag{2}
$$

为证，可先用严格正窗、互异方向和正 $r_j$，至少有一枚 $j\ne a$。在[球面锥管的稳定多项式逼近](../../continuity/cone-source.md#实铁磁图)中代入 $sX_a+tH$。当 $\Re s,\Re t>0$ 时，各点的第一轴外场实部至少是其余外场虚部的长度。对边界情况先补入严格正小量，再用 Hurwitz 撤去。故所得各多项式在右半平面的乘积上稳定或恒零，常数项最终不为零。先对 $s$ 求 $m=0,1,2$ 次导数，再取 $s=0$，得到趋于
$$
                  F_m(t)=\langle X_a^m e^{tH}\rangle
$$
的三个稳定多项式。原点重数最终恰为 $m$。确实逼近中的单点多项式及各向同性边的二阶微分都保持三根空轴的共同正交对称性。在这三轴同时反号下第 $m$ 个多项式有奇偶性 $(-1)^m$，且 $m=2$ 时常数项由 $d_{aa}=0$ 消失。三者的 $m$ 次首项系数极限均正，由两根标签间的正收缩可知。各多项式系数为实，虚部轴同时反号即得。

相邻之比的实部非负，因为它是对 $s$ 的对数导数在 $s=0$ 的特化。去掉原点幂及首项系数后，各多项式因子为 $1+\lambda_j t^2$，按 $\lambda_j$ 降序排并补零。由[原点重数增加时的交错](../../large-charge/uniformtilt.md#保留两侧的交错)，各 $\lambda_j$ 逐项不增。比较初等对称式并取极限即得 (2)，以上附加限制可由连续性撤去。

在 (2) 中用三个相隔 $120^\circ$ 的方向，异标签间均有 $d_{jk}=d=3/2$。取 $H=r X_b+r^{-1}X_c$ 及 $l=1$。左边只取两枚 $b$ 与两枚 $c$ 的项，八种配对均为目标三圈，故至少为 $2d^3 L_{abc}$。右边为
$$
           d^2\big[r^2 K_{ab}+2 B_a(b,c)+r^{-2}K_{ac}\big]
                                       d G_{bc}.
$$
对 $r>0$ 取下确界即得 (1) 第一式。第二式来自[一访的矩阵](../traceaxis/active.md#一访的矩阵)，其中固定的负荷取窗 $a$，有实场时用[两个独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)。$B_a$ 至多有一个正特征值，非负对角和非负混合项遂给 $B_a(b,c)^2\ge K_{ab}K_{ac}$。同一矩阵式给 $B_a(b,c)\le 2G_{ab}G_{ac}$，只须将 $G_{a\cdot}G_{a\cdot}^{\mathsf T}-B_a$ 的混合项取绝对值，用两对角的几何平均上界。

## 逐点删除

取非负时间速率 $v$，记
$$
   w_i=\Big(\sum_j v_j G_{ij}^2\Big)^{1/2},\qquad
   H_0^2=\sum_i v_i w_i^2,\qquad
   M_3(S)=\sum_{i,j,k\in S}v_i v_j v_k L_{ijk}.
$$
以下 $M_3$ 表全图量，设 $M_3>0$。零半径及零速率位置可先略去。令
$$
       \delta=\frac{M_3}{24 H_0^2},\qquad
       p(S)_i=\mathbf1_{\{i\in S\}}v_i w_i,\qquad D_S=\operatorname{diag}(v\mathbf1_S).
$$
存在 $S$，使 $p=p(S)$ 满足
$$
 \boxed{\quad
      M_3(S)\ge \tfrac12 M_3,\qquad
      \tfrac18 M_3\le G(p,p)\le H_0^3,\qquad
      D_S Gp\le H_0 p,\qquad
      v_i B_i(p,p)\ge\delta p_i G(i,p)\quad(i\in S).
      \quad}                                                      \tag{3}
$$

确实，从全体开始。若 $p=p(S)$ 使最后一式在 $i$ 处失败，就删除 $i$。在删除前，对该行写
$$
   T_i(p)=B_i(p,p)/G(i,p),\qquad A_{ij}=\partial_j T_i(p).
$$
分母由 $p_i>0$ 和 $G_{ii}>0$ 保证。由[非线性映射及混合上界 (7)](../slow/circuit.md#一个混合方向的点态上界)有
$$
     A_{ij}\ge0,\qquad \sum_j A_{ij}p_j=T_i(p),\qquad
     B_i(j,k)\le G_{ij} A_{ik}+G_{ik} A_{ij}.
$$
故利用三圈对称性、(1) 及 Cauchy，这次删除的损失至多为
$$
 \begin{aligned}
    3v_i\sum_{j,k\in S}v_j v_k L_{ijk}
       &\le12 v_i\sum_{k\in S}v_k A_{ik}
                          \sum_{j\in S}v_j G_{ij}G_{jk}\\
       &\le12v_i w_i T_i(p)
        \le12\delta v_i w_i^2 .
 \end{aligned}
$$
完全删光的总损失也至多为 $M_3/2$，故在非空集合停下。对任意 $S$，用 $B_k(i,j)\le2G_{ki}G_{kj}$ 和同一次 Cauchy 得
$$
         M_3(S)\le 4\sum_{i,j\in S}v_i v_j G_{ij}w_i w_j=4G(p,p).
$$
又 $G(i,p)\le w_i H_0$，即得 (3) 余下两个上界。沿用[本征值的变分式](../slow/circuit.md#非线性映射)，对角加权映射 $p\mapsto \operatorname{diag}(v)T(p)$ 的本征值至少为 $\delta$。若只求本征值，在该页的排序证明里以 (1) 替换原 (8)，并用 $\sqrt{v_i}\delta_i$ 作各点窗，直接得 $M_3/(12 H_0^2)$。

## 实际概率

取任意非负弱端 $u$，$\mu_{u,p}$ 为普通桥质量，令 $x=\sum_{i\in S}v_i T_i^\gamma$。有绝对常数 $c>0$ 使
$$
     \boxed{\quad
        \mu_{u,p}\{x\ge\delta/4\}
                  \ge c\,\frac{\delta^2}{H_0^2}G(u,p)
                      \qquad\text{同时对一切 }u\ge0.
        \quad}                                                     \tag{4}
$$
确实 $A_{ij}\ge0$ 给 $2B_i(u,p)\ge T_i(p)G(i,u)$，乘 $v_i$ 对 $i\in S$ 求和，由 (3) 得 $\int x\,d\mu_{u,p}\ge\delta G(u,p)/2$。另一方面[普通桥二访 (2)](cycle.md#记号与结论)结合 $(D_S G)^2 p\le H_0^2 p$ 给
$$
                \int x^2\,d\mu_{u,p}\le C H_0^2 G(u,p).
$$
在 $x\ge\delta/4$ 上用 Cauchy 即得 (4)。需有 $H_0$ 一致上界和 $M_3$ 一致正下界才给定标后的常数，单有二荷的上界尚不能直接使用此式。
