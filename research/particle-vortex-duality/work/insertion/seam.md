# 先送长波时的实相位屏蔽

**研究推导，待复核。** 取原齐次 GG 无恒源真空及[实相位的精确 Villain 表示](../lattice/maxwell.md#定理一有涡线代价的-villain-权)。本页另有长度条件。在最细物理格步 $\epsilon$，物理长度 $L$，先送该层周期，$F$ 实光滑紧支，令
$$
       \phi_{N,L}(F)=E_0\exp\{iJ_N(F(\cdot/L))\}.
$$
质量平方平移在实紧段。固定物理单位，$0<\epsilon\le1$，$\epsilon L\ge1$ 时有
$$
 \boxed{\qquad
     0\le -L^{-3}\log\phi_{N,L}(F)
                    \le C_F (\epsilon L)^{-2/3}.
 \qquad}                                                           \tag{1}
$$
结论在任一固定层充分长波上亦成立，可使常数依赖该层。因而每层先送长波，或 $N,L\to\infty,\ \epsilon L\to\infty$ 的联合列，虚剂量的体积对数恒趋零。没有把 (1) 用在固定物理长度先去格距的次序。$C_F$ 可对支撑、模和一阶导数有共同界的测试共用。

## 整数移位的代价

沿用 Villain 公式中的 $R=*d,c=e^2\epsilon/(4\pi^2)$ 和对偶角 $\theta$、整数键 $k$ 及原格半径 $r_x$。展开每条原格键的跳跃因子，$j=R^\mathsf T k$，对应的 Bessel 函数为 $I_{|j_l|}(u_l)$，$u_l=r_xr_y$。对任意整数表 $m$ 和实点表 $\psi$，在实相位配分用 $k\mapsto k+m$，$\theta\mapsto\theta+\psi$，跨主值的整数余量用整数梯度吸收。写 $h$ 为相位源的沿键积分，$v=h+D\psi-2\pi m$。若 $\sup|R^\mathsf T m|\le J_*$，则
$$
       -\log E_0e^{i(h,X)}
             \le \tfrac12 c\|v\|_{\ell^2}^2
                        +C_{J_*}\#\{l:(R^\mathsf T m)_l\ne0\}.
                                                                    \tag{2}
$$
在出现的有限环面直接对正权比作 Jensen。高斯项对真空的线性平均为零，因 $D\theta-2\pi k$ 反号对称。需核准每个 Bessel 比的对数损失对格距一致。

对 $\nu\ge0$ 整数，$u>0$，$I_{\nu+1}(u)/I_\nu(u)\le1$，例如积分表示为以 $e^{us}(1-s^2)^{\nu-1/2}$ 加权的 $s\in(-1,1)$ 的均值。递推 $I_\nu-I_{\nu+2}=2(\nu+1)I_{\nu+1}/u$ 遂给该比至少为 $[1+2(\nu+1)/u]^{-1}$。故每条改变键只需控制
$$
                 E\log(1+(1+|j_l|)/u_l).
$$
给定各半径，在键 $l$ 把 $u_l$ 独立当作跳跃参数，不改径向对角。Villain 正展开中 $u_l I'_\nu/I_\nu\ge\nu$，由级数即可。原联络表示中 $\partial_{u_l}\log Z=E\cos b_l\le1$，从而 $E(|j_l|\mid r)\le u_l$。故只余 $E\log^+(1/r_x)$ 的一致上界。给定 $k,\theta$ 和其余半径，单点密度为
$$
           r\exp(-a_N r^2-\lambda_N r^4)
                           \prod_{y\sim x} I_{|j_{xy}|}(rr_y) .
$$
$a_N,\lambda_N$ 是含跳跃对角的二、四次系数，统一有界，由[原格径向参数](../gauge/bridge.md#有限程规范涨落与标记回路的自能)及[固定处方](../diagonal/bulk.md)。乘积单调非减，以 $[1,2]$ 上的积分作分母即可。由此得 (2)。在大家共同的原格上取有限支撑，再送体积即可。

## 胞内梯度和缝上的整数

设 $\epsilon L$ 足够大。用物理宽度 $D_0\asymp L(\epsilon L)^{-1/3}$ 的整格胞铺住支撑和一圈余地。可只在支持邻近分胞，外围恒用零。在每胞 $B$ 取
$$
     \psi(x)=-F(x_B/L)\cdot(x-x_B)+\omega_B ,
$$
$x_B$ 是物理胞心，$\omega_B$ 独立均匀于 $[0,2\pi)$，外围各胞取零。$h$ 是 $F(x/L)$ 的逐键积分，取 $m$ 使 $v$ 值在 $[-\pi,\pi)$。胞内 $m=0$ 且 $|v|\le C_F\epsilon D_0/L$，在缝上 $|v|\le\pi$。每个小方格有 $2\pi d m=d h-d v$，$|d h|\le C_F\epsilon^2/L$，故 $|d m|\le3$。有
$$
             c\|v\|_{\ell^2}^2
                \le C_F L^3\left((D_0/L)^2+1/(\epsilon D_0)\right).
$$
一只小方格若只跨一道胞缝，两条跨缝边按同一方向读 $h+D\psi$ 时，差至多 $C_F\epsilon D_0/L$。相位差模 $2\pi$ 为均匀量，故所取整不同的概率至多 $C_F\epsilon D_0/L$。两边皆为外围恒零时无影响。跨两道缝的方格只用概率一。计数得
$$
       E_\omega\#\{d m\ne0\}
         \le C_F L^3\left(
             \frac{\epsilon D_0/L}{D_0\epsilon^2}
                             +\frac1{D_0^2\epsilon}\right).
$$
取不超过平均值的一份相位，并用 (2)。因 $D_0^2\ge c L$，各误差皆给 (1)。$\epsilon L$ 在固定有界区间内则直接用高斯上界。若 $\epsilon$ 固定但较大，以同一选数在 $L$ 充分大时作此证明。

## 零阈值的补充计数

按[实阈值附近的零点](fringe.md#零阈值或零二次项)记 $M_L,\nu_L,p$。取无荷真空和 $N,L\to\infty,\ \epsilon L\to\infty$。若 $s_*=0$ 且 $W(t)>0$，则
$$
    0< c\le\liminf_L\frac{\nu_L(D(0,r))}{r^2}
         \le\limsup_L\frac{\nu_L(\overline D(0,r))}{r^2}\le C'
                    \qquad(0<r<r_0).
                                                                    \tag{3}
$$
确实 $p(s)=a s^2+o(s^2)$，$a>0$。Jensen 给上界。若下界失败，按[取放大极限](fringe.md#正的阈值)令 $r\downarrow0$，相应 $L$ 充分大使单位盘上 $r^{-2}L^{-3}\log|M_L(r z)|$ 有调和极限。实轴极限为 $a x^2$，关于实轴反射不变，故调和极限只能是 $a\Re z^2$。由 (1)，在每个固定 $r$ 可把虚轴上的归一值取到离零任意近。盘平均遂使该调和函数在虚轴非负，矛盾。这在 (3) 的次序下给最近零点趋零，与 $W=0$ 那一情形合并，覆盖此联合列的一切零阈值。
