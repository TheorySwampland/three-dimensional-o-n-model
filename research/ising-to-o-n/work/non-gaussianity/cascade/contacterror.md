# 一份在光滑窗上消失、乘中心真磁腿后仍可见的振幅误差

**研究推导，待复核。** 在光滑体积窗上恢复一份二次场，额外乘同一位置的真磁腿后未必能继续使用这个恢复。即使两份近似都是逐点递增的 Lipschitz 函数，而且多出的检验已消去所有一次磁项，这一困难仍然存在。下面给出明确的三次多项式和一份有界光滑修正。它们也给出对[三根臂的斜率](../arrival/triplelabel.md)使用共同旋转时需要区分的两个尺度。

## 结论

取三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 和[纯张量牛顿纪录](../plateau/selector.md)。以下 $\lim_R$ 先送偶周期热力学极限。三根不同实轴 $X,Y,Z$ 在格点均带 $\sqrt 2$，即 $X_i=\sqrt2\,s_i^X$。令
$$
 \begin{gathered}
    \lambda=1/N,\qquad r_i=(s_i^X)^2,\qquad
    D_R=\frac1{\alpha R^3 b_R}\sum_i(r_i-\lambda)\delta_{i/R},
       \qquad \alpha=1/\sqrt2,\\
    Z_R=\frac1{R^3\sqrt{g_R}}\sum_i Z_i\delta_{i/R},\qquad
    M_Z=Z_R(p),\qquad V=M_Z(M_X^2-M_Y^2).
 \end{gathered}
$$
$X_R,Y_R$ 同理。$p,h$ 为非负非零光滑紧支实窗，允许支撑互离。取非负径向光滑紧支单位积分核 $\eta$，$D_{R,l}=\eta_l*D_R$。

存在有界光滑函数 $f$，各阶导数有界，使
$$
        E_{R,l}(x)=l^{-1} f(l D_{R,l}(x))
$$
满足
$$
 \boxed{\begin{aligned}
      &\limsup_R\mathbb E\left|\int h E_{R,l}\right|^2
                          \lesssim_h l,\\
      &\lim_{l\downarrow0}\lim_R
           \mathbb E\left[ Z_R(h E_{R,l})V\right]
                       =c_f\int h(x)(G*p)(x)^3\,dx>0 .
 \end{aligned}}                                                      \tag{1}
$$
第二式的 $Z_R$ 是真实格点磁腿，没有在 $l$ 的尺度另作平滑。于是可将
$$
           \tfrac12 D_{R,l}(x),\qquad
           \tfrac12 D_{R,l}(x)+\epsilon E_{R,l}(x)
$$
作为同一份二次场在光滑窗上的两种近似，取 $0<\epsilon$ 使 $\epsilon\|f'\|_\infty\le1/2$。两份对 $D_{R,l}(x)$ 的导数都在 $[0,1]$，对每个 $r_i$ 亦满足同一逐点非负上界 $\eta_l(x-i/R)/(\alpha R^3 b_R)$。两者在第二式上的极限差却严格正。

共同旋转 $\mathcal R X_i=Y_i,\ \mathcal R Y_i=-X_i$，用 $Z_R(h E_{R,l})M_XM_YM_Z$ 分部，(1) 第二行中的格点期望恰等于
$$
   \frac1{\alpha R^6 b_R\sqrt{g_R}}
       \sum_{i,j}h(j/R)\eta_l((j-i)/R)\,
      \mathbb E\left[f'(l D_{R,l}(j/R))
                    X_iY_i Z_j M_XM_YM_Z\right].                    \tag{2}
$$
这说明在两处取点的距离和恢复核半径相当时，即使光滑窗上的恢复误差已经趋零，仍然可以影响这一项。此处不声称 (2) 等于在同一个格点 $i=j$ 上的三荷标记。

## 单球上的常数

令 $\phi_a$ 为独立中心牛顿场，$d_X=1-\lambda$，其它轴 $d_a=-\lambda$。置
$$
     D=\frac12\sum_a d_a\int\eta\,{:}\phi_a^2{:},
        \qquad U_a=\phi_a(\eta),\qquad Z_*=\phi_Z(0) .
$$
$Z_*$ 只在期望中出现，按平滑点值后取限理解。记
$$
   m=\int\eta(G*\eta),\quad n=\int\eta(G*\eta)^2,\quad
   m_*=\int\eta G,\quad n_*=\int\eta G(G*\eta).
$$
这些数有限严格正，且 $n\ge m^2$。把每根轴同时加常数 $s_a$ 后，
$$
           D(s)=D+\sum_a d_a s_a U_a+\tfrac12\sum_a d_a s_a^2 .
$$
要求
$$
 \begin{gathered}
       \mathbb E f(D)=0,\qquad
       \left.\partial_{s_a}^2\mathbb E f(D(s))\right|_{s=0}=0
                       \quad (a=X,Y),                              \tag{3}\\
       c_f=
          \left.(\partial_{s_X}^2-\partial_{s_Y}^2)\partial_{s_Z}
              \mathbb E[(Z_*+s_Z)f(D(s))]\right|_{s=0}>0 .
                                                                    \tag{4}
 \end{gathered}
$$
所有其它二阶系数由对称性也为零。先用
$$
    a_0=3(1-2\lambda)n/m,\qquad
    b_0=3\mathbb E D^2+6\lambda(1-\lambda)n,\qquad
    f(q)=q^3-a_0 q^2-b_0q-c_0 ,
$$
其中 $c_0$ 用于扣均值。由于 $\mathbb E D U_a^2=d_a n$，(3) 的每个二阶式左边为
$$
         d_a(3\mathbb E D^2-b_0)+d_a^2(6 d_a n-2 a_0 m)=0 .
$$
在 (4) 中，$s_Z$ 的显式因子给出的项由 (3) 消失。剩下两项之差为
$$
      d_Z\left[
         \mathbb E Z_* U_Z f''(D)
        +\mathbb E Z_* U_Z
           (d_X^2 U_X^2-d_Y^2 U_Y^2) f'''(D)\right].
$$
用 $\mathbb E Z_* U_Z D=d_Z n_*$ 及 $d_X^2-d_Y^2=1-2\lambda$，得到
$$
      \boxed{\qquad
        c_f=6\lambda\left[
                \lambda n_*+(1-2\lambda)m_* (n/m-m)\right]>0 .
      \qquad}                                                       \tag{5}
$$

还可使 $f$ 有紧支撑。在 (3) 中，用 $1,q,q^2$ 的线性组合可任意指定三个左侧数值。确实后两个值在 $q,q^2$ 上的列为 $d_a$ 和 $2m d_a^2$，两行取值不同且非零。这三份函数和上述 $f$ 都作光滑截断，截断后的 (3)、(4) 的值收敛到原值。对含有 $Z_*$ 的式子，先对这一腿作高斯分部积分，导数落在 $U_Z$ 上给 $m_*$，落在 $D$ 上给 $d_Z\phi_Z(\eta G)$。后一读数有有限二阶矩，因 $\eta G$ 在紧集上平方可积。故只需有限阶多项式增长界即可传递截断。截断充分远时，前三个截断函数在 (3) 上仍可逆，用趋零的系数修正第四份函数就能精确满足 (3) 并保留 (4)。

## 传到两种测试

固定 $l$ 后，$l D_{R,l}(x)$ 的极限是把单位球上的 $\phi_a(z)$ 换成 $\sqrt l\,\phi_a(x+l z)$ 得到的 $D$。有限个 $x$ 的联合收敛来自[无迹张量极限](../frequency/residual.md#等式)。对第一式的积分可直接传递各矩。第二式中若要处理由同一份场决定的随机测试，可把 $h E_{R,l}$ 在固定盒中作 Fourier 展开。任意固定次空间导数的各固定次矩在热力学上极限后有界，常数允许依赖 $l$。这是因为每次只读固定光滑核的平移和导数，可用[张量乘积界](../polar/moment.md#极限的乘积)和 $f$ 的导数增长界。因而测试的随机 Fourier 系数在固定次范数下快于任意幂衰减。磁窗作用于每个截断的 Fourier 函数则有与频率无关的固定次矩界。由 Hölder 可一致去掉级数尾部，每个有限项的系数可用 Riemann 和按均方逼近。这样两种测试都可换成连续高斯律的读数。

在第一式中用[两球的高斯展开](../arrival/rectify.md#两个小球)。这里可以将远距界改为 $C(l/r)^4$，$r$ 为两球中心距离。具体地，在每个同色块上将跨球协方差算子多展开一阶，
$$
      C_{xy}=(l/r)e\otimes e
             +(l/r)^2(e\otimes e_1+e_2\otimes e)
             +O_{\rm op}((l/r)^3).
$$
$e$ 代表常数位移，$e_1,e_2$ 代表有界的线性函数位移。余项仍由两球间牛顿核加紧支截断后求混合导数估计。零次和二次项上的常数位移配对由 (3) 消掉，奇次项由偶性消掉。二次项中若一条线取首项、另一条取次项，仍有一侧两条线都配常数位移，所以也为零。故所余总量至多为 $C(l/r)^4$。近距直接用单位球二阶界，两次空间积分再乘 $l^{-2}$ 后至多 $C_h l$。

对第二式，$V$ 已经是纯三次 Wick 乘积，因为两份内部方差相同。与这三根磁腿的期望等于让局部函数沿各自的协方差作三次位移微分。按 $x$ 处单位球放缩以后，每次的位移函数为 $\sqrt l\,(G*p)(x+l\,\cdot)$，而 $Z$ 有 $l^{-1/2}$，与 $E_{R,l}$ 的 $l^{-1}$ 一起正好消去全部幂次。将三份位移函数去掉 $\sqrt l$ 后，可在单位球上一致换成 $(G*p)(x)$，误差 $O(l)$。对含点值的式子仍先作上一节的单腿高斯分部，涉及的线性读数只以光滑有界因子乘 $\eta$ 或 $\eta G$。也可先独立平滑中心的 $Z$，再用相同估计撤销。这就得到 (4) 乘 $(G*p)(x)^3$，积分后得 (1)。
