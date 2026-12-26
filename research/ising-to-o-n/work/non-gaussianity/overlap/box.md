# 未动域连通时，任何真实首达报告都保留全部内部入口

**研究推导，待复核。** 用[盒外换端](corner.md)和[单面的解析密度](inside.md)，采用其中的三维最近邻模型、周期端点态、W、宽二荷纪录及取限次序。$D$ 是允许无界边的闭直角盒，$U=D^c=\bigcup_l H_l$。起点 $w$ 光滑非负非零，紧支于 $D^\circ$。每张有限面的反射为 $\theta_l$。

## 盒外的表示

先读到首次踏上 $D$ 的任一面时的入步，报告为紧度量空间 $\Omega$ 中一点 $\omega_R$，可记录最先哪一面、精确格点及任意旧资料。沿子列使以下积分对连续 $A$ 和光滑紧支于 $U$ 的 $h$ 都有极限，
$$
     M_A(h)=\lim_R\int A(\omega_R)\,d\mu_{w,h},\qquad
     P_l(A)=M_A(\theta_l w),\qquad P=\sum_l P_l .
$$
无界的盒先将前缀限在定标大盒，再按[远处截断](corner.md#结论)取限。报告可赋一个哑值给未停止情形，终窗在 $U$ 时其极限质量为零。也允许任意不预读终点、只要终点在 $U$ 就必停的更早入步停法，所有已用点和活动端必须仍在 $D$。

存在唯一正测度 $\Pi$ 于 $\Omega\times\overline U$，位置边缘是从 $w(x)\,dx$ 出发的参考过程在死亡前首次进入 $U$ 的分布 $\eta_*$。对 $v\ge0$ 光滑紧支于 $U$，
$$
   \boxed{\quad
       \lim_R\int A(\omega_R)e^{-L(v)}d\mu_{w,h}
                  =\int A(\omega)G_vh(z)\,d\Pi(\omega,z).
         \quad}                                                     \tag{1}
$$
在 $U$ 内有 $d\Pi(\omega,z)=r(\omega,z)dP(\omega)\,dz$，密度在 $L^2(P)$ 中实解析，且 $P$ 几乎处处有关于 $z$ 的实解析版本。用 $t=\operatorname{dist}(z,D)$，$n=|\gamma|$，则
$$
             \|\partial_z^\gamma r(\cdot,z)\|_{L^2(P)}
                       \le \frac{C^{n+1} n!\sqrt\alpha}
                                    {t^{n+3/2}\sqrt{\Phi(t)}} .       \tag{2}
$$
$C$ 是数值常数。

若 Yukawa 谱总质量无穷且 $U$ 连通，则
$$
            \boxed{\quad \Pi\sim P\otimes dz\quad
                  \text{于 }\Omega\times U,\qquad
                    \Pi(\Omega\times\partial U)=0 .\quad}           \tag{3}
$$
特别是从直角两面中先到指定一面的任一正质量事件出发，首次可见的入口也能落在**另一面的外侧而仍在本面的内侧**。这里的入口可用[首次观测 (2)](sweep.md#真前缀和首次观测)读出，取 $v_n$ 耗尽 $U$。

## 证明

用[盒外预解式 (4)](corner.md#未动域上的预解式)及随后的分段式，在 $U$ 取递增的 $0\le v_n\uparrow1$，每个光滑紧支于 $U$，在内紧集上最终为一。按[首次观测的构造](sweep.md#从预解式读出联合律)用 $n v_n$ 的第一枚钟，给观测位置 $Z_n$ 除回一枚固定非负非零体窗 $g$ 的势 $p_g(Z_n)$。位置边缘趋于 $\eta_*$。未观测质量仍为 $O_h(1/n)$，观测前的 $L(v)$ 也平均至多 $O_v(1/n)$，故任一聚点都有 (1)。强 Markov 性给 $G\eta_*\le p_w$ 逐点，故 $\eta_*$ 有限能量。

记 $\eta_A(dz)=\int A(\omega)\Pi(d\omega,dz)$。这些测度都在 $C_c^\infty(U)$ 的能量闭包中。先截到大紧集，选 $x_0\in D^\circ$，用 $z\mapsto x_0+u(z-x_0)$、$u\downarrow1$ 从外放大，使支撑落在 $U$ 内，再卷积。放大在能量中强连续，因为 Fourier 侧的缩放算子在 $L^2(\widehat G(\xi)d\xi)$ 中范数平方至多 $u^{-3}u^2$，这里用 $\widehat G(\xi/u)\le u^2\widehat G(\xi)$，然后由稠密性取限。因此 (1) 取 $v=0$ 即给唯一性。

每张面都允许独立地应用[开侧的反射界](inside.md#开侧的势)，
$$
           |M_A(h)|\le\|A\|_{L^2(P_l)}\sqrt{G(h,\theta_l h)}
                    \qquad(h\in C_c^\infty(H_l)).
$$
若在别的面先停，两份前缀仍在该面 $l$ 的负开侧扣量，从各自起端可恢复。

全局能量需另外说明。按一份可测分割将 $\eta_{|A|}$ 写为各支在 $\overline H_l$ 的正测度 $\nu_l$ 之和。每个 $\nu_l$ 都在 $H_l$ 的能量闭包中，且 $G(h,\theta_lh)\le G(h,h)$，所以
$$
   \|\nu_l\|_G^2\le (\nu_l,\eta_{|A|})_G
         \le\|\nu_l\|_G\|A\|_{L^2(P_l)},\qquad
   \|\eta_A\|_G\le\sum_l\|\nu_l\|_G\le\sqrt6\|A\|_{L^2(P)} .
$$
对 $z\in U$ 至少一份 $H_l$ 包含该点，点至相应平面距离 $t_l\ge t/\sqrt3$。该半空间内的势解析界以及上面的全局能量界正是[逆核局部计算 (4)–(7)](inside.md#取回入口)的两个输入。由 $\Phi(t_l)\ge\Phi(t)/3$ 得 (2)，并可按该文选取几乎处处的实解析版本。

当谱总质量无穷，$\eta_*$ 在 $\partial U$ 上无质量。确实进入 $U$ 的时刻为有限多个进入 $H_l$ 的时刻的最小值，任一取得此值的半空间所给位置均为相同右连续位置。由[单面无面质量](sweep.md#去掉面上的部分)，在每个 $H_l$ 的进入事件上，位置几乎必然在该开半空间内。于是
$$
              \int_U r(\omega,z)\sum_l p_{\theta_l w}(z)\,dz=1
                                  \qquad(P\text{ 几乎处处}).
$$
若 $U$ 连通，非零非负的实解析函数几乎处处严格正，从而得 (3)。若 $U$ 不连通，只能对该报告确有正质量的连通分量作这个判断。
