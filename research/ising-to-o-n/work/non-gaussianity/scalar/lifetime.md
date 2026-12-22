# 单侧桥的指数时长与末点更新

**研究推导，待复核。** 用[单侧场](sweep.md)、[长边分拆](../longitudinal/edge.md)的 W、牛顿核和可积纪录，$N\ge3$。记 $p=G_Dh$，$C(g,h)=\int gp$，$h$ 非负非零、光滑紧支于 $D$，$g$ 为任意同类内窗。不要求两者支撑相交。场为 $tX_{f_\epsilon}$，先热力学与格距，再联合取 $(t,\epsilon)\to(\infty,0)$。既有普通桥表 $\Gamma$ 的末图记为 $q$，任意有界筛选均可保留。下文写
$$
     A_v^q(g,l)=\int_{\mathcal A}e^{-L(v)}d\mu^q_{gl}
$$
其中 $\mathcal A$ 为严格留侧，$L$ 是实际定标占用，上标保留原场。用 $\simeq$ 表两端之差的绝对值在 $d\Pi_\Gamma$ 上积分趋零。

## 结论

取空间速率
$$
              a(x)=\frac{h(x)}{\alpha p(x)},\qquad
              \nu(dx)=a(x)L(dx),\quad T=\nu(1).
$$
$a$ 只在 $h$ 的紧支撑邻域用商计算，其余处置零。它光滑，且 $\{a>0\}=\{h>0\}$。$T$ 允许跳过桥在窗外的时段。对任意 $\lambda\ge0$，
$$
     \boxed{\qquad
            A_{\lambda a}^q(g,h)
                        \simeq\frac{C(g,h)}{1+\lambda}.
            \qquad}                                                 \tag{1}
$$
故 $T$ 按 $C(g,h)$ 归一后趋于均值一的指数律，任意固定条数的这种留侧桥给独立的指数时长，可保留任意固定阶矩。每条都可用自己的起窗 $g$，但场和末窗 $h$ 相同。$T$ 的极限与真实起点独立；$g=h$ 时与真实末点也分别独立。这里未声称给定**一对**端点后仍是同一指数律。

对任意非负光滑测试 $\phi$，还有
$$
 \boxed{\quad
   \int_{\mathcal A} e^{-\lambda T}\nu(\phi)\,d\mu_{g h}^q
                      \simeq \frac{A_{\lambda a}^q(g,h\phi)}
                                      {1+\lambda}.
   \quad}                                                           \tag{2}
$$
特别是 $\lambda=0$ 时由长边分拆，右边为 $C(g,h\phi)$，$g=h$ 时对任意 $\lambda$ 右边为 $C(h,h\phi)/(1+\lambda)^2$。给 $g=h$ 和任意光滑 $\phi,\psi$，同一末图上
$$
     \int_{\mathcal A}\nu(\phi)\nu(\psi)d\mu_{hh}^q
                                \simeq 2 C(h\phi,h\psi).             \tag{3}
$$
这些结果可用于 $\{h>0\}$ 内紧支的任意光滑时间窗 $v$，取 $\phi=v/a$ 即可。

## 在对侧的强势之外加一份内势

先取 $v\ge0$ 光滑，$vp\le C_0h$，支于 $D$ 内紧集。则
$$
                 A_v^q(g,h+\alpha vp)\simeq C(g,h).                 \tag{4}
$$
事实上在[扫掠式 (3)](sweep.md#将负电荷放在面附近)的对侧势 $u$ 之外加上 $v$，左端变为
$$
    F_{u+v}^q(g,h+\alpha vp_\epsilon)
                           -F_{u+v}^q(g,e_\epsilon)-C(g,h),
$$
$F$ 不限路径。因 $up_\epsilon=0$，其余误差与该页相同。$v(p_\epsilon-p)$ 在固定紧集一致趋零，可在第一项换回 $p$。第二项上界按[终端面层 (3)](cone.md#末点趋向边界)及该页的额外表比较随对侧势选取得充分强而趋零。第一项的终窗受 $h$ 控制，故按[真实越面 (1)](sweep.md#结论)在同一极限去掉触面贡献。对侧势先固定再用负轴方程，无须场强速率。得 (4)。

在 (4) 中置 $v=\lambda a$ 即为 (1)。高矩可先将路径限制放开，由[有号场下的时间矩界](../longitudinal/signed.md#指定圈与主路的绝对矩)控制。取固定多个指数时，将其余选定桥依次列作给定表，保留其上已有的留侧条件及时间势，逐条投影即可。用高一阶矩截尾后有相同的矩结论。在一条桥上改变起窗也不影响参数，故得各自的端点独立性。

## 矩与末点

取任意非负光滑测试 $b$，允许在 $h$ 的支撑外不紧支，(4) 即
$$
       \int_{\mathcal A} e^{-\nu(b)}
                         (1+b(z))\,d\mu_{gh}^q \simeq C(g,h),        \tag{5}
$$
$z$ 是桥的定标末点。取 $b=\lambda+s\phi$ 在 $s=0$ 比较一次导数即为 (2)。这是先固定 $s>0$ 再送 $s\downarrow0$，差商的 $L^1(d\Pi_\Gamma)$ 误差由上述二阶高矩控制。两次导数同理，得
$$
 \begin{aligned}
  (1+\lambda)\int_{\mathcal A}e^{-\lambda T}\nu(\phi)\nu(\psi)
                                      \,d\mu_{hh}^q
       \simeq {}&\int_{\mathcal A}e^{-\lambda T}
                      [\phi(z)\nu(\psi)+\psi(z)\nu(\phi)]\,d\mu_{hh}^q\\
       \simeq {}&\frac{2}{1+\lambda} A_{\lambda a}^q(h\phi,h\psi).
 \end{aligned}                                                       \tag{6}
$$
末式把带末点读数的桥反读，再用 (2)。$\lambda=0$ 给 (3)。实测试由正负线性组合得到。

对任意固定 $j\ge1$ 的类似式为
$$
  (1+\lambda)\int_{\mathcal A} e^{-\lambda T}
             \prod_{i=1}^j \nu(\phi_i)\,d\mu_{gh}^q
      \simeq\sum_{r=1}^j\int_{\mathcal A}e^{-\lambda T}
               \phi_r(z)\!\prod_{i\ne r}\nu(\phi_i)\,d\mu_{gh}^q .
$$
高阶式仍留下带指定末点的低阶时间，不能据此直接取任意切口为更新时刻。

## 在给定时长下的读法

取空表，$g=h$，以 $C(h,h)$ 归一，保留起末点 $x,z$ 和 $\nu$ 的任一共同聚点。记 $\pi(dx)=h(x)p(x)dx/C(h,h)$。$T$ 给单位指数分布，且 $\nu(\phi)$ 给定 $T=s$ 的均值为 $s\pi(\phi)$，由 (2) 及 Laplace 唯一性。记
$$
        B_s(\phi,\psi)=\mathbb E[\phi(x)\psi(z)\mid T=s].
$$
它有对称性，两端边缘均为 $\pi$。将 (2)、(6) 作 Laplace 反演得到几乎处处
$$
 \begin{aligned}
    \mathbb E[\phi(x)\nu(\psi)\mid T=s]
         &=\int_0^s B_u(\phi,\psi)\,du,\\
    \mathbb E[\nu(\phi)\nu(\psi)\mid T=s]
         &=2\int_0^s(s-u)B_u(\phi,\psi)\,du .
 \end{aligned}
$$
确实积分带因子 $e^{-(1+\lambda)s}$，卷积一次除以 $1+\lambda$。对两式可先用光滑窗，再由各边缘和 $\nu(1)=T$ 作有界逼近。$B_s$ 的指数混合为 $C(h\phi,h\psi)/C(h,h)$，但尚未证明 $B_s$ 本身有半群性质。
