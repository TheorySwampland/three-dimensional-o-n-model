# 单轴振幅预测在同一小胞内的二阶界

**研究推导，待复核。** 取[小胞二阶估计](cell.md#假设与结论)中 $N=3$ 的全部假设，特别包括内端 $r$ 的[向后好档比例](cell.md#内端的选择)。三维最近邻零场球面，偶周期磁化率端点，W，磁盒和上指数二，$r\ll t$，$t g_t/(r g_r)\to1$，$c_t/c_r$ 有正下界。先取热力学极限。下文所有实色 $X,Y,Z$ 均含 $\sqrt2$，实际平方半径为三者平方和的一半。

## 结论

在一条普通桥 $\gamma:f\to g$ 上，记实际时间为 $T_i$。余图 $1-T$ 上重抽自旋，记联合测度为 $\widehat\mu$。给定 $Y$ 后，未给出的 $X,Z$ 两轴是零场圆周图，
$$
       \rho_i=1-T_i-Y_i^2/2,\qquad z=(X+\mathrm i Z)/\sqrt2,
       \qquad V_i=[z_i\bar z_{P_i}]_\rho ,
       \quad P_i=\sqrt{g_t}\,\tau_i h_r .
$$
$h_r,\tau_i$ 是[角图预测](angular.md#结论)中的近端及平移。另有 $p_i=\sqrt{g_t}\,\tau_i h_{\eta t}$，$\eta>0$ 先固定。允许 $p_i$ 减小到任意非负子窗。$f,g$ 是该页中与各根盒互离的固定普通磁窗。$v$ 非负有界，支在 $t$ 单位一个固定根盒 $A$，记 $v_i=v(i/t)$。置
$$
       \xi_i=\frac{v_i T_i Y_i V_i}{t^3u_4(t)} .
$$
对 $U_i=\xi_i$ 或 $U_i=\xi_i Y_{p_i}$，以及任意先固定的 $K<\infty$，
$$
  \boxed{\qquad
       0\ \le\ \sum_{|i-j|_\infty\le Kr}
                         \int U_iU_j\,d\widehat\mu
                         \ \longrightarrow\ 0 .
       \qquad}                                                        \tag{1}
$$
亦可将 $V_i$ 换为任意只读 $T,|Y|$ 且落在 $[0,V_i]$ 的量，例如实际半径 $\rho$ 在局部自由图的响应。本页不把半径增大。

## 同号和反号各用一次

条件于 $T,|Y|$ 后，$Y$ 的符号是铁磁 Ising。故每一对 $U_i,U_j$ 的条件乘积期望非负，缩小 $V_i$ 只会减小。对原 $V_i$，由[双角的 Cauchy](cluster.md#固定半径的两窗双角比较)有
$$
 \begin{aligned}
  V_i V_j &\le\sqrt{B^+_{ij} B^-_{ij}},\\
  B^+_{ij}&=[z_i z_j \bar z_{P_i}\bar z_{P_j}]_\rho,\qquad
  B^-_{ij}=[z_i\bar z_j\bar z_{P_i} z_{P_j}]_\rho .
 \end{aligned}                                                       \tag{2}
$$
此处先对 $P_i,P_j$ 的每一对点用两份整数荷的比较，再在点表上乘非负权求和，使用一次 Cauchy。

令 $J^\pm_{ij}$ 为 $\int T_iT_j Y_iY_j B^\pm_{ij}\,d\widehat\mu$，若 $U_i$ 带磁窗，再在积分内乘 $Y_{p_i}Y_{p_j}$。先平均符号，再在 (2) 用 Cauchy，得
$$
     \int U_iU_j\,d\widehat\mu
            \ \le\ \frac{v_i v_j}{t^6 K_4(t)}
                                 \sqrt{J^+_{ij}J^-_{ij}} .          \tag{3}
$$
切开 $\gamma$ 上的两次时间，接法为 $fi,ij,jg$ 或交换 $f,g$。余图用实色配对。$Y$ 只与 $Y$ 配，$z$ 只接 $\bar z$。故每个根都有四腿，无根内部自接。两位置重合时保留两枚时间的次序及两组编号，仍如此计。所有普通腿中可以彼此相接的只有两对。

* $p_i,p_j$ 可以互接，未加这两腿时省略。
* $P_i,P_j$ 只在 $J^-_{ij}$ 中可以互接。

第二处区别会为 (3) 赢得正幂。

## 一枚小窗也按单腿传播

取 $d/2<|i-j|_\infty\le d$ 的好档，$d\le c_0 r$，$c_0$ 足够小。另包括 $d=1$ 时 $|i-j|_\infty\le 1$。写 $a=r/t$，$\theta=d/t$。本节常数允许依赖于 $f,g,\eta$。用[偶数背景的同纵轴不等式](../replica/crossweak.md#偶数背景及两枚外腿)，沿用其中的 $e,w,H_m,h_m(\cdot,\cdot)$。两处四腿取 $e,\bar e$，且
$$
             M(H_m)\asymp u_m(d)^2,\qquad 0\le m\le4 .
$$
$d=1$ 时各量可用常数单位，轴值的下界由保留连接两点的一条边上所需副本并限制端点附近其余边为空得到。两点重合时直接用单点矩。

对本页任一普通腿 $L$，仍有该页 (4) 的上界
$$
        M(H_{m-1} z_i L)+M(H_{m-1}\bar z_j L)
                \lesssim u_m(d)u_{m-1}(d)\sqrt\theta .
$$
确实局部词的均值是零，$d$ 级六面反射范数由好档分离界控制，$d=1$ 用有界性。$f,g,p_i,p_j$ 各与两根有 $t$ 级间隙，普通范数有界，故[六面传播](../../continuity/prediction.md#结论)给 $\sqrt{d/t}$。两枚 $P$ 则有 $r$ 级间隙，各自普通范数 $O(\sqrt a)$，故仍给 $\sqrt{d/r}\sqrt a=\sqrt\theta$。这里 $d<r$ 时无需 $d g_d$ 与 $r g_r$ 匹配。于是由该页 (2) 的同一归纳，
$$
                    h_m(L,L')\lesssim h_0(L,L')+\theta .            \tag{4}
$$

取普通腿的方向均在 $w$ 附近，即用
$$
             w(\varphi)=(e_1+\mathrm i
                 (\cos\varphi\,e_3+\sin\varphi\,e_2))/\sqrt2 .
$$
除下述改动外取 $\varphi=0$。若当前接法含 $p_i,p_j$ 互接，将两枚 $p$ 的角分别取成 $\pm\epsilon\sqrt\theta$。若含 $P_i,P_j$ 互接，将两枚 $P$ 的角分别取成 $\pm\epsilon\sqrt{\theta/a}$，$\epsilon$ 固定充分小。与两根的内积始终有正下界。两普通方向的内积是角差一半的正弦平方。没有 $P$ 时，或两枚均为 $P$ 时，直接用二点的 Cauchy 上界 $O(1)$ 或 $O(a)$，乘内积后均为 $O(\theta)$。只有一枚 $P$ 时，原二点是 $O(a)$，因支撑有 $t$ 级间隙且 $P$ 按普通点单位总质量 $O(a)$。故这时也有 $h_0(L,L')\lesssim\theta$。

由 (4) 和[偶数背景的整函数上界 (3)](../replica/crossweak.md#偶数背景及两枚外腿)，四枚或六枚普通腿的总矩分别至多为
$C K_4(d)\theta^2$ 或 $C K_4(d)\theta^3$。恢复指定接法时，$p_i,p_j$ 互接至多付 $C/\theta$，$P_i,P_j$ 互接至多付 $Ca/\theta$，其余内积各付常数。由此
$$
        J^+_{ij}\lesssim K_4(d)\theta^2,\qquad
        J^-_{ij}\lesssim K_4(d)\theta a .                           \tag{5}
$$

## 距离求和

一档至多 $Ct^3 d^3$ 对，且
$$
       K_4(d)/K_4(t)\lesssim (r/d)^{4+1/16} a^{-4}
$$
由[内端的四荷向内界](../replica/fourth.md#结论)及 $r,t$ 间的四荷比得出。故 (3)、(5) 给该档之和至多为
$$
          C\theta^3 (r/d)^{4+1/16}a^{-4}
                        \theta^{3/2}\sqrt a
                = C a (d/r)^{7/16}.
$$
对坏档，用矩阵 $(\int U_iU_j)$ 的半正定性及逐项非负性，边长 $d$ 的累计和至多是前档累计和的固定倍数。具体按边长 $d/2$ 的格盒求和，每盒只同有界个邻盒相乘，以两盒平方和的一半控制。由[向后好档比例](cell.md#内端的选择)，取其中比例充分小，从任一好档到 $c_0 r$ 所累乘的坏档常数至多为 $C(r/d)^{1/8}$。最初的有限档从 $d=1$ 起同样处理。故累计至 $c_0r$ 为 $O(a)$。再用固定次数同一分盒递推即得 (1)。
