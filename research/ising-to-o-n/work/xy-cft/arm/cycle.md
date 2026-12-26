# 三段圈的逐点界

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。用[三段同图桥](../drift/triangle.md)的复单位，假定二荷和 $Y_R=R^{o(1)}$。给定任意三个不同位置，以 $r,t$ 分别记三对最大范数距离中的最小值和最大值。则
$$
             \boxed{\qquad U_{xyz}\le t^{-3+o(1)} r^{-3/2} .\qquad}    \tag{1}
$$
特别，对 $1\le |x-y|_\infty\le R$ 和任意固定 $M\ge2$，
$$
        \sum_{z:\ 2|x-y|_\infty< |z-x|_\infty\le R^M} U_{xyz}
                         \le R^{o(1)}|x-y|_\infty^{-3/2}.            \tag{2}
$$
由[二访到步数](../drift/triangle.md#足以控制任意两个交点间步数的一项)，两条独立磁窗桥在任意两个相距 $l\in[R^\theta,R]$ 的相遇点上，任一条桥任一对对应步号之差都至少 $l^{3/2-\nu}$，除去 $O(R^{-\kappa})$ 的质量。这里 $\theta,\nu>0$ 任给，$\kappa>0$ 可依赖二者。另有[稀疏点表的直接方法](../axis/weighted.md)，它只须用一维切向的平移。

## 先读第三边

可重排使 $|x-y|_\infty=r$，$|y-z|_\infty\ge t/2$，$|x-z|_\infty\ge t/2$。用 $t$ 作外参数，所有次幂损失都以 $t$ 计。按[另一处切口 (1)](crowd.md)，取 $A,B$ 是同图指定配对的两条 $y\to z$ 桥，则
$$
 \begin{aligned}
       U_{xyz}&=\int T_x(A)\,dQ_{yz}
             =\tfrac12 \int H^q_{yz}(x)\,d\mu_{yz}(B),
                         \qquad q=1-T(B),\\
       \int F^q_{yz}\,d\mu_{yz}(B)
              &=K(y-z)/2\le t^{-3+o(1)} .
 \end{aligned}                                                       \tag{3}
$$
记号 $H^q,F^q$ 如[局部恢复](../drift/crowd.md)，外腿也带实际半径。对只读 $B$ 的限制，第一行仍成立。

取任意小的固定 $\epsilon>0$。对某个 $1\le s\le c r$ 有
$$
                 \sum_{v\in x+Q_s}T_v(B)>t^{-\epsilon}s^{3/2}
$$
的部分，在 (3) 首行至多付 $t^{-3+\epsilon+o(1)}r^{-3/2}$。这里 $c>0$ 固定充分小。确实[另一处切口的证明](crowd.md#共同平移两个切口)只需 $y,z$ 均离 $x$ 至少 $r$、$|y-z|_\infty\gtrsim t$，两项直接乘积各付 $t^{-3+o(1)}r^{-3}$。故也覆盖 $r\le t\le 2r$。

还可要求 $B$ 留在 $x+Q_{t^{10}}$，代价 $O(t^{-10})$。事实上以 $H^q_{yz}(x)\le1$ 支付余桥，第一桥触及任一远面由[镜面混合界 (1)](../../embedding/association/probe-mirror.md#混合界)的普通二点项及红外上界即可。取[分层开缝 (2)](shell.md#结论)的参数 $M=12,\eta=\epsilon/2$，令 $\delta$ 如该文。由[管道矩 (1)](../drift/tube.md#长矩形和细管道的占据)取充分大的固定矩，对盒中多项式个坐标矩形及管道并界，可使 $T(B)$ 在每一张长宽 $s,w$ 的坐标矩形及每条宽 $w$ 的管道上分别至多为
$$
                  t^{\delta/2}\sqrt w,\qquad t^{\delta/2}w^{3/2},
$$
代价 $O(t^{-10})$。整数取整及固定倍长宽均由扩大截面处理。

因 $1-\sqrt{q_iq_j}\le T_i(B)+T_j(B)$，在任意子集上把 $q$ 恢复到一后的图都满足[分层开缝 (1)](shell.md#结论)。长方体按厚度 $w$ 逐层相加，管道增厚一格即可。允许在距 $x$ 至多 $r$ 的位置重新定中心，所用范围小于 $t^{12}$。

## 只恢复切口附近

给定所留的 $B$，令 $q[s]$ 把 $x+Q_s$ 全部恢复到一，写 $F_s=F^{q[s]}_{yz}$、$F=F^q_{yz}$。对 $2s\le c r$，由[单点的恢复积分 (3)](../drift/crowd.md#只恢复一座小盒)和[分层开缝 (2)](shell.md#结论)，
$$
 \begin{aligned}
           0\le F_s-F
             &\lesssim\sum_{v\in x+Q_s}T_v(B)H^{q[2s]}_{yz}(v)\\
             &\lesssim_\epsilon t^{-\epsilon/2}(F_{2s}+t^{-10}).
 \end{aligned}
$$
确实在 $v$ 可用半径 $\lfloor s/2\rfloor$ 的完整盒，两个外端均在盒外。$s$ 有界时用 $H^q\le F^q$ 即可。

取固定 $m>24/\epsilon$，从 $s=\lfloor 2^{-m}c r\rfloor$ 起作 $m$ 步。若 $s<2$，$r$ 有界，由总质量即得。其它情形几何和给 $F_s\le2F+2t^{-10}$。于是
$$
       H^q_{yz}(x)\le H^{q[s]}_{yz}(x)
                  \lesssim_\epsilon t^{\epsilon/2}r^{-3/2}
                                            (F+t^{-10}).
$$
按 (3) 积分，并加回已付费的部分。因 $\epsilon$ 任意小，得到 (1)，逐二进壳求和得到 (2)。
