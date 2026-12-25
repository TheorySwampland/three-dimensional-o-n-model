# 两条格林核路径在公共指标上的次序

研究推导，待复核。沿用[临界标记数附近的条件核](kernel.md)。取 $\alpha-15\le s\le\alpha+3$，$\alpha$ 充分大，所有真子集的有向 $R$ 非负。固定四个外端点 $i,j,k,l$（允许重合），仍写 $D_*=H_{ik}H_{lj}$。本页在假设
$$
                         R^S_{ij;kl}<0                                \tag{1}
$$
时证明两条定量性质。第一条识别标记的次序，第二条给出比只估计路径碰撞更多的正项。

## 两种亏损

定义
$$
 \begin{gathered}
   r_x=A_{ix}A_{xk}/A_{ik},\qquad t_x=A_{lx}A_{xj}/A_{lj},\\
   p_{xy}=A_{ix}A_{xy}A_{yk}/A_{ik},\qquad
   q_{xy}=A_{lx}A_{xy}A_{yj}/A_{lj},\qquad C_{xy}=p_{xy}q_{yx},\\
   d_0=s^{-1}\sum_x(1-r_x t_x),\qquad
   d_1=s^{-2}\sum_{x\ne y} C_{xy},\qquad d=d_0+d_1 .
 \end{gathered}
$$
求和在 $S$ 中。各个 $r,t,p,q,C$ 都在 $[0,1]$。$r_x,t_x$ 是格林核从 $i$ 到 $k$ 和从 $l$ 到 $j$ 的两条桥分别先经过 $x$ 的比例。$p_{xy},q_{xy}$ 要求先经过 $x$ 再经过 $y$，允许此前或其间还有别的经过。相反次序的权积由 $C_{xy}$ 记录。

取 $B=B^S$，用 $w$ 表示 $w^S$，令
$$
  \mathcal L=\frac{1}{D_*}
       \sum_{\gamma\cap\tau=\varnothing} w_{ij}(\gamma) w_{lk}(\tau)
        \left(\frac{p_{S\setminus(\gamma\cup\tau)}p_S}
          {p_{S\setminus\gamma}p_{S\setminus\tau}}-1\right)\ge0.
$$
这里带集合下标的 $p$ 是积和式。结论为
$$
        \boxed{\qquad
             d=O(\alpha^{-1}),\qquad b\le C d,\qquad
                         \alpha \mathcal L\ge c d_1 .
                         \qquad}                                   \tag{2}
$$
特别是末式在 $d_1$ 极小时仍保留相对下界。以下不给 $d_1$ 任何预定正下界。

## 用完单个相交标记的代价

由[基础界 (1)](kernel.md#记号及基础界)及其 (6)、(8)，有
$$
   B_{ik,lj}/D_*\ge1-O(1/\alpha),\qquad
       \frac{\alpha X_{ij,lk}}{D_*}\le
       \alpha(\alpha+1)^{-2}s \big[1-c d_0+O(1/\alpha)\big].
$$
此处 $b$ 只用到有界。由 $R^S_{ij;kl}=B_{ik,lj}-\alpha X_{ij,lk}$ 及 (1)，有 $d_0=O(1/\alpha)$。

为了处理 $d_1$，对 $U\subseteq S-x$ 写
$$
       D_x(U)=1-\frac{R^U_{xx;kl}}{H^U_{xk} H^U_{lx}}\in[0,1].
$$
在一条 $i$ 到 $j$ 的路径 $\gamma$ 中按次序删除内部标记，$U_x$ 为刚删完 $x$ 所余的集合。由[单步增量](scale.md#路径碰到同一个标记)，
$$
 \frac{\alpha X_{ij,lk}}{D_*}
   =\frac1{D_*}\sum_\gamma w_{ij}(\gamma)
           \sum_{x\in\gamma}
            \frac{H^{U_x}_{xk}H^{U_x}_{lx}}{H^{U_x}_{xx}}\,
                                             (1-D_x(U_x)).
$$
把 $1-D_x(U_x)$ 换成一，所得上界至多 $1+O(1/\alpha)$。具体地，两分子不超过全表值，分母的倒数至多为 $H_{xx}^{-1}(1+C|\gamma|/\alpha)$，用[单步比 (2)](kernel.md#记号及基础界)及 $|\gamma|\le s$。余项用同页 (4) 及 $A_{ix}A_{xj}A_{xk}A_{lx}\le A_{ik} A_{lj}$ 得 $O(1/\alpha)$。主项对每个 $x$ 用 $T_{ij}(x)\le\alpha^{-1}(1+O(1/\alpha))H_{ix}H_{xj}/H_{xx}$，再用 (2) 的三点界即得。

因此被丢掉的非负和为 $O(1/\alpha)$。只取长一的 $\gamma=(x)$、长二的 $\gamma=(x,y)$ 中最后一次删除，分别得到
$$
 \frac1\alpha \sum_x r_x t_x D_x(S-x)
 +\frac1{\alpha^2}\sum_{x\ne y} C_{xy}D_y(S-x-y)
              \le C/\alpha .                                       \tag{3}
$$
确实 $p_{S-x}/p_S\ge c/\alpha$，$p_{S-x-y}/p_S\ge c/\alpha^2$，用 $H_{xx}\le3$。第二项系数还用了
$A_{ix}A_{xy}A_{yj} A_{yk}A_{ly}\ge C_{xy} A_{ik}A_{lj}$，只需在 $A_{yj}$ 上插入 $x$。

在 $S-x$ 上计算 $D_x$，由 $B^{S-x}_{xk,lx}\le H^{S-x}_{xk}H^{S-x}_{lx}$，保留 $\alpha X^{S-x}_{xx,lk}$ 中内部标记只有一枚 $y$ 的路径，得
$$
 D_x(S-x)\ge\frac{c}{\alpha}\sum_{y\ne x}
    U_{xy}\frac{A_{yk}A_{ly}}{A_{xk}A_{lx}}
                                  (1-D_y(S-x-y)).
$$
与 $r_x t_x$ 相乘，求和项的矩阵因子恰为 $C_{xy}$。代入 (3)，得 $d_1=O(1/\alpha)$。再由
$$
          C_{xy} C_{yx} = U_{xy}^2 r_x t_x r_y t_y
$$
得 $U_{xy}\le (C_{xy}+C_{yx})/2+(1-r_xt_x)+(1-r_yt_y)$。这证明 $b\le C d$。

## 两条不相交的短路径

取 $x\ne y$，设
$$
     h_{xy}(z)=\frac{U_{xz}U_{zy}}{U_{xy}}\le1,\qquad
                 m_{xy}=s^{-1}\sum_{z\in S}h_{xy}(z).
$$
若 $m_{xy}\le9/10$，则
$$
         R^{S-x-y}_{xx;yy}\ge c A_{xy}A_{yx} .                        \tag{4}
$$
事实上此处要估计的两种直接比例是 $A_{xz}A_{zy}/A_{xy}$ 与 $A_{yz}A_{zx}/A_{yx}$，乘积就是 $h_{xy}(z)$。用[单标记界 (6) 及三点比较 (8)](kernel.md#同一个有向格林核的精度)，对 $R^{S-x-y}_{xx;yy}/(H^{S-x-y}_{xy}H^{S-x-y}_{yx})$ 给出下界
$$
 1-\frac1{\alpha+1}\sum_{z\in S-x-y}\big[1-c(1-h_{xy}(z))\big]
                          -O(1/\alpha).
$$
去掉两处标记只影响和的常数项，故对充分大的 $\alpha$ 得 (4)。

在 $\mathcal L$ 中只留 $\gamma=(x),\tau=(y)$，括号由[两标记导数公式](bridge.md#两条有向边)为
$$
           \frac{ R^{S-x-y}_{xx;yy} }
                {\alpha H^{S-x-y}_{xx} H^{S-x-y}_{yy}} .
$$
故由 (4)，
$$
     \alpha\mathcal L\ge c\alpha^{-2}
               \sum_{x\ne y:\ m_{xy}\le9/10} C_{xy}.                \tag{5}
$$

对每个固定 $x$，称 $m_{xy}>9/10$ 的 $y\ne x$ 为坏点。坏点少于 $s/3$。否则令坏点数为 $k\ge s/3$，坏点 $y,z$ 上的 $h_{xy}(z)$ 平均大于 $1-s/(10k)\ge7/10$。但 $h_{xy}(z)h_{xz}(y)=U_{yz}^2$，用 $ab\ge a+b-1$ 得 $U_{yz}^2$ 在该集上的平均大于 $2/5$。这与 $b=O(1/\alpha)$ 及对角只占 $1/k$ 矛盾。

每个坏点 $y$ 仍有至少 $s/3$ 个非坏点 $z\ne x$ 满足 $h_{xy}(z)\ge1/2$。而 $C_{xz}\ge C_{xy} h_{xy}(z)$，这是在 $p_{xz}$ 中从 $z$ 至 $k$ 经 $y$，在 $q_{zx}$ 中从 $l$ 至 $z$ 经 $y$。故对每个 $x$，坏点的 $C_{xy}$ 和至多为非坏点之和的固定倍。代入 (5) 得 (2)。
