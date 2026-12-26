# 化学势与实场平方根同阶时的剩余轴层谱

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$，有序温度点。记 $m=m_*(\beta)>0$，$\rho=\rho_*(\beta)$，$\lambda=m/\rho$，$A=m^2/\rho$。场 $hX$ 与第一格向化学势 $\mu$ 同在平面 $P$，$U$ 为 $P$ 外实单位轴，$F_l,\omega$ 为[倾斜开路的层谱](loaded.md)。先取体极限。令 $r=\sqrt h\downarrow0$，$\mu/r\to u$，其中 $u$ 为任意固定实数，置 $\Omega=\sqrt{\lambda+u^2}$。

## 结论

写 $M=\partial_h\mathcal P(\mu,h)$，$j=\partial_\mu\mathcal P(\mu,h)$。则
$$
 \boxed{\begin{aligned}
   M\longrightarrow m,\qquad j/\mu&\longrightarrow\rho,\\
   \sup_{l\in\mathbb Z} e^{|\mu|\,|l|}
       \left|rF_l-\frac{A}{2\Omega}
                             e^{-\Omega r|l|}\right|&\longrightarrow0 .
 \end{aligned}}                                                      \tag{1}
$$
$\mu=0$ 处的商取连续值。由一枚标记场腿出发，按[偏移方向的端点计数](loaded.md#极限以前的端点)固定该腿的方向，时间差为 $l$ 的概率是 $h e^{\mu l}F_l/M$。于是有
$$
     \boxed{\quad
       \frac hM\sum_{l\in\mathbb Z}e^{\mu l}F_l\,\delta_{r l}
            \longrightarrow
                \frac{\lambda}{2\Omega}
                    e^{u x-\Omega|x|}\,dx .
        \quad}                                                       \tag{2}
$$
收敛包括绝对一次矩。以上对 $u$ 的紧集一致，允许 $\mu$ 变号。取 $u=0$ 和 $\mu=0$ 时回到[未偏移的场腿端点](../thermal/endpoint.md#终点)。这里没有把主谱集中改为真实端点 $\tau/r\to\Omega$，仍须排除权过小的慢谱。

## 两个导数

用[多个荷和实场的方向选择 (1)](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)，保持 $\mu/r$ 有界，将实场写成 $r^2 v X$，$v$ 在一附近。按 $r^2$ 除后的增压极限为 $m v+\rho u^2/2$。联合凸性给 $M\to m,\ j/r\to\rho u$。当 $u=0$ 时，还要除 $\mu$。由[零偏移的真实质量](pole.md#结论)及[同面上、下界 (2)](ramp.md#结论)，
$$
    \frac{\mathcal P(\mu,h)-\mathcal P(0,h)}{\mu^2}
                      =\frac12\rho(h)+O(\mu^2/h),
           \qquad \rho(h)\to\rho\qquad (|\mu|=o(r)).
$$
用 $(1\pm\epsilon)\mu$ 两侧割线再送 $\epsilon\downarrow0$ 即得。可只证 $\mu\ge0$，另一侧由反射。

## 正交于偏移平面的场

对固定实 $s$ 取实场 $h(X+sU)$。方向选择给
$$
 \lim \frac1h\mathcal P(\mu,h(X+sU))
       =\max_{-1\le a\le1}
           \left[m\sqrt{1-a^2}+m s a+\frac{\rho u^2}{2}(1-a^2)\right].
                                                                    \tag{3}
$$
这里用 $a$ 表示方向在 $U$ 上的分量。右侧在 $s=0$ 的二阶导数为 $m^2/(m+\rho u^2)$。

(3) 可在原点求导。事实上在有限周期，$s$ 取复值且 $|\Im s|<1$ 时，[定向作用的锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)保证配分不为零。先给定全部平面外坐标，角配分按平衡展开严格正，故配分的模不超过把 $s$ 换成 $\Re s$ 时的值。因 $U$ 坐标有界，相对于 $s=0$ 的对数增量按体积与 $h$ 除后，实部至多 $|\Re s|$。由正规族和实轴收敛可先取体极限再送 $h\to0$，二阶导数也收敛。[局部读数收敛和指数尾](biased.md#局部收敛与指数尾)允许把该导数写为
$$
                        h\sum_l F_l\ \longrightarrow\
                                     \frac{m^2}{m+\rho u^2}.        \tag{4}
$$
此处 $U$ 的单点平均为零，方向选择的实轴公式单独不保证传递二阶导数。

## 剩余轴上的 Jensen 等号

按[层谱概率](loaded.md#由层谱读距离)取
$$
     d\gamma(E)=\frac hM\frac{\sinh E}{\cosh E-\cosh\mu}\,d\omega(E),
       \qquad Z=\frac{h}{2(\cosh E-\cosh\mu)},\qquad
                        a_h=\frac{2(\cosh\mu-1)}h .
$$
当 $\mu>0$ 时有 $\mathbb E_\gamma Z=j/(M\sinh\mu)\to1/\lambda$，零点用连续极限。并且
$$
     \mathbb E_\gamma\frac1{1+a_h Z}=\frac hM\sum_l F_l
                         \longrightarrow\frac1{1+u^2/\lambda}.
$$
若 $u>0$，$a_h\to u^2$，上述极限恰等于 Jensen 下界。减去在 $Z=1/\lambda$ 的切线后，差额是
$$
            \frac{a_h^2(Z-1/\lambda)^2}{(1+a_h/\lambda)^2(1+a_h Z)}.
$$
由 Cauchy 得 $Z\to1/\lambda$ 在 $L^1(\gamma)$ 中成立。

若 $u=0$，用非零时间频率替代 (4) 中的零频。具体取 $k/r\to1$，对场加 $h s U\cos(k x_1)$。在有限周期用非零格频，且 $2k$ 不是零频。实 $s$ 时改变 $\mu$ 增加的每点压强在 $0$ 与 $\beta(\cosh\mu-1)$ 之间，下界给定平面外坐标后用角展开的偏移反号，另一个方向直接对时间键取模。故除以 $h$ 后的两份对数增量在实轴相差 $o(1)$，用 (3) 的复带界直接对这个差取二阶导。对每个固定 $h,\mu$ 可取趋向所需频率的周期格频，二阶导的极限仍由 (4) 中的局部控制给出，结果为
$$
     h\sum_l F_l\cos(k l)
       =h\widehat T_h(k,0,0)+o(1)
       \longrightarrow \frac{m}{1+1/\lambda}.
$$
这里使用[无偏移的横向谱](../thermal/correction.md#结论)，实余弦场引起的 $1/2$ 在两边相同。按层谱公式将 $a_h$ 换成 $2(\cosh\mu-\cos k)/h\to1$，同样得到 $L^1$ 集中。

## 回到各层

于是 $E/r\to\Omega$ 在 $\gamma$ 概率下成立。层和改用测度 $r\,d\omega$，相对于 $\gamma$ 的密度在 $E/r$ 邻近 $\Omega$ 时趋于
$$
                    \frac{m\lambda}{2\Omega}
                                    =\frac A{2\Omega}.
$$
为排除大谱值尾，用[第一次逆矩差](ledger.md#结论)，
$$
           \int_{E>Kr} r\,d\omega\le C/K .
$$
对 $E\le Kr$，密度 $M(\cosh E-\cosh\mu)/(r\sinh E)$ 一致有界，因 $E\ge|\mu|$。故 $r\,d\omega$ 在 $E/r$ 坐标下弱收敛到 $\Omega$ 的单原子，权为 $A/(2\Omega)$。对 $l\ge0$，在 $r e^{|\mu| l}F_l$ 中使用的核为 $e^{-(E/r-|\mu|/r)rl}$。在 $\Omega$ 附近可对全部 $rl\ge0$ 一致换成 $e^{-(\Omega-|\mu|/r)rl}$，因为 $\Omega>|u|$，其余部分的积分一致小。得 (1)。

(2) 的局部弱极限由 (1) 和 Riemann 和得到，极限密度的总质量为一。$u>0$ 时带符号一阶矩为 $2r j/(h M)\to 2u/\lambda$，恰是极限密度的一阶矩。负半轴的绝对一次矩由 (1) 中的有界性与 $e^{-2\mu|l|}$ 的衰减控制，故整个绝对一次矩收敛。$u=0$ 时用以下分谱值的截断。给定 $E$ 后，$l$ 按 $e^{-E|l|+\mu l}$ 归一，故绝对一次矩乘 $r$ 至多为
$$
                 C r/(E-\mu) \ \le\ C'(\sqrt Z+(\mu/r)Z)
                                   \qquad(E\le1).
$$
第一式分正、负半轴对几何分布计算，第二式用 $E^2-\mu^2\asymp h/Z$。$E>1$ 时左边至多 $C r$。由于 $Z$ 在 $L^1$ 集中，可先限制在 $Z$ 邻近 $1/\lambda$，此时几何核有一致指数尾，再放开截断，得到 (2) 的绝对一次矩结论。
