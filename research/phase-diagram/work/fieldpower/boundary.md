# 两平面的端点转动有一侧只需近处

研究推导，待复核。四分量三维最近邻偶周期图。用[真实球面前缀](physical.md)的同阶序列及由场至 $x$ 的测度 $\mathcal Q_x$，$M=u^5,\ h\asymp u^{11}$。以 $L_{xi}$ 记原图未削弱时有场的横向单轴核。给定当前真实削弱表 $p$ 后，把同向场 $h p_i$ 接至一个自由点 $y$，作 $O(4)$ 图。$p_y=1$。写 $z,w$ 为两个正交平面的复坐标，$r_i=|z_i|^2$，$\mathbb E_p$ 为当前图全部 $r$ 的平均，包含 $y$。给定半径表后两图为独立圆周。置
$$
        G_{ij}=\langle z_i\bar z_j\mid r\rangle,\qquad
        H_{ij}=\langle w_i\bar w_j\mid r\rangle,\qquad
        X=G_{xy},\quad Y=H_{xy},\quad b_i=G_{yi}H_{xi}.
$$
这些量含有 $r$ 的平方根，不另乘 $p$。$h$ 从始至终是未改动前的齐次场强。

## 结论

固定 $0<c<C$，置 $f=(X-cu)_+\wedge(C-c)u$。对任意 $7<\gamma<10$ 有
$$
    \boxed{\quad
    \sum_{i\ne x,y:\ L_{xi}\le u^\gamma}
        \mathcal Q_x\mathbb E_p[b_i\partial_{r_i} f]
                           \le C_c\,u^{13+\gamma-7} .\quad}          \tag{1}
$$
在[真实磁化放大 (4)](physical.md#同阶序列)所取的一批表上，选 $c$ 充分小、$C$ 充分大后，
$$
       \mathcal Q_x\!\left(\mathbf1_{\rm hot}
            \mathbb E_p\sum_{i\ne y} b_i\partial_{r_i} f\right)
                                 \gtrsim u^{13}.                    \tag{2}
$$
因此这份转动的大部分在 $L_{xi}>u^\gamma$ 的位置完成，允许读到 $x$ 本身。这和[从一侧扣除](forward.md)的幂次一致，证明时还要处理 $H_{xi}$ 中经场而断开的部分。

为说明 (2)，在各点作共同无穷小复转动 $\bar w\mapsto\bar w-\epsilon\bar z,\ z\mapsto z+\epsilon w$，另两种坐标不动。分部 $z_y\bar w_x f$ 得
$$
               \mathbb E_p \sum_i b_i\partial_{r_i} f
                                      =\mathbb E_p (X-Y)f .
$$
由平面内 Ginibre，各项非负。共同旋转给 $\mathbb E_p X=m_x(p)/2$，$\mathbb E_p XY$ 是 $A_x(p)$ 的固定倍数。确实给定 $s_y$ 后 $\langle z_x w_x\mid s_y\rangle=A_x(p)z_y w_y$。同样 $\mathbb E_p\langle z_x^2\bar z_y^2\mid r\rangle$ 为 $A_x(p)$ 的固定倍数，故 $\mathbb E_p X^4\le C A_x(p)$。于是当 $m_x(p)\asymp u,\ A_x(p)\asymp u^4$ 时，$\mathbb E_p (X-Y)f\gtrsim u^2$。在 $i=y$，$0\le r_y\partial_{r_y}X\le X$，由显式半径和圆周实场尺度导数上界，故该项至多付 $\mathbb E_p XY$。按[真实前缀](physical.md#同阶序列)中改权前后的质量比较，所选表的 $\mathcal Q_x$ 质量至少为 $c' u^{11}$。这给 (2)。

## 两类跨线

固定 $i\ne x,y$。给定 $r$，将各块的场点角都取零。令 $\omega$ 为 $z$ 块单位角，写
$$
        F_{k,l}=\langle\omega_x^k\omega_i^l\rangle,\qquad
        V=F_{1,0},\quad B=F_{0,1},\quad W=F_{1,-2},\quad
        F_{k,l}^-=F_{k,-l}-F_{k,l}\quad(k,l\ge1).
$$
故 $X=\sqrt{r_x r_y}\,V$。令 $g=L_{xi}/M^2$，对 $k,l\ge1$ 有
$$
 \boxed{\begin{aligned}
    \mathcal Q_x\mathbb E_p[r_i^{-1/2}H_{xi} F_{k,l}]
       &\le C_{k,l} M^{k+l+3}(1+g),\\
    \mathcal Q_x\mathbb E_p[r_i^{-1/2}H_{xi} F_{k,-l}]
       &\le C_{k,l} M^{k+l+3}(1+g)^{1+\min(k,l)},\\
    \mathcal Q_x\mathbb E_p[r_i^{-1/2}H_{xi} F_{k,l}^-]
       &\le C_{k,l} M^{k+l+3}g(1+g)^{\min(k,l)}.
 \end{aligned}}                                                       \tag{3}
$$

先把 $r_y=t$ 固定，$0<t<1$。两角取零等于把真实场方向固定成 $\sqrt t\, e_1+\sqrt{1-t}\, e_3$，其中 $z$ 用 $e_1,e_2$，$w$ 用 $e_3,e_4$。在每份 $\mathcal Q_x$ 表上 $r_y$ 都服从均匀律，真实配分与 $t$ 无关。先把单位角的两组腿乘回半径。$H_{xi}$ 的两枚 $w,\bar w$ 腿可以跨接，也可以各自到场端，贡献至多一条跨线。$z$ 块的同号插入不能彼此连接，反号时至多另有 $\min(k,l)$ 条跨线。两块的复向量相互正交。在 $F_{k,l}^-$ 中没有这些额外跨线的项恰好相消，因为是否共轭不改变接到场上的收缩。

把 $\mathcal Q_x$ 的过去接回成一枚新 $x$ 腿，要求它沿该路接到场端。可给该枚腿取真实场方向，收缩为一。按[反向前缀 (9)–(10)](../disorder/charge.md#反向前缀)，过往步列上只有端点已有额外标签时会出现配对分母的修正。具体地在每个端点，给余图额外加上固定数目的外腿，只把该处原有的线性分母序列各项平移一个有界整数，首尾至多多一项，因而总倍率至多是该处普通度数的固定多项式。在余图按 $r$ 积分时，除去 $r_x^{k/2} r_i^{(l+1)/2}$ 也只付这种多项式。确实 $r_i$ 的 Beta 第一参数至少是 $1+l$，因为 $l$ 枚同号腿至少各需一个活动普通端，$r_x$ 的第一参数同理。可先在每项内固定角展开的次数，再按各块的球面配对计价。消去半径后，跨线为零的抵消不变。

对每一份恰有 $j$ 条跨线的项，将两组端点的所有同类连接禁掉，只按跨线和通向场端的真实结构计价。各场收缩至多一，每条跨线的常数因子可由 $k,l$ 吸收。由[指定跨线 (3)](../pressure/interval.md#指定跨线数)和该处的局部度数吸收，得到
$$
                   C_{k,l} M^{k+l+3-2j} L_{xi}^{\,j}.
$$
这里未要求新加的场方向腿和其它腿的内积为零，因为它的去向已经指定，在使用该估计前可把所有标签只按已知连线计价。该上界不依赖 $t$。对 $j$ 求和及对 $t$ 积分即得 (3)。

## 圆周导数保留一条真跨线

对上述 $i$，
$$
      0\le r_i\partial_{r_i}X\le C\sqrt{r_x r_y}\,F_{1,2}^- .           \tag{4}
$$
按[小相关时的单次增量](closed.md#小相关时的单次增量)中标记一条路的方法，对从 $x$ 到场的单位角路径作局部微分。取走路径后的配分比随所改强度不增，故只保留显式占用贡献。把路径在一次 $i$ 访问处切开，得到从 $x$ 到 $i$ 的一条真跨线和一条从 $i$ 到场的路。二者对应 $F_{1,2}^-$，切开多付一个配对分母。该局部度数可在保留一条真跨线时吸收。为明确这一点，单位圆上差为
$$
      F_{1,2}^-=4\langle \sin\theta_x\sin\theta_i\cos\theta_i\rangle .
$$
也可直接把 $\omega_x,\bar\omega_i,\bar\omega_i$ 的一条跨线保留，另两枚同号腿相接的收缩为零。为吸收多项式，先把触及 $i$ 的边和场加倍，固定这条跨线后仍须比较放大前后的差。给定各点余弦和正弦的绝对值，再对两种符号分别作高温展开。余弦的场为非负，正弦无场，上述三个实腿的振幅都非负，分子中两组符号的奇点分别固定。所有局部双曲正切的放大倍数有界，投影的密度比也有固定上界。因此放大后的差不超过原差的固定倍数，证明 (4)。

## 两个距离范围

由 (4)，在 $cu<X<Cu$ 上有
$$
      u^3 b_i \partial_{r_i} f
                 \le C_c\,r_i^{-1/2}H_{xi}\,V^3 B F_{1,2}^- .
$$
在 $g\ge1$ 时可以先把最后一项放大为 $W$。按[五个双角比较](forward.md#五个双角比较)，
$$
      V^3 B W\le F_{3,-2}^{3/10} F_{2,-3}^{1/5} F_{1,2}^{1/2}.
$$
故上述右侧由 Hölder 及 (3) 上估为 $C M^7(1+g)^2$，这里和下段均指施加 $\mathcal Q_x\mathbb E_p$ 后的量。

在 $g\le1$ 时用 $V\ge c u$，并保留 (4) 的差。另记 $P=F_{3,-2},Q=F_{3,-3},B_2=F_{0,2}$。按[反号比较 (3)–(4)](../pressure/cross.md#两处的反号比较)，
$$
   P\ge V^6 W^3/B_2^2,\qquad P\ge V^9 B_2,\qquad
           Q\ge V^9 B B_2^2,\qquad B_2\ge B^4 .
$$
前两式分别取 $1/3$ 和 $7/15$ 次幂，再乘第三式的 $1/5$ 次幂，得 $P^{4/5}Q^{1/5}\ge V^8 B W$。又 $F_{1,2}^-/W\le F_{3,2}^-/P,F_{3,3}^-/Q$，所以
$$
           V^3 B F_{1,2}^-
                 \le C_c u^{-5}(F_{3,2}^-)^{4/5}(F_{3,3}^-)^{1/5}.
$$
此时相应上界为 $C_c u^{-5} M^{41/5}g=C_c u^{36}g$。

对 $i$ 求和，$\sum_i g=M/(hM^2)\lesssim u^{-16}$。前一个范围还可用 $g\le u^{\gamma-10}$。将两项相加后除以 $u^3$，得到 $C_c(u^{13+\gamma-7}+u^{17})$，证明 (1)。本页并未交换两种转动的逐点权重。
