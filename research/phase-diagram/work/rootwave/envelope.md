# 前线性多个零点的位移与驻点振幅

研究推导，待复核。沿用[整盒模长](shape.md)的三维周期模型、二次幂边长 $L$、有序紧区间 $J$ 以及 $X_L,m,\rho,d,D$。零场单球面分量的特征函数为 $\phi(z)$，正根为 $q_j$，每对相邻正根间的驻点为 $p_j$。周期盒的特征函数 $F(r)$、正根 $r_j$、驻点 $u_j$ 及 $H_j=D\log |F(u_j)|$ 同[驻点反演](stationary.md)。令
$$
      \mathcal S=\sum_{n\ne0}(4\pi^2|n|^2)^{-2},
      \qquad A_\rho(\mathrm i t)=B_\rho(t)e^{\mathrm i\psi_\rho(t)},
$$
$A_\rho$ 为[模长极限的配分 (1)](shape.md#结论)，取从零连续的相位。写 $v_n=t/(4\pi^2\rho |n|^2)$，则
$$
 \begin{aligned}
    \log B_\rho(t)&=-\frac d2\sum_{n\ne0}\log(1+v_n^2),\\
    \psi_\rho(t)&=d\left[-g_\square t/\rho+
                          \sum_{n\ne0}(v_n-\arctan v_n)\right].
 \end{aligned}                                                       \tag{1}
$$
对 $t>0$ 有 $0<B_\rho(t)<1,\ \psi_\rho(t)>0$。

## 序号到边长尺度

对任意固定 $C>0$，在 $1\le j\le C L$ 及 $\beta\in J$ 一致有
$$
 \boxed{\begin{aligned}
      V m r_j &= q_j-\psi_\rho(q_j/L)+o(1),\\
      V m u_j &= p_j-\psi_\rho(p_j/L)+o(1),\\
       \frac{F'(r_j)}{Vm\phi'(q_j)}
            &= B_\rho(q_j/L)+o(1),\\
       \frac{F(u_j)}{\phi(p_j)}
            &= B_\rho(p_j/L)+o(1),\\
       \frac{-F''(u_j)}{(Vm)^2 F(u_j)}
            &=1+o(1).
 \end{aligned}}                                                     \tag{2}
$$
第一行在 $j/L$ 落在严格正的紧区间时给出**确定方向、常数阶的位移**。相位可越过多次完整周期，(2) 中不依模 $2\pi$ 取值。

设 $j=j(L)$ 且 $j/L\to y>0$。对同一有序分支内的 $a<b$，
$$
      \lim_{L\to\infty}\int_a^b H_{j(L)}(\beta)\,d\beta
           =\log B_{\rho(b)}(\pi y)-\log B_{\rho(a)}(\pi y).         \tag{3}
$$
因 $\rho$ 在有限有序分支右端[随磁化消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#三维球面模型中剩余刚度与磁化同时消失)，若该端存在，先取尺寸极限再令 $b$ 逼近该端，(3) 必趋于负无穷。只取 (1) 中某个非零 $n$ 已足够。此处未在 $j/L\to y>0$ 的情形对 (2) 的余量求温度导数。

## 逐根识别

写
$$
    f_L(z)=F(z/(Vm))=\mu_0\phi(z(1+X_L/L)).
$$
单球面密度正比于 $(1-T^2)^{d-1}$。其傅里叶变换满足
$$
  \phi''+\frac{2d}z\phi'+\phi=0,\qquad
  \phi^{(b)}(z)=2c_N z^{-d}
       \left[\operatorname{Re}(\mathrm i^b e^{\mathrm i(z-\pi d/2)})
                                          +O_b(1/z)\right]\quad(z\ge1).  \tag{4}
$$
其中 $c_N=2^{d-1}\Gamma(N/2)/\sqrt\pi$。首式由分部，次式也可在两端分别将光滑因子取端点值，再对余项分部得到。具体地，在端点距离 $w$ 处用 $w^{d-1}e^{-w}$ 提取首项，其傅里叶积分为 $\Gamma(d)(1\pm\mathrm i z)^{-d}$。余项为 $w^d$ 乘光滑因子，在 $w\le1/z$ 直接积分，在 $w\ge1/z$ 分部超过 $d+1$ 次，边界项也至多 $O(z^{-1-d})$。插入 $(\mathrm i T)^b$ 同理。

在 $z\ge1,\ z\le C' L$，$b=0,1,2$，有
$$
 \frac{z^d f_L^{(b)}(z)}{2c_N}
      = B_\rho(z/L)
          \operatorname{Re}\!\left(\mathrm i^b
             e^{\mathrm i(z-\pi d/2+\psi_\rho(z/L))}\right)
                              +O(1/z)+o(1) .                         \tag{5}
$$
确实在 $|X_L|\le L/2$ 用 (4)，因子 $(1+X_L/L)^{b-d}$ 可按一阶矩换成一，余下特征函数由[模长极限 (2)](shape.md#结论)一致收敛。截去的部分即使乘 $z^d$ 也由足够高的整盒矩消去。在有界 $z$ 区间，连同固定阶导数直接有 $f_L\to\phi$，由 (4) 的微分方程知 $\phi$ 的正零点及其正驻点各自简单。

在足够大的固定 $z_0$ 以上，(5) 的相位对 $z$ 严格递增，导数 $1+O(1/L)$，$B_\rho(z/L)$ 离零有正界。按相位在每个余弦零点两侧取固定小邻域，首阶导数在其中有确定符号，邻域两端函数异号，邻域外函数不为零。对驻点用正弦及二阶导数。选 $z_0$ 使两类邻域都避开它，编号由 $[0,z_0]$ 的收敛与单球面接上，因 $\psi_\rho(z_0/L)=o(1)$。于是大序号时相位与对应单球面零点或驻点的相位相差 $O(1/j)+o(1)$，特别 $q_j,p_j=\pi j+O(1)$。预取 $C'>\pi C+1$ 足够大，利用 $\psi_\rho$ 在紧集上 Lipschitz，得到 (2) 的位置式，大序号的 $O(1/j)$ 由先截固定序号再增大截点消去。代回 (5) 得其余三式。驻点比值在整个紧区间内一致离零，取对数做两端差给 (3)。

## 较小序号的逐温度展开

对每个固定 $0<\epsilon<1$，存在 $\eta>0$，在 $1\le j\le L^{1-\epsilon}$ 有
$$
 \boxed{\begin{aligned}
   \frac{V m r_j}{q_j},\quad \frac{V m u_j}{p_j}
       &= 1+\frac{d g_\square}{\rho L}+O(L^{-1-\eta}),\\
    \log\left|\frac{F(u_j)}{\phi(p_j)}\right|
       &=-\frac{d\mathcal S}{2\rho^2}\frac{p_j^2}{L^2}
                               +O\!\left(L^{-\eta}\frac{p_j^2}{L^2}\right),\\
    H_j&=\frac{d\mathcal S\,D\rho}{\rho^3}\frac{p_j^2}{L^2}
                               +O\!\left(L^{-\eta}\frac{p_j^2}{L^2}\right).
 \end{aligned}}                                                       \tag{6}
$$
每式可取任意固定阶温度导数，余项保持所示阶数。第一行的两个量各自取同一展开。

令 $a=1+\mu_0 X_L/L$，$\sigma^2=\operatorname{Var}_0 X_L$，$g_L(z)=f_L(z/a)$。在 $1\le z\le C' L^{1-\epsilon}$ 有
$$
   g_L(z)=\phi(z)+\frac{\sigma^2 z^2}{2L^2 a^2}\phi''(z)
                     +O\!\left(z^{-d}(z/L)^3\right).                 \tag{7}
$$
余项及任意固定阶混合 $D,\partial_z$ 导数同界。事实上将
$$
            g_L(z)=\mu_0\phi\left(z+\frac z{La}(X_L-\mu_0 X_L)\right)
$$
作高固定阶 Taylor 展开。各项的矩及温度导数由[逐温度矩 (2)](shape.md#结论)一致控制，$z$ 导数用 (4)。为解释高阶余项，在 $|X_L-\mu_0 X_L|\le La/2$ 上用积分余项，所有中间点的 $\phi$ 导数为 $O(z^{-d})$。截到 $b$ 次时原有因子 $(z/L)^{b+1}$，每个显式温度导数最多付固定幂的 $L$ 和固定阶矩，因 $D^kX_L=O_k(L)$ 逐构形成立。测度求导最多付 $C_k V^k$。选 $b$ 足够大，$(z/L)^{b-2}$ 吸收这些损失。其余构形直接估函数及有限项和，固定幂损失由任意高固定阶矩吸收。所有分区都在实际求导后使用。故 (7) 成立。

在 $q_j,p_j$ 的固定小邻域分别用 (7) 求根及求驻点。这些邻域可一致选取，因为 $|\phi'(q_j)|\asymp q_j^{-d}$，$|\phi''(p_j)|=|\phi(p_j)|\asymp p_j^{-d}$，且 (4) 控制更高阶导数。由 (2) 及 $a=1+O(1/L)$，所求正是同编号的点。位置改变量满足
$$
        V m r_j a-q_j=O((q_j/L)^2),\qquad
        V m u_j a-p_j=O((p_j/L)^2),
$$
且对任意固定阶温度导数亦然。先用均值定理，再对隐式方程逐阶求导，分母有上述下界，含正阶温度导数的 $g_L$ 各项均有 $(z/L)^2$ 因子。用 $a$ 的展开给出 (6) 首行。将驻点位置代回 (7)，$\phi'(p_j)=0$ 使其改变量只产生四次阶误差。又 $\phi''(p_j)=-\phi(p_j)$，得到
$$
    \log\left|\frac{F(u_j)}{\phi(p_j)}\right|
       =-\frac{\sigma^2 p_j^2}{2L^2 a^2}+O((p_j/L)^3)
$$
及各阶导数。再用 (2) 的模长矩展开，指[整盒模长 (2)](shape.md#结论)，即得 (6)。

## 首根反演的哪部分尚未控制

取 $J_L=\lfloor L^{1-\epsilon}\rfloor$。对[驻点反演 (1)](stationary.md#同一套正权)的前 $J_L$ 项，由 (2)、(6) 有
$$
      \sum_{j\le J_L}w_j(-s_1) H_j
           =\frac{4d\mathcal S\,D\rho}{\rho^3}\frac{J_L}{L^2}
                                +o(J_L/L^2).                        \tag{8}
$$
事实上由[驻点二点 (4)](stationary.md#立方环面的纵向二点)，$w_j(-s_1)=4(1+o(1))/(p_j^2-q_1^2)$，此处 $p_j^2-q_1^2$ 与 $p_j^2$ 一致可比。又 $p_j^2/(p_j^2-q_1^2)$ 的前 $J_L$ 项平均趋于一。

这些项在有序点只占渐消的速度，即使每项都有相同符号，也不能据此判断 $D m$。反过来，(6) 说明有序分支的刚度可用**一个驻点的损失**读取，例如
$$
       \lim_{L\to\infty}
          \frac{H_1}{-\log|F(u_1)/\phi(p_1)|}=2D\log\rho .
$$
若在任意正紧温区能以可积函数从下控制该比值在有序温度处的下极限，即足以排除重入。对实际最近邻边尚无此单侧估计。
