# 固定横向自旋时的角度响应与零场集中

在[纵向正定比较](contact-mass.md)中可以先给一批点加实横向场，再直接锁住这些点。这样得到只读剩余图的远处磁化与角度密度的比较。以下的锁定极限先在每张有限图上作。

## 有限图

取有限零场单位球面铁磁图，$N\ge3$，纵轴单位向量 $e$，$X_k=e\cdot s_k$。取一组点 $A$，非负场列 $D$ 支撑在 $A$ 外。给每个 $a\in A$ 选 $\omega_a\in S^{N-1}\cap e^\perp$ 和速度 $v_a\ge0$。对实数 $s$，令
$$
       w_a(s)=\frac{\omega_a+s v_a e}{\sqrt{1+s^2v_a^2}}.
$$
在图上将 $s_a$ 固定为 $w_a(s)$，余图加纵场 $t D$，记由其余自旋积分得到的配分为 $P(s,t)$。它包括 $A$ 内边的指数。写
$$
 f(t)=\left.\frac1t\partial_s
       \log\frac{P(s,t)}{P(s,0)}\right|_{s=t},\qquad
 j(t)=\left.\partial_s\log P(s,t)\right|_{s=0}.
$$
则 $f$ 连续延拓为实轴正定函数，并且
$$
   j(t)=\sum_{a\in A}v_a\!\!\sum_{k\notin A} J_{ak}
                 \langle X_k\rangle_{0,t}\ge0\quad (t>0),
      \qquad \left|f(t)-j(t)/t\right|\le C .                          \tag{1}
$$
这里 $\langle\cdot\rangle_{0,t}$ 使用上述两个实参数，$C$ 只依赖于速度、$A$ 及其相接边强度之和，不依赖于图的其余部分、$D$ 或 $t$。

先不固定 $A$，在点 $a$ 加实横向场 $H\omega_a$，把 $s H v_a$ 作为额外纵场，记全图配分为 $P_H(s,t)$。对每个 $H$，替换 $P$ 后的 $f_H$ 仍正定。确实[带实横向场的锥管逼近](../continuity/cone-source.md#实铁磁图)适用于现有图，故[纵向正定核](../dimer-hit/cubic/pencil-angle.md#纵向的正定核)的证明仍成立。这里仅用时间轴的矩阵束。未加纵场时共同反射 $e$ 保持配分实偶，将横向场乘齐次化变量代入不改变双曲性，最高齐次部分的检验不变。于是
$$
         f_H(t)=\int_0^1
                 \left.\partial_s\partial_y\log P_H(s,y)
                                        \right|_{s=t,\ y=\lambda t}
                          d\lambda
$$
是正定函数，对每个 $\lambda>0$ 只需将第二组场先取成 $\lambda D$。

将 $P_H$ 除以 $A$ 上各单点独立配分的乘积，所得 $\widetilde P_H$ 是用独立方向平均固定端配分，方向在第 $a$ 点的场为
$H\sqrt{1+s^2 v_a^2}\,w_a(s)$。在 $f_H$ 中这些独立因子相消。固定图上，当 $H\to\infty$ 时，$\widetilde P_H$ 及所需的一阶和混合二阶导数都收敛到 $P$ 的相应读数。具体地，逐点先将积分变量旋转到使极轴固定，角度的导数此时只作用于光滑的边权。若对幅度求导，得到有界函数与 $H$ 乘极轴投影的协方差，再乘一个局部有界因子。该项趋零，因为方向集中，有界连续被测量的方差趋零，而 $H$ 乘极轴投影的方差有界。后一断言直接以 $y=H(1-\cos\theta)$ 写单点积分，密度正比于
$y^{(N-3)/2}(2-y/H)^{(N-3)/2}\exp[-\sqrt{1+s^2v_a^2}\,y]$
于 $0\le y\le 2H$。对 $t$ 的额外导数只插入固定图上的有界读数 $X_D$。上述估计在参数紧集上一致。因此 $f$ 在包括零点的实轴逐点继承正定性。

在 $s=0$，连接 $A$ 内两点的边的一阶导数为零，只留下 (1) 所示的读数。所有横场都正交于 $e$，故给定其余坐标后纵向符号服从非负场 Ising，得到 $j(t)\ge0$。所有与 $A$ 相接的作用之和关于 $s$ 的一阶、二阶导数都有与余图无关的界，故 $\partial_s^2\log P$ 一致有界。在两张图的 $s$ 方向从零积分，得到 (1) 最后一式。

## 角度密度的代价

取[远场谱](clipped-spectrum.md#普通自由中心)的普通自由盒及固定有限削弱，$D_L$ 在 $A$ 上为零，在其余点为 $\log^2 L/L$。假设 $m_*=0$，沿固定中心列极限记为 $\eta$，参考态为 $\pi$，有限削弱以下标 $p$ 表示。以 $K_\gamma(w)$ 表示 $\gamma_p$ 在 $A$ 上相对各单点均匀概率的密度，$\gamma=\eta,\pi$。定义
$$
       R(w)=\log\frac{K_\eta(w)}{K_\pi(w)},\qquad
       J_L(\omega,v)=\int_0^1 j_L(t)\,\frac{dt}t .
$$
则任意实数 $u$ 都有
$$
   \boxed{\qquad
      \liminf_L J_L(\omega,v)
        \ \ge\ \int_0^\infty \cos(ut)\,
                       \frac{\frac d{dt}R(w(t))}{t}\,dt .
       \qquad}                                                       \tag{2}
$$
证明如下。固定 $t>0$，由正场选择，带场和不带场的局部律分别趋于 $\pi_p,\eta_p$。局部条件密度在边界自旋上连续且有严格正的统一下界，关于 $A$ 上各方向的所有固定阶导数统一有界，因只涉及与 $A$ 相接的有限条边。因此
$$
    f_L(t)\longrightarrow -\frac1t\frac d{dt} R(w(t)),
                    \qquad j_L(t)\longrightarrow0 .
$$
末项用固定 $A$ 的横向方向后纵轴的反射对称。对任一使 $J_L$ 趋向有限下极限 $J$ 的子列，按 (1) 及 $j_L$ 一致有界，与[零场集中公式](contact-mass.md)同样得到
$$
            f_L\longrightarrow 2J\delta_0-\frac1t\frac d{dt}R(w(t))
$$
为正定分布。因 $R(w(t))$ 偶且在零点解析，第二项在零点附近有界。它在无穷远为 $O(|t|^{-3})$，由 $w'_a(t)=O(|t|^{-2})$ 可见。故其 Fourier 变换逐点有意义，证得 (2)。下极限无穷时结论自动成立。

## 两枚相邻的硬钉

若 $\eta\ne\pi$，可取有限削弱与近邻点 $i,j$ 使
$\eta_p(s_i\cdot s_j)>\pi_p(s_i\cdot s_j)$，见[共端点判据](../switch/spoke.md#选取有限削弱)。令 $A=\{i,j\}$，$v_i=v_j=1$。此时 $R$ 仅依赖两方向的点积，仍以 $R$ 表示该单变量函数。对 $x=\omega_i\cdot\omega_j\in(-1,1)$，(2) 右侧成为
$$
       2(1-x)\int_0^\infty
          \frac{\cos(ut)}{(1+t^2)^2}\,
                R'\!\left(\frac{x+t^2}{1+t^2}\right)\,dt .            \tag{3}
$$
由于两点积均值严格有序，$R$ 不可能不增，否则用一元反向关联会给相反结论。于是某个开区间上 $R'>0$。在该区间任取 $x$，总能取 $u$ 使 (3) 严格正。否则其余弦变换处处非正，乘以 Gaussian 再积分将使原函数在零点非正，矛盾。故存在非空开区间和常数 $c>0$，对该区间的每一初始角余弦有
$$
  \boxed{\quad
        \liminf_L\sum_{a=i,j}\ \sum_{k\notin A} J_{ak}
                     \int_0^1\langle X_k\rangle_{0,t}\,\frac{dt}t
                   \ge c .
         \quad}                                                      \tag{4}
$$
这里可取同一个 $u$，缩小开区间用连续性即可。连续性可直接从 $R$ 的光滑两点旋转表示得到，也可由 (2) 的一阶和二阶导数界支配得到。特别地，异常迫使一段连续的横向钉角都出现正的磁化积分。这个条件在删去两个固定点、仅保留它们施给相邻点的横向场后检验。真实二体作用使 (1) 的系数恰为原图的相接边强。本页没有排除 (4)。
