# 仿射权的双端比较与有标记时的横向接合

**研究推导，待复核。** 有限铁磁球面图，$N\ge2$，$X,Y$ 是两根正交轴。允许沿 $X$ 正交补加任意实场。在一个有重数的标号集 $\mathcal A$ 上，标号 $a$ 落在点 $j(a)$，再给两份权
$$
 W^k=\prod_{a\in\mathcal A}(1+t_a^k Y_{j(a)}),\qquad
      |t_a^k|\le1/2,\quad k=0,1.
$$
写 $m_i^k=\langle Y_i\rangle_k$，$T_{ij}^k=\langle X_iX_j\rangle_k$，$d_a=|t_a^1-t_a^0|$。则有
$$
 \boxed{\begin{aligned}
    |m_i^1-m_i^0|
        &\le C\sum_a d_a\sqrt{T^0_{i,j(a)}T^1_{i,j(a)}},\\
   |\sqrt{T^1_{il}}-\sqrt{T^0_{il}}|
        &\le C\sum_a d_a\sqrt{T^0_{i,j(a)}T^1_{l,j(a)}} .
 \end{aligned}}                                                     \tag{1}
$$
第二行也可交换 $i,l$。零参数允许把标号删去。常数不依赖点数及重数。以下还给出同轴时的三点比较，供[独立抽样](sample.md)使用。

## 保留辅助变量

使用[球面乘权闭包](../../../ising-to-o-n/work/longitudinal-zero/symbol.md#每个点单独消去一个波算子)。每枚标号各取辅助向量 $x$ 和多项式 $-Q(x)$，其中 $Q(x)=x_0^2-|x'|^2$。按所引证明，在送走波算子中的正则参数后，**保留**各辅助变量，配分仍是实锥稳定多项式的紧一致极限。标号所给的乘子为
$$
 -Q(x+(\mathrm i X_j,-V_j)),\qquad s_j=(X_j,V_j).
$$
这里辅助变量与通常的源变量都用虚部在未来锥的管域。取右半平面变量 $p_a,q_a$，在第 $a$ 个辅助向量置
$$
       x_0=\mathrm i(p_a+q_a)/2,\qquad
       x'=\mathrm i(p_a-q_a)e_Y/2 .
$$
其余实际点的场取实边界值。允许在点 $i$ 沿闭锥方向加一个右半平面源 $w(X_i+\mathrm i Y_i)$，或单加 $wX_i$。这些特化可先加小的正 $X$ 场再传极限。配分在有限的实图处严格正，故特化不会恒为零。沿 $w$ 取对数导数再置 $w=0$，所得函数在各 $p_a,q_a$ 的右半平面乘积上实部非负，因逼近多项式的一元根都在左闭半平面。

令 $t=2c/(1+c^2)$，取 $|c|<1$ 的支。在 $|t|\le1/2$ 上有 $|c|\le2-\sqrt3$ 且 $c$ 关于 $t$ 一致 Lipschitz。在边界 $p_a=\mathrm i c,\ q_a=-\mathrm i c$ 处，乘子为
$$
       A_a=1+c^2+2cY_{j(a)}=(1+c^2)(1+tY_{j(a)}),
       \qquad (\partial_{p_a}+\partial_{q_a}) A_a=2X_{j(a)} ,
$$
末项指先微分含辅助向量的乘子再代入。两端取各自 $t_a^k$。写
$$
       U_{ia}^k=\langle X_i X_{j(a)}/A_a\rangle_k\le C T^k_{i,j(a)} .
$$
不等式与非负性由给定所有 $V$ 后的 $X$ 符号二点得到。

选 $w(X_i+\mathrm iY_i)$。对数导数在两个端点的值为 $\mathrm i m_i^k$，对应的两份偏导之和为 $2U^k_{ia}$，因为 $X$ 整体反号保持。用[多变量边界比较 (2)](../sign/julia.md#多个右半平面的边界比较)，将每个标号的两项作 Cauchy 合并，即得 (1) 第一行。

改选 $wX_i$，另乘 $1+zX_l$，$\Re z>0$。该乘法仍保右半平面无零性。在 $l$ 的实纵场变量 $r$ 上作用 $1+z\partial_r$，由对数导数实部非负可见非零，先对多项式作此操作再送极限即可。取关于 $w$ 的对数导数，在两端分别用 $z=0,\mathrm i R$。读数为 $0,\mathrm i R T^1_{il}$，$z$ 偏导为 $T^0_{il},T^1_{il}$。辅助变量两份偏导之和分别为
$$
       2U^0_{ia},\qquad
       2(U^1_{ia}+ R^2 T^1_{il} U^1_{la}) .
$$
这次用同一边界比较，除以 $R\sqrt{T^1_{il}}$ 送 $R\to\infty$，得到第二行的正向差，分母为零时该差本来非正。交换两份图及两个端点得到相反向，证明 (1)。

## 接合

以下 $N\ge3$，实场都沿 $Y$，允许变号，所有标记仍沿 $Y$。在一份权上略去上标。记 $D_x$ 为 $x$ 的普通边强之和。则
$$
       \boxed{\qquad
            T_{ij}\ge e^{-4D_x}\frac{T_{ix}T_{xj}}{T_{xx}} .
             \qquad}                                                \tag{2}
$$
这一步只需至少两根空轴，因而可用迹简化[有空轴时的三点乘积下界](../sign/bridge.md)。若 $i$ 或 $j$ 是 $x$，显然成立。以下固定 $s_x=u$，写 $u_\perp$ 为在 $Y^\perp$ 上的投影，$e$ 为其方向，$u_\perp=0$ 时任取。余图的场在 $Y,e$ 平面内，取单位轴 $Z$ 垂直于该平面。写
$$
     K_{ij}(u)=\langle Z_i Z_j\rangle_u,\qquad
     a_i(u)=\sum_{v\sim x}J_{xv} K_{iv}(u).
$$
绕 $e,Z$ 平面整体转动，得 $\langle \Pi_{Y^\perp}s_i\rangle_u=u_\perp a_i(u)$。由[实场的最后一轴比较](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，沿 $e$ 的协方差至少 $-K_{ij}(u)$。将 $Y^\perp$ 的 $N-1$ 个方向取迹，另有 $N-2$ 项均为 $K_{ij}(u)$。所以
$$
 (N-1)T_{ij}\ge
      \mathbb E[|u_\perp|^2 a_i(u)a_j(u)]+(N-3)\mathbb E K_{ij}(u).
$$
又 $a_i(u)$ 只依赖 $u\cdot e_Y$。对任意两组 $u$ 可先绕 $Y$ 旋到同一平面，使两图用同一个 $Z$。给定与 $Z$ 正交的投影后符号二点非负，改动邻场的指数振幅至多 $4D_x$，故 $K_{iv}(u)\le e^{4D_x}K_{iv}(u')$。现在按原边缘乘 $|u_\perp|^2/[(N-1)T_{xx}]$ 归一得 $\nu$，有 $T_{ix}=T_{xx}\nu a_i$。由 $\nu(a_i a_j)\ge e^{-4D_x}(\nu a_i)(\nu a_j)$ 得 (2)。特别对任意非负列 $g$，写 $H_i=(Tg)_i$，便有 $T_{xj} H_x\le e^{4D_x}H_j$。
