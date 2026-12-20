# 独立高斯边噪声所生的梯度场消去三维自发磁化

## 结论与平均的顺序

取三维最近邻单位球面 $S^{N-1}$，$2\le N<\infty$，$\beta\ge0$，$\sigma>0$。边取三个正坐标方向，每条无向边只记一次。各边独立取 $\mathbb R^N$ 中的标准高斯 $\eta_e$。记 $X_i=s_i\cdot e_1$，周期边长 $L$，$V=L^3$，定义
$$
 \begin{aligned}
 Z_L(h,\eta)
 &=\int \exp\left\{\beta\sum_{e=ij}s_i\cdot s_j
       +\sigma\sum_{e=ij}\eta_e\cdot(s_j-s_i)+h\sum_i X_i\right\}
                  \prod_i d\omega(s_i),\\
 p_L(h)&=V^{-1}\mathbb E\log Z_L(h,\eta),\qquad
 p(h)=\lim_{L\to\infty}p_L(h),\qquad m(h)=p'_+(h).
 \end{aligned}
$$
$d\omega$ 为均匀球面概率。期望始终按原独立高斯取，因而是淬火压强。实际场为 $\sigma\nabla^*\eta$，在每个周期图上空间和恰为零。这里的记录密度没有额外乘配分函数。

**定理。** 存在只依赖 $N$ 的 $C$，对 $0<h\le1/2$，
$$
    \boxed{\qquad
      0\le m(h)\le
       \frac{C(1+\beta+\sigma)}{\sigma\sqrt{\log(1/h)}} .
    \qquad}                                                         \tag{1}
$$
特别 $p'_+(0)=0$。这对每个固定 $\sigma>0$ 都成立，包括任意弱的噪声。结论不涉及 $\sigma=0$ 的零场模型。以下为研究推导，尚待复核。

先说明热力学极限。增删一条边对 $\log Z$ 的绝对代价至多 $\beta+2\sigma|\eta_e|$，平均有统一上界。边长 $n$ 的自由盒在大盒中平铺，割开块与剩余层的所有接边，平均每点误差至多 $C_N(\beta+\sigma)(1/n+n/L)$，剩余层可改为独立点。先送 $L\to\infty$ 再送 $n\to\infty$ 得到极限，周期边不影响它。$p_L,p$ 为偶凸函数，且一 Lipschitz。下文只用二进边长的有限图证明 (1)，不需要选取无穷格随机态。

思路中有两个不同的空间尺度。先用三维的缓变旋转使任意固定内区边噪声对正负场对数配分差的条件投影很小。为了测量真正的均匀磁化，再用一个从原点到整个环面的电流，其散度为单点减全环面平均。这个电流在三维有有界二范数，但只取该范数不足以控制截断误差。关键是在改变噪声的高斯密度比中同时消掉一次和三次，才使用平移平均。

## 一　旋转时保留每条边两端的角差

固定 $h>0$，记
$$
           F=\log Z_L(h,\eta)-\log Z_L(-h,\eta),\qquad
           F_A=\mathbb E[F\mid \eta_e,\ e\in A].
$$
$F$ 在 $\eta\mapsto-\eta$ 下为奇，均值为零。取中心立方体 $Q_R$ 内部的边集 $A_R$，两端都在其中，$8R+8<L$。有逐环境的估计
$$
             |F_{A_R}|\le C_N\big[(\beta+\sigma)R+h R^3\big].         \tag{2}
$$

令 $O(\theta)$ 为第一、二内坐标的转角，$U=O(\pi)=O(-\pi)$。全局旋转及外部噪声的独立各向同性给
$$
   F_{A_R}(\eta_{A_R})=f(\eta_{A_R})-f(U\eta_{A_R}),\qquad
   f(\eta_{A_R})=\mathbb E_{A_R^c}\log Z_L(h,\eta).
$$
取格点角度 $\theta_i$ 在 $Q_R$ 内等于 $\pi$，在 $Q_{2R}$ 外等于零，沿最大范数半径线性过渡。对边 $e=ij$ 置 $\phi_e=(\theta_i+\theta_j)/2$。对两种符号 $\pm$ 同时作
$$
               s_i\mapsto O(\pm\theta_i)s_i,\qquad
               \eta_e\mapsto O(\pm\phi_e)\eta_e .
$$
自旋变换只是积分变量代换。内部噪声变为同一个 $U\eta_{A_R}$，外部各边的变换保持其独立联合律。因此两个新对数配分在给定内部噪声后取外部平均，均为 $f(U\eta_{A_R})$。

具体看边噪声项，变换后未乘 $\sigma$ 的读数是
$$
 \eta_e\cdot\left[
 O(\pm(\theta_j-\phi_e))s_j-O(\pm(\theta_i-\phi_e))s_i\right].
$$
**先平均两个指数中的哈密顿量**，上式与原项的差绝对值至多
$$
       \tfrac12|\eta_e|
          \left((\theta_j-\phi_e)^2+(\theta_i-\phi_e)^2\right)
                =\tfrac14|\eta_e|(\theta_j-\theta_i)^2 .
$$
这是因为两种相反转角的矩阵平均在旋转平面上为余弦，在正交补上为恒等。特别地，内部已给定的所有边都没有误差。没有将 $\nabla^*\eta$ 当成各点独立的随机向量场进行旋转。普通点积项的误差至多 $\beta(\theta_i-\theta_j)^2/2$，均匀场只付 $2h |Q_{2R}|$。

两个对数配分的平均大于等于上述平均哈密顿量的对数配分，这是对数配分的凸性。边角差平方和至多 $C R$，每个有误差的噪声都在待平均的外部。于是
$$
 f(U\eta_{A_R})\ge f(\eta_{A_R})-C_N[(\beta+\sigma)R+hR^3].
$$
再把给定噪声换成 $U\eta_{A_R}$，用 $U^2=I$ 得 (2)。

若 $A$ 位于边长 $\ell\le R/4$ 的盒内，$A_R$ 中可放 $c(R/\ell)^3$ 个互不相交的平移副本。相应的条件投影均值都为零，按独立性两两正交，且都是 $F_{A_R}$ 在各自坐标子空间上的正交投影。由平移不变性及 Bessel 不等式，
$$
 \|F_A\|_2\le C_N\ell^{3/2}
                  [(\beta+\sigma)R^{-1/2}+h R^{3/2}].                \tag{3}
$$
另有无需旋转的全局估计
$$
                        \|F\|_2\le C_N\sigma\sqrt V .                \tag{4}
$$
确实，每个边坐标导数是 $\sigma$ 乘两种梯度均值的差，模至多 $4\sigma$。取高斯 Poincaré 不等式即可，也可对独立边逐个重抽后用方差分解。

## 二　从一个点流向整个周期图

取 $L=2^k$。构造实标量边流 $\xi$，满足
$$
 \nabla^*\xi=\delta_0-\mathbf1/V,\qquad
           \|\xi\|_{8/5}+\|\xi\|_2\le C .
$$
每个二进 $\ell\le L/2$ 都有一份截断 $\zeta$，支在边长 $\ell$ 的盒内，且
$$
        \|\zeta\|_{8/5}+\|\zeta\|_2\le C,\qquad
                       \|\xi-\zeta\|_2\le C\ell^{-1/2}.              \tag{5}
$$
从 $[0,r)^3$ 格点上的均匀概率开始，依次沿三轴作原律与平移 $r$ 的一半混合，得到 $[0,2r)^3$ 上的均匀概率。每次移动的一半质量沿直线送出，每条边流量至多 $C r^{-2}$，支撑至多 $C r^3$。反向取流使散度为小盒平均减大盒平均。从 $r=1$ 到 $r=L/2$ 按二进相加，截到 $r=\ell/2$ 即给 $\zeta$。每级 $8/5$ 范数至多 $C r^{-1/8}$，二范数至多 $C r^{-1/2}$，故有所述界。下文把这两个流都乘以内坐标 $e_1$，沿用同一字母。

## 三　去掉低次的移位密度比

对 $\lambda\ge0$ 定义
$$
                   D_L(\lambda)=\mathbb E F(\eta+\lambda \xi/\sigma).
$$
对较小的 $h$ 及充分大的二进 $L$，有
$$
 \boxed{\quad
 \left|D_L(\lambda)-\tfrac18D_L(2\lambda)\right|
 \le C_N (1+\beta+\sigma)\exp(C_N\lambda^2/\sigma^2)\,h^{1/28}.
 \quad}                                                             \tag{6}
$$

置 $q=\lambda/\sigma$，对任意边向量表 $v$ 写
$$
 \begin{aligned}
 b_v(q)&=e^{-q^2\|v\|_2^2/2}\sinh(q\eta\cdot v),\\
 B_v(q)&=b_v(q)-\tfrac18 b_v(2q)-\tfrac34 q\eta\cdot v .
 \end{aligned}
$$
由高斯移位公式和 $F$ 的奇性，$D_L(\lambda)=\mathbb E[F b_\xi(q)]$。又 $\mathbb E[F\eta_e^a]=0$ 对每个边坐标成立，因为高斯分部积分后是两支的相应梯度均值之差乘 $\sigma$，而每一支在环境平均后平移不变。故 (6) 左边正是 $|\mathbb E[F B_\xi(q)]|$。

直接算两个指数的高斯矩，得
$$
 \mathbb E[B_v(q)B_w(q)]=H_q(\langle v,w\rangle),
 \qquad
 H_q(z)=\sum_{\substack{n\ge5\\ n\ {\rm 奇}}}
             (1-2^{n-3})^2\,\frac{q^{2n} z^n}{n!}.
$$
一次已经手动去掉，三次系数因选择 $1/8$ 为零。对 $|z|\le C$ 有
$$
              |H_q'(z)|\le C' e^{C' q^2}|z|^4 .
$$
由 (3) 及 $\|B_\zeta(q)\|_2\le C e^{C q^2}$，
$$
 |\mathbb E[F B_\zeta(q)]|
         \le C_N e^{C_N q^2}\ell^{3/2}
                     [(\beta+\sigma)R^{-1/2}+h R^{3/2}].
$$

估计余项时将 $B_\xi-B_\zeta$ 在全环面的空间平移上取平均。与 $F$ 的配对不变。其平均的平方二范数为
$$
 \frac1V \sum_x
       [H_q(c_{\xi\xi}(x))-H_q(c_{\xi\zeta}(x))
        -H_q(c_{\zeta\xi}(x))+H_q(c_{\zeta\zeta}(x))],
 \quad c_{vw}(x)=\langle v,\tau_x w\rangle .
$$
对每个 $c_{vw}$ 用离散卷积 Young 不等式，
$$
            \|c_{vw}\|_4\le C\|v\|_{8/5}\|w\|_{8/5}\le C .
$$
此处按三个边方向及内坐标求和，所有空间范数用计数测度。改变其中一只流，$c_{vw}$ 的变化在上确界范数下至多 $C\ell^{-1/2}$，由 (5) 和 Cauchy 得出。对每一对 $H_q$ 作一次差分，利用导数界并求和，因此平移平均的平方二范数至多
$$
                          C e^{Cq^2}\ell^{-1/2}/V .
$$
乘回 (4)，得到 $|\mathbb E[F(B_\xi(q)-B_\zeta(q))]|\le C_N\sigma e^{C_Nq^2}\ell^{-1/4}$。最后取 $R=\lceil h^{-1/2}\rceil$，$\ell$ 为不超过 $h^{-1/7}$ 的最大二进数，则 $\ell^{3/2} h^{1/4}$ 与 $\ell^{-1/4}$ 均至多 $C h^{1/28}$。取 $L>8R+8$ 即证 (6)。

## 四　用均匀场割线读出磁化

按电流的散度定义，改变 $\eta$ 为 $\eta+\lambda\xi/\sigma$，正支的实际指数多出
$$
                          \lambda X_0-\lambda V^{-1}\sum_i X_i.
$$
负支也多出完全相同的项。因此
$$
 D_L(\lambda)=
 V[p_L(h-\lambda/V)-p_L(h+\lambda/V)]+R_L(\lambda,h),                \tag{7}
$$
其中
$$
 |R_L(\lambda,h)|\le C_N(1+\beta+\sigma+\lambda/V).
$$
确实，留下单点场 $\lambda X_0$ 前，原点条件场的模在两支下都至多
$6\beta+h+\lambda/V+\sigma|(\nabla^*\eta)_0|$。对任一这样的条件场 $a$，单点密度与先验之比在 $[e^{-2|a|},e^{2|a|}]$ 内。因此单点 log 配分增量与 $\log\int e^{\lambda X_0}d\omega$ 的差至多 $2|a|$。该共同项在两支相减时消失，再按未移位的噪声平均得所述界。这里使用的是整个环面的均匀补偿，无需假定一个次宏观小盒中的磁化已经集中。

固定 $h>0$ 的可微点及任意有限 $\lambda>0$，先送 $L\to\infty$。由凸性，(7) 的割线项趋于 $-2\lambda m(h)$。具体可先用 $h$ 两侧固定小间隔的割线夹住该斜率，过热力学极限再送小间隔至零，无需取热力学误差乘 $V$。对 $\lambda$ 和 $2\lambda$ 合并 (6)–(7)，得
$$
    \tfrac32\lambda m(h)\le
          C_N(1+\beta+\sigma)\big[1+e^{C_N\lambda^2/\sigma^2}h^{1/28}\big].
$$
取 $\lambda=c_N\sigma\sqrt{\log(1/h)}$ 并令 $c_N$ 充分小，证明 (1)。对不可微点可从右侧可微点逼近，凸函数右导右连续。固定的较大 $h\le1/2$ 用 $m(h)\le1$ 后放大常数。由 $p$ 偶且凸，$p'_+(0)=0$ 即得。

定理也排除具有此独立环境边缘的平移不变联合 Gibbs 态有非零平均磁化。事实上给定环境和盒外自旋，盒内对均匀场的对数配分增量除体积后的期望趋于 $p(h)-p(0)$，由有界平均切边代价可知。用 Jensen 得 $h\mathbb E X_0\le p(h)-p(0)$。让 $h$ 分别从左右趋零，对每条轴应用即可。这里没有推出随机环境中 Gibbs 态的唯一性。
