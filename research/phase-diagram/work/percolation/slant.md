# 有序点上非横向投影的弱侧保留任意幂次尺度

研究推导，待复核。三维最近邻球面，任意有限 $N\ge2$，固定有序点 $\beta$，记 $m=m_*(\beta)>0$。取正交坐标 $X,Y$，令 $\nu_\phi$ 为磁化 $m(e_X\sin\phi+e_Y\cos\phi)$ 的平移不变纯态，$0\le\phi\le\pi/2$。以下只用[平移不变态分类](../../input/README.md#哪些温度必须分清)中这些态的对应关系。取活动块维数 $k=1,2$，$k<N$，第一轴为 $X$，整块垂直于 $Y$。记 $r_i$ 为活动块投影长度。在 $\nu_\phi$ 的真实记录上作自由符号或圆周试验，单位方向记为 $\omega_i$，边强 $\gamma r_i r_j$，沿第一轴加场 $h r_i$。定义
$$
   P_\gamma^\phi(h)=\lim_{R\to\infty}
      \frac1{|Q_R|}\nu_\phi
      \log\left\langle\exp\left(h\sum_{i\in Q_R}r_i\omega_i^1\right)
                             \right\rangle^r_{Q_R,\gamma,0},
  \qquad
   \widehat\chi_\gamma^\phi
        =\frac1k\sum_x\nu_\phi\!\left[r_0 r_x C^r_{\infty,\gamma}(0,x)\right].
$$
压强极限由平稳及切边费用得到，$C$ 为零场单位方向点积。各量均先抽原记录，只改条件核。

## 结论

若 $0<\phi_0<\phi_1<\pi/2$，对任意固定 $A<\infty$，充分小的 $s>0$ 及 $0\le h\le1$，一致有
$$
 \boxed{\quad P_{\beta-s}^{\phi_1}(h)
                  \ge P_\beta^{\phi_0}(h)-C_A s^A
                  \ge m\sin\phi_0\,h-C_A s^A .\quad}               \tag{1}
$$
最后的下界也适用于 $\phi_1=\pi/2$。因而

* 对每个固定 $0<\phi\le\pi/2$ 和每个 $B>0$，若 $s\downarrow0$、$h\downarrow0$ 且 $h\ge s^B$，则
  $$
                \frac{P_{\beta-s}^\phi(h)}h\longrightarrow m\sin\phi.
                                                                    \tag{2}
  $$
  同一极限对该压强关于 $h$ 的左右导数也成立。
* 对所有 $0<\phi\le\pi/2$ 和每个 $B>0$，
  $$
                    s^B\widehat\chi_{\beta-s}^\phi\longrightarrow\infty .
                                                                    \tag{3}
  $$
* 对任意方向的活动块，**包括完全横向**，按[退火质量的角度不变性](tube.md#只看有限平层)，
  $$
                        \boxed{\quad
             \bar m_k(\beta-s)=o(s^B)\quad\text{对每个 } B>0 .
                        \quad}                                      \tag{4}
  $$

(3) 在非横轴上使用的是未截断的二点。它不与[原温度的斜轴截断磁化率](../thermal/screen.md)作同一解读。(4) 先平均再取对数，与[典型横向记录的指数质量下界](../doubling/speed.md)不同。没有令 $s>0$ 固定后在 (2) 送 $h\downarrow0$，也没有证明 (4) 在左邻域恒为零。

## 真实正号均值的小值事件

对 $Z=X,Y$ 写 $r_i^Z=|Z_i|$，
$$
           M_i^Z=r_i^Z\langle\sigma_i\rangle_{\beta,r^Z}^{+}.
$$
这里是真实 $\beta$ 上的全格正边界极限。下面仅在 $\phi\in[\phi_0,\phi_1]$ 使用两个方向的共同正下界 $a=\min(m\sin\phi_0,m\cos\phi_1)$。给定全体坐标绝对值 $\mathcal A$，有
$$
                 \nu_\phi(Z_i\mid\mathcal A)=M_i^Z,\qquad
                 \nu_\phi(X_iY_i\mid\mathcal A)=M_i^X M_i^Y .        \tag{5}
$$
这是[平方振幅的旋转](../../../ising-to-o-n/work/phase-diagram/rotation.md#二条件符号给出速度)的条件式。该文取 $N\ge3$，二分量也可直接用[任意分量正轴上的条件选择](../../../ising-to-o-n/work/continuity/scalar-variance/projection.md#固定环境的正边界选择)。给定该轴之外的全部投影，号律为正极限，只读该轴振幅。再给定其余轴的绝对值并平均即得 (5)。

置 $L_0=\log(1/s)$，令 $D_i(K)$ 表示 $i+Q_K$ 内处处有
$$
               r_j^X\ge1/4,\quad
               r_j^Y\ge(4L_0)^{-1},\qquad r_j^2\ge1-L_0^{-2}.
$$
对任意 $A>0$，可先选固定 $K=K(A)$，使
$$
     \boxed{\quad
       \nu_\phi\!\left(D_i(K),\
                       \min(M_i^X,M_i^Y)<s^{1/4}\right)
                                      \le C_A s^A .
        \quad}                                                       \tag{6}
$$
不是把小振幅点全部抹掉。后面在测量温度导数时强制这个固定窗口的条件，只损失一个固定系数。

证明 (6)。固定一根 $Z$，只作 $i=0$。任一半径 $L$ 的立方块 $U$ 有
$$
               \nu_\phi\{\max_{j\in U} M_j^Z<a/2\}
                                                \le C e^{-c L}.     \tag{7}
$$
确实，块和是 $\sum Z_j$ 的条件期望，由 (5)、条件 Jensen 和[遍历态高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md#一任何平移不变态的高斯支配)，其中心化指数矩代价为 $C t^2 L^5$。取 $t$ 为 $L^{-2}$ 的足够小倍数。

另一方面，任意外自旋下按原作用在 $z+Q_{2l}$ 抽取记录，记
$$
    D(z,l)=\max_{x,y\in z+Q_l}
                       -\log C^{r^Z}_{z+Q_{2l},\beta}(x,y).
$$
由[任意外界下的次指数逆矩 (1)](../resample/mass.md#结论)，有固定 $p_0>0$ 使
$$
              \log\sup_\tau\mathbb E^\tau e^{p_0 D(z,l)}=o(l).
                                                                    \tag{8}
$$
此处用未乘端点因子的版本，可取 $p_0=1/2$。有序温度属于 $\mathcal D_N$，该引理的 (1) 允许有序点，且固定外界无需平移不变。

从 $Q_K$ 伸出任意固定数目 $b$ 条互离的盒链。为使每条的指数矩能取不依赖 $b$ 的同一个阶数，给一组坐标。令
$$
   t_0=1000 b,\quad
   l_j=\lfloor t_j/(100b)\rfloor,\qquad
   t_{j+1}=t_j+\lfloor l_j/2\rfloor,\qquad
   z_{k,j}=(t_j,\lfloor k t_j/b\rfloor,0),\quad 1\le k\le b .
$$
取 $K=2000 b$。各起点在 $Q_K$ 内。相邻中心都在前一中心的 $l_j$ 盒里。不同 $k$ 的两倍盒不相交且不相邻。确实若它们的首坐标差至多 $2l_j+2l_{j'}+1$，第二坐标差至少为 $\min(t_j,t_{j'})/b-|t_j-t_{j'}|-1$，严格大于 $2l_j+2l_{j'}+1$。同一 $k$ 内按 $j$ 模 $40$ 分组后，组内两倍盒同样互离，因为每步首坐标前进至少 $0.4l_j$，且 $l_{j+1}$ 的增长由 $t_{j+1}\le(1+1/(200b))t_j$ 控制。

止于第一处 $l_J\ge L=\lceil C_A\log(1/s)\rceil$。每条链的 $\sum_{j\le J}l_j\le C_b L$。对每组给定所有盒外自旋，盒内条件独立。用 (8) 再对四十组用 Hölder，
$$
         \log\nu_\phi\exp\left(
             \frac{p_0}{40}\sum_{k=1}^b\sum_{j=0}^J D(z_{k,j},l_j)
                              \right) =o_b(L).                     \tag{9}
$$
这里 $b$ 固定，故各个有界初始尺度只付常数。所有末端盒有 $M^Z\ge a/2$ 的点，例外由 (7) 至多 $C b e^{-c L}$。

给定记录，正边界号满足
$\langle\sigma_u\rangle^+\ge C^{r^Z}_{B,\beta}(u,v)\langle\sigma_v\rangle^+$
于任意包含 $u,v$ 的有限盒，按 Griffiths 及自由增图，这里 $C^{r^Z}$ 始终为单轴符号。沿任一链由所取末端点走回。在 $D_0(K)$ 上由链首到原点还可走一条代价至多 $C K\log L_0$ 的格路，因每步两端振幅都至少为 $(4L_0)^{-1}$，原点自身的振幅也有此下界。于是若 $M_0^Z<s^{1/4}$，除去末端例外，每条链的距离和都至少是 $\frac18\log(1/s)$，只须 $s$ 对固定 $b$ 充分小。先取 $b>320(A+1)/p_0$，再取足够大的 $C_A$，(9) 的指数 Markov 界与 (7) 即得 (6)。

## 角度增益与有限图的单点比较

在任意有限自由盒 $\Lambda$，令
$$
 F_\gamma(r)=|\Lambda|^{-1}
       \log\langle e^{h\sum_{j\in\Lambda}r_j\omega_j^1}
                                      \rangle^r_{\Lambda,\gamma,0},
          \qquad B_i=r_i\partial_{r_i}F_\gamma .
$$
取 $\gamma\in[\beta/2,\beta]$。有
$$
     0\le B_i\le C/|\Lambda|,\qquad
     \sum_i B_i\ge 2\gamma\partial_\gamma F_\gamma\ge0,\qquad
     \nu_\phi[\mathbf1_{D_i(K)} B_i]
             \ge c_K L_0^{-C_K}\nu_\phi B_i-C_{A,K}s^A/|\Lambda| .   \tag{10}
$$
前两项由
$$
 |\Lambda| B_i=h\langle r_i\omega_i^1\rangle_h+
    \gamma\sum_{j\sim i}r_i r_j
       \big(\langle\omega_i\cdot\omega_j\rangle_h-
                       \langle\omega_i\cdot\omega_j\rangle_0\big)
$$
及 Griffiths 或圆周 Ginibre。证明末项时，将每个点积差乘以有场及零场两个配分。所得分子关于所有半径有非负系数。在单轴上，按[两份号的非负展开](noise.md#任意多枚边的差)，场只在第一份，故两种和差变量的场系数都非负。圆周上把两份角写成 $\theta+\psi,\theta-\psi$。普通作用只含余弦乘余弦，第一份的场有
$h r_j(\cos\theta_j\cos\psi_j-\sin\theta_j\sin\psi_j)$。
插入点积差为 $-2\sin(\theta_i-\theta_j)\sin(\psi_i-\psi_j)$。只有奇数枚场正弦时积分才可能非零，符号转正，余下是两个相同实积分的积。单点磁化乘有场配分也有非负展开。

以局部窗 $i+Q_K$ 中各点半径的总次数作截断，包括显式振幅因子。次数超过 $L_0^2$ 的尾在每项恢复分母后至多 $C_K 2^{-L_0^2}$，因为把窗内所有半径放大一倍只改动固定个有界作用，即使放大后超出单位区间。其余项在窗内各半径都改到 $[1-L_0^{-2},1]$ 后至少保留固定倍数。两配分的倍率有界。这个比较对窗穿出 $\Lambda$ 也成立。在 $\nu_\phi$ 下给定窗外自旋，$D_i(K)$ 的条件概率至少为 $c_K L_0^{-C_K}$，因为可以把正交补取在直径为常数倍 $L_0^{-1}$ 的指定小球中且保留 $Y$ 下界，再在活动块内取 $X$ 绝对值离零的固定角域。由此得 (10)。

由于改变 $\phi$ 就是实际自旋的共同转动，(5) 给
$$
 \frac{d}{d\phi}\nu_\phi F_\gamma
       =\sum_i\nu_\phi\left[B_i\,\frac{M_i^X M_i^Y}{r_i^2}\right]
       \ge c_K L_0^{-C_K}s^{1/2}\,2\gamma\,\nu_\phi\partial_\gamma F_\gamma
                         - C_A s^{A+1/2}.                           \tag{11}
$$
确实在 (6) 例外以外的好窗上，所乘因子至少为 $s^{1/2}$，例外用 (10) 的逐点上界。有限图的 $F$ 在各平方坐标上光滑，零振幅处可由极限解释导数。

让角度由 $\phi_0$ 增至 $\phi_1$，同时 $\gamma$ 线性由 $\beta$ 降至 $\beta-s$。若 $s$ 足够小，$s/(\phi_1-\phi_0)\le c_K L_0^{-C_K}\beta s^{1/2}$。由 (11)，末端期望至少是初端期望减去 $C_A s^{A+1/2}$。盒极限即给 (1) 第一项。原温度下给定正交补及盒外方向，在真实条件核用 Jensen 再去掉边界，即给 $P_\beta^\phi(h)\ge m\sin\phi\,h$。由 (11) 的非负精确式及连续性，还可把末端继续增至 $\pi/2$ 而保持冻结温度不变。

## 后果

由[原温斜轴压强的切线](../thermal/oblique.md#结论)，$P_\beta^\phi(h)/h\to m\sin\phi$。又 $P_{\beta-s}^\phi\le P_\beta^\phi$。在 (1) 中先取任意 $\phi_0<\phi$，$A>B$，再令 $\phi_0\uparrow\phi$，即得 (2)，左右导数用 $h/2,h,2h$ 三个点的割线夹住。取 $h=s^{B+1}$，由[零场条件二次上界](window.md#三维真实温度抽到的记录) $P_\gamma^\phi(h)\le h^2\widehat\chi_\gamma^\phi/2$ 得 (3)。最后按[平层公式 (3)](tube.md#只看有限平层)，在任一固定 $0<\phi<\pi/2$ 用 (3) 的任意高幂，得到 (4)。
