# 纵向中心化后的双份增压与纯荷补偿

**原格推导，待复核。** 记号同[开迹指数时间律](../antibubble/exponential.md)。在三维临界自由 XY 上，两份独立物理自旋分别取齐次正场 $H_1,H_2\in[h/2,2h]$，写 $m_j=M(H_j)$、$\chi=m/h$、$m=M(h)$、$\lambda=hm$、$\Lambda=V\lambda$。在周期盒中仍减去全格值。记 $B_*$ 为所引文的近远平方和，$e=B_* /(m^2\chi)$。

## 纵横增压同阶

设 $A_i$ 为 $X_i-m_1$ 或 $Y_i$，$A'_i$ 为另一份的 $X'_i-m_2$ 或 $Y'_i$。对 $|w|\chi\le c$，有
$$
  0\le \liminf_V \frac1V\log\Big\langle
            e^{w\sum_i A_i A'_i}\Big\rangle
    \le \limsup_V \frac1V\log\Big\langle
            e^{w\sum_i A_i A'_i}\Big\rangle
    \le C w^2 B_*                                                    \tag{1}
$$
其中 $w$ 实。对复参数取模只保留上界。这从[横向耦合 (4)](../antibubble/exponential.md#纯横向耦合与纵向耦合)推出，消去该文 (6) 剩下的 $m^2\chi$。

确实，先在每个有限周期盒减实际均值。每层再加一份同场独立副本。在记号 $\delta X=X-\widetilde X$、$\delta Y=Y-\widetilde Y$ 下，条件 Jensen 以差的乘积替代中心化乘积给增压上界，两层各自的差分别记为 $D_i,D'_i$。对任意有重数点表 $I$，
$$
       \left|\left\langle\prod_{i\in I}D_i\right\rangle\right|
                  \le \left\langle\prod_{i\in I}\delta Y_i\right\rangle .
$$
由[折叠后对齐坐标](../arm/axis.md#先折叠后配方向)，$-\delta X$ 与 $\delta Y$ 是同一折叠向量的第二、第一分量的两倍。把所有外标签改成第一分量即可。没有要求点表分离。

因而逐项展开差乘积的指数，只留 $|w|\sum_i\delta Y_i\delta Y'_i$。拆为四项用 Hölder，每项再按指数展开的次数及点表使用 Cauchy，将两个场分别换成等场。此时全用所引横向耦合估计，取小 $c$ 吸收四倍系数及固定倍率的场变动。减回全格均值的代价每单位体积至多为固定 $h,w$ 下的 $o_V(1)$，由[周期极限](../conductance/frequency.md#扣除场端的电阻)。下界用 Jensen。对复参数直接用实部。

同一结论的一个用法是把 $A,A'$ 换为有界系数的中心化复线性组合。对有限项的系数矩阵取实部后逐项 Hölder 即得 (1) 的上界，允许缩小 $c$。

## 一个正的补偿权

以下 $H_1=H_2=h$，$z_i=e^{\mathrm i\theta_i}$。取 $0\le u<c$，缩小 $c<1/2$。由 (1)，
$$
  0\le \liminf_V\frac1\Lambda\log
      \Big\langle e^{(u/\chi)\sum_i (z_i-m)(\bar z'_i-m)}\Big\rangle
    \le\limsup_V\frac1\Lambda\log
      \Big\langle e^{(u/\chi)\sum_i (z_i-m)(\bar z'_i-m)}\Big\rangle
    \le C u^2 e .                                                    \tag{2}
$$
这里下界来自指数列的每一项为某个物理矩的模平方，常数项为一。即使在有限盒中减全格值也严格成立。

在[双份配对](../conductance/contact.md#交点上的两次配对)中读差层，$D_\gamma=\ell_\gamma/\chi$ 给每条开迹的归一时间，用同一全格 $\chi$。有限盒内有
$$
   \boxed{\quad
      \Big\langle e^{(u/\chi)\sum_i (z_i-m)(\bar z'_i-m)}\Big\rangle
             = e^{u\Lambda}\,E\prod_\gamma [1+u(D_\gamma-2)].
   \quad}                                                            \tag{3}
$$
写 $\theta=\alpha+\delta,\theta'=\alpha-\delta$。减掉两单项后，纵场因子变成
$$
        2h\cos\alpha_i[(1-u)\cos\delta_i-\mathrm i u\sin\delta_i] .
$$
差层端向量 $v=(1-u,-\mathrm i u)^{\mathsf T}$ 满足 $v^{\mathsf T}v=1-2u$，$v^{\mathsf T}(1,\mathrm i)^{\mathsf T}=1$。故每条未标迹给 $1-2u$，标一次给 $uD_\gamma$，标两次以上为零，详见[纯荷匹配](matching.md)。常数来自 $uVm^2/\chi=u\Lambda$。

若 $e\to0$，则 (3) 的不含常数的乘积在取期望后每 $\Lambda$ 的对数趋于 $-u$。该结论在固定的非零 $u$ 上成立，不用先对 $u$ 求导。它与[指数时间律](../antibubble/exponential.md#开迹律)所给的平均对数有差异。若 $T$ 为均值一的指数变量，则
$$
    \mathbb E\log(1+u(T-2))
         =-u-u^2+O(u^3).
$$
二阶项用 $\mathbb E(T-2)^2=2$。因此直接在 (3) 内对未改权的图取对数 Jensen，仍会损失 $u^2$ 量级，尚不能忽略重数表的改权。
