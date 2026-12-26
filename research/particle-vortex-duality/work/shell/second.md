# 只用一张平面的一荷二阶预测判定柱曲率

**条件推导，待复核。** 三维最近邻零场 XY，取自由磁化率阈值 $\beta_\chi$ 的全格自由态。本页使用[近反射到远反射 (2)](../../../ising-to-o-n/work/continuity/prediction.md#结论)。与[同尺度四阶判据](plane.md)相比，允许固定倍数地移动检验半径，因而可以去掉自由流输入 $Y_R$，并把所需磁矩降到二阶。

## 两种平面测试

取整数 $s\ge1$，$A=Q_s(0)$，$M=\{z=8s\}$。把 $A$ 接成共同自由角 $\phi$，用 $P_A$ 表所得全格律，$P$ 为原全格自由律。只观察整张平面 $M$ 上的自旋 $X$，对 $q=0,1$ 记
$$
       L_q(X)=\frac{d\,E_{P_A}[e^{\mathrm i q\phi}\,\mathbf1_{X\in\cdot}]}
                        {dP^M}(X),\qquad
       B_q(s)=\int |L_q(X)|^2\,dP^M(X).
$$
这里 $L_0$ 是中性密度，$L_1=L_0 E_{P_A}[e^{\mathrm i\phi}\mid X]$，故 $B_1\le B_0$。只锁立方体最外一层即可。也可按[有限星形权](plane.md#外权及其平面投影)，在原自由态计算 $E[W_A e^{\mathrm i q\theta_0}\mid X]$ 的二阶矩，再送星形耦合到无穷。该文用的 $m$ 在这里取 $8s$。

存在常数 $C,c>0$，使对全部 $s$，
$$
 \boxed{\begin{aligned}
    B_1(s)&\le B_0(s)\le \exp(C\mathcal T_s^2),\\
    R\ge C(1+B_1(s))s\quad &\Longrightarrow\quad
         \mathcal T_R\le C(R/s)^3 B_1(s) .
 \end{aligned}}                                                             \tag{1}
$$
$\mathcal T_R$ 仍用[自由侧壁标准柱](../../../ising-to-o-n/work/lee/spectrum.md)。特别以下三个全尺度上界等价，
$$
       \sup_s\mathcal T_s<\infty,\qquad
       \sup_s B_1(s)<\infty,\qquad
       \sup_s B_0(s)<\infty .
$$
任一平面上界由[单键二阶预测](edge.md)给出 $h_j(R)\le C R^{-2}$ 及其真律二阶版本。这里的平面输入只测一枚接线后的角或中性密度，不要求识别全部局部可观测量。尚无无条件的平面上界。

## 证明

中性密度的上确界至多 $\exp(T(A,M)^2)$。对有限观测集这是[自由角接线 (3)](../../../ising-to-o-n/work/xy-cft/stress/hole.md#自由角的接线)，整面由鞅收敛得到。将该平面扩至 $Q_{4s}$ 外部，用[环带到六面标准柱](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，得 $T(A,M)\le6\mathcal T_s$。因中性密度积分一，这证明 (1) 第一行。

在有限星形强度 $t$ 下记 $F=W_A e^{\mathrm i\theta_0}$，它中心化且支在 $Q_s$。应用[近反射到远反射 (2)](../../../ising-to-o-n/work/continuity/prediction.md#结论)于实部、虚部。立方对称令六个坐标方向距中心 $8s$ 的反射平方相同。由[整面分隔](../../../ising-to-o-n/work/continuity/glue.md)，实部和虚部的两个反射平方之和正是 $\|E[F\mid X]\|_2^2$。因此对任意 $|y|_\infty=D\ge32s$，
$$
           |\mathbb E[F\,\overline{\tau_y F}]|
                         \le C(s/D)\|E[F\mid X]\|_2^2 .                     \tag{2}
$$
这里 $\tau_y$ 表平移。没有以未投影的 $\|F\|_2$ 作上界。除以 $\mathbb E[W_A\,\tau_y W_A]\ge1$ 再送 $t\to\infty$，得两盒分别接到共同自由角后的方向点积
$$
                     \tau(A,A+y)\le C(s/D)B_1(s) .
$$
右边不超过 $1/2$ 时，[角度与双幽灵比较 (4)](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)即给 $T(A,A+y)\le C(s/D) B_1(s)$。

现在把标准柱两端各分为 $O((R/s)^2)$ 张小片，每片放入一个半径 $s$ 的立方盒，中心放在相应端面上。按[分片次加 (2)](../../../ising-to-o-n/work/lee/series.md#串联与分片)先对两端都拆开，再补齐全格并扩大两片到对应两盒。每对盒中心距至少 $2R+2$。取 (1) 第二行的前置常数足够大，逐对应用上段即得第二行。

## 同一组尺度的保留

给定 $L<\infty$，固定整数 $b=b(L)$ 足够大，使 $2^b\ge C(1+L)$。若 $B_1(2^i)\le L$，则
$$
                 \mathcal T_{2^{i+b}}\le C 2^{3b}L .
$$
同样适用于 $B_0$。而 $\mathcal T_{2^i}\le L$ 直接给 $B_0(2^i)\le e^{CL^2}$。所以在二进尺度上，三者中任一个有无穷多个有界项，另两个也有。固定门槛下的好尺度占比取上密度或下密度时，移动固定步数不改变占比。于是三者对门槛取上确界后的好尺度上、下密度分别相同。特别可把[尾部下密度选列](../current/density.md#同一列的磁场与守恒流)的全钉柱输入换成这里一张平面的一荷读数。单独一列有界项没有在本文升级成全尺度有界。
