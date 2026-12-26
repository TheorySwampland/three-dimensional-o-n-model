# 由标量角误差恢复角流的整个矩阵

**研究推导，待复核。** 三维最近邻零场 XY，$0<\beta\le\beta_c$，取全格自由态 $\pi$。记
$$
     j_i(x)=\beta\sin(\theta_{x+e_i}-\theta_x),\qquad
     K_{ij}(z)=\beta G(e_i)\mathbf1_{i=j,z=0}
                               -\pi(j_i(0)j_j(x)),
        \qquad z=x+(e_j-e_i)/2 .
$$
这里 $G$ 是点积二点，$z$ 用键中点位移，相应 Fourier 变换用 $e^{-\mathrm i k\cdot z}$。由[普通二点的严格幂](../xy/endpoint.md)及[角流增益 (4)](../../../ising-to-o-n/work/infrared/plane.md#从自旋异常指数到电流增益)，存在 $0<d<1/2$，使
$$
       |K_{ij}(z)|\lesssim (1+|z|)^{-3-d} .                         \tag{1}
$$
记 $c(s)=\widehat K_{11}(0,s,0)$，$P(k)=I-kk^{\mathsf T}/|k|^2$。则对每个 $0<\gamma<d/2$ 及每个固定阶的频率导数，$0<|k|<1$ 有
$$
  \boxed{\qquad
        \partial^m\!\left[\widehat K(k)-c(|k|)P(k)\right]
                       =O_{m,\gamma}(|k|^{1+\gamma-m}).
  \qquad}                                                          \tag{2}
$$
[角流的归一质量测度](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md)给出各归一极限中的旋转协变性。这里不取子列，误差比一次幂严格小。对一般球面分量，同一证明需要有符号置换下的协变性、反射正性、谱锥、梯度零模及 (1)。本页只在 XY 装入 (1)。

## 两种标量读数

用两类定义在整数位移上的函数
$$
                T(z)=\sum_i K_{ii}(z),\qquad D_i(z)=K_{ii}(z).
$$
$T$ 用任一坐标平面内的四重对称，$D_i$ **只在垂直 $i$ 的坐标平面**用四重对称。写 $B$ 为两类之一，$U$ 为该平面内任意实角旋转。先证对每个 $0<b<d/2$ 有一个实空间插值 $B^\circ$ 满足
$$
                  |B^\circ(Uz)-B^\circ(z)|\lesssim_b
                                 (1+|z|)^{-4-b}.                    \tag{3}
$$
插值可以取
$$
             B^\circ(z)=\sum_{n\in\mathbb Z^3}B(n)\psi(z-n),
$$
其中 $\widehat\psi$ 是实径向光滑函数，支撑于 $|k|<1$，原点附近恒一，连续 Fourier 核采用 $(2\pi)^{-3}d^3k$ 的反变换。故在原点附近 $\widehat{B^\circ}=\widehat B$。

说明[标量复转角](rotation.md)与[第三坐标估计](transverse.md)在这里的改动。取任一坐标作时间 $n$，在 $n\ge2$ 时，每个 $K_{ii}(n,y)$ 都有正联合谱的带号表示。若 $i$ 是切向，表示为 $-e^{-nE+\mathrm i p\cdot y}$ 的谱积分。若 $i$ 是法向，表示为 $e^{-(n-1)E+\mathrm i p\cdot y}$ 的谱积分，因为时间反射使首键反向并平移一格。这两份正谱均为有界局部向量的谱，故[全空间能量下界](../erosion/cone.md#回到任意转移向量)适用。在截到小能量后因子 $e^E$ 有界，实轴上丢掉的大能量尾仍指数小。在[第三坐标积分 (5)](transverse.md#第三坐标在光锥附近的限制)中，先对每个正测度分别使用正包络，再将所得的 $K_{ii}$ 各以绝对值上界，用 (1)。不要求 $T$ 作为一整个量在时间转移中有正号。

记 $R=|z|\gg1$，所转平面内的半径为 $s$。若 $s\ge aR$，$a>0$ 固定，在未转的坐标为整数时，以上调整给出[第三坐标的标量角误差 (1)](transverse.md#结论)，取 $q=3+d$。也就是两种方向的转移插值在旋转前后之差为 $O_a(R^{-4-d/2}\log^9 R)$。每处用该平面内绝对值较大的坐标作时间。

在时间坐标至少 $c_a R$ 时，上述未截断谱插值与 $B^\circ$ 相差 $O_{a,l}(R^{-l})$，$l$ 任意。确实该坐标作时间的真实谱插值在半径 $c'_aR$ 的复多圆盘中一致有界，用 $|p|\le CE$，选 $c'_a$ 足够小。在整数点一致，故只需将谱插值在目标点作 $l$ 阶 Taylor 展开，余项按 Cauchy 支付，远处用 $\psi$ 的快速尾。各次多项式都由该插值精确重现，因为
$\sum_n \psi(z-n)(n-z)^\alpha=\mathbf1_{\alpha=0}$，这是 Poisson 求和及 $\widehat\psi$ 的取法。未转坐标从整数扩到实数时，可用该坐标上固定数目的整数作普通插值。两种读数的第 $l$ 阶导数都至多 $C_{a,l}R^{-l}$，对 $B^\circ$ 可用 $\psi$ 的导数和相同 Taylor 展开。故 (3) 先对 $s\ge aR$ 成立。

## 平面半径很小时

现在以未转的坐标 $w$ 为时间，取 $w>0$。对转动平面内两个任意单位向量 $\omega,\omega'$，在 $|\zeta|\le c_0 w$ 的复圆盘中取上述时间谱在 $(w,\zeta\omega)$、$(w,\zeta\omega')$ 的插值之差 $f(\zeta)$。它一致有界，$c_0$ 只依赖谱锥。取 $h=c_0/4$。$f$ 在 $[-hw,hw]$ 上可由次数 $n=\lceil C_1\log w\rceil$ 的 Taylor 多项式逼近到误差 $O(w^{-8})$，$C_1$ 为固定常数。对 $0<a<h/4$，已在 $[aw,hw]$ 上有上界 $C_a w^{-4-d/2}\log^9 w$。由 Chebyshev 多项式的区间外估计，在 $[0,aw]$ 上将多项式上界至多乘
$$
          2\exp\left[n\operatorname{arcosh}
                              \left(\frac{h+a}{h-a}\right)\right]
                   \le 2\exp(C_h n\sqrt a).
$$
可分别处理实部和虚部。先给定 $b<d/2$，选 $a$ 足够小，得到 $O_b(w^{-4-b})$。再换回同一 $B^\circ$ 即得 (3)，不要求平面内半径与全距离可比。

## 频率球面上的标量恢复

两类 $B^\circ$ 都关于 $z\mapsto-z$ 为偶。于是 (3) 的差的积分及一次矩都为零。令 $r=|k|$，用 $1-\cos(k\cdot z)\le C\min(1,r^2|z|^2)$，得到
$$
                   |\widehat B(Uk)-\widehat B(k)|
                               \lesssim_b r^{1+b}.                  \tag{4}
$$
对 $T$，用两次平面旋转即可到任一指定方向。对 $D_i$，只允许转动另外两根轴。

[格点梯度零模](../../../ising-to-o-n/work/infrared/decay.md#空间正则化)给 $\widehat K(k) v=0$，$v_i=2\sin(k_i/2)$。矩阵为实对称，取纯轴频率时相应对角元为零，另两元均为 $c(r)$。定义
$$
          f(t)=\widehat K_{11}(r\sqrt t,r\sqrt{1-t},0),
                                 \qquad 0\le t\le1 .
$$
由 (4) 和立方对称，对于 $t_i=k_i^2/r^2$，
$$
       \widehat K_{ii}(k)=f(t_i)+O(r^{1+b}),\qquad
          f(t_1)+f(t_2)+f(t_3)=2c(r)+O(r^{1+b}).
$$
特别 $f(0)=c(r), f(1)=0$。置 $q(t)=f(t)-c(r)(1-t)$，则
$$
        q(t)+q(1-t)=O(r^{1+b}),\qquad
        2q(t)-q(2t)=O(r^{1+b})\quad(0\le t\le1/2),
$$
第一式在 $[0,1]$ 成立。第二式使前半区间上确界至多为全区间上确界的一半加 $O(r^{1+b})$，后半用第一式回到前半。故 $\|q\|_\infty\lesssim r^{1+b}$。

## 恢复非对角元和全部导数

令
$$
          E(k)=\widehat K(k)-c(r)\left(I-\frac{vv^{\mathsf T}}{|v|^2}\right).
$$
改投影只付 $O(r^2)$，故各对角元已为 $O(r^{1+b})$。在任一缩放频率环 $r/2<|p|<2r$ 上，$\widehat K$ 的 $m$ 阶导数有粗界 $C_m r^{-m}$。这可用[空间锥中任意阶差分 (3)](../../../ising-to-o-n/work/infrared/stiffness.md#两端紧性)在二进位置壳层上作任意高阶分部，$m=0$ 用 (1) 可和性。核 $E$ 有同样粗界。给定 $\gamma<b$，在缩放环上将对角元的零阶小量与任意高阶粗界作实插值，得
$$
                   |\partial^m E_{ii}(k)|\lesssim_{m,\gamma}
                                         r^{1+\gamma-m}.
$$
可先在稍大环上取界，再在固定小球内用差商，故每一阶均只需同一 $\gamma$。

对于三个不同指标 $i,j,l$，由 $E v=0$ 有
$$
          2 v_i v_j E_{ij}= v_l^2 E_{ll}-v_i^2 E_{ii}-v_j^2 E_{jj}.
$$
右端在 $p_i=0$ 和 $p_j=0$ 上分别为零。若某个待除坐标小于 $r/8$，用该坐标的积分一阶导数除去其线性因子，两个都小时可依次用两次积分，沿途始终在可比半径上。其余因子直接除，$v_i/p_i$ 在原点附近光滑且一致离零。因而非对角元满足相同的各阶估计。换回 $P(k)$ 的代价在 $m$ 阶为 $O_m(r^{2-m})$，即得 (2)。
