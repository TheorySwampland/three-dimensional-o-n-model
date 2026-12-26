# 有质量的横向层和与横截面内的扩散上界

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。在 $0<h\le1$ 齐次场下取一根横轴二点 $T(x)$，也允许 $h=0$ 且严格零场磁化率有限时的周期极限。记 $\chi=\sum_x T(x)$，$\tau$ 为沿第一格轴的指数质量，$\lambda=\min(\tau,1)$，$B=\chi\lambda$。以下常数可在正紧逆温区间一致取。

## 结论

在 $l\ge1/\lambda$ 上，对 $y\in\mathbb Z^2$ 有
$$
 \boxed{\quad
        \sum_{|y|_\infty\ge D} T(l,y)
           \le C B e^{-\tau l}
             \exp\left[-c\min\left(
                 \frac{\lambda D^2}{l},\lambda D\right)\right]
                       \qquad(D\ge0).
       \quad}                                                       \tag{1}
$$
特别对任意 $k\ge0$，
$$
          \sum_y |y|_\infty^k T(l,y)
             \le C_k B e^{-\tau l}(l/\lambda)^{k/2}.
                                                                    \tag{2}
$$
由[谱边原子 (1)](pole.md#结论)，$\sum_y T(l,y)\ge c e^{-\tau l}$。因此在固定温度和场上，即使还不知道原子与其余谱之间是否有隙，横向位移除以 $\sqrt l$ 后也有一致的任意阶矩。没有给出扩散常数下界或高斯极限。式 (1) 的常数中保留了 $B$，它与最慢模实际谱重的比目前不一定有统一上界。

在严格零场磁化率有限时，(1) 及谱边原子的输入仍成立。正的指数质量用[可和区的指数尾](../disorder/stable.md)。原子证明只需横向切面式，$N\ge3$ 时[零场切面](../../../ising-to-o-n/work/continuity/charge-mass.md#二在有垂直实场的切面与四点)可直接取正交场为零，$N=2$ 时[有号检验](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一枚访问点)也允许纵场为零。因此 $\tau$ 一致有上界，$B$ 一致离零。

## 固定横向频率时的正谱

记
$$
      F_l(p)=\sum_{y\in\mathbb Z^2}
                         e^{\mathrm i p y_1}T(l,y),\qquad p\in\mathbb R.
$$
由第一轴上的整面与半整面反射正性，每个 $p$ 都有非负有限测度 $\omega_p$ 使
$$
                      F_l(p)=\int_{[0,e^{-\tau}]} r^l d\omega_p(r).
                                                                    \tag{3}
$$
确实先在大方形截面上用 $e^{\mathrm i p y_1}$ 乘横向自旋求和，除以点数平方根，读其正转移矩。由绝对可和及测度弱紧取极限。$0\le F_l(p)\le F_l(0)$ 由 (3) 的未限支撑形式及 $T\ge0$ 给出，所以 $p=0$ 的支撑上界对所有 $p$ 均成立。另有
$$
       F_l(0)\le CB e^{-\tau l}\quad(l\ge1/\lambda).
$$
事实上 $e^{\tau l} F_l(0)$ 不增，将最初 $\lceil1/\lambda\rceil$ 个层和相加即可。

还需要横向复条带。对任何 $l\ge1/\lambda$，
$$
                     |F_l(p)|\le C B
                     \qquad (|\Im p|\le c_0\lambda).                \tag{4}
$$
这里要省下一个因子 $1/\lambda$。将第二坐标作时间，取 $j=|x_2|\ge 4/\lambda$，用[格点转移锥 (1)](../erosion/cone.md#转移能量和格点动量的显式下界)，余下一个频率 $p$ 实、另一个取零，转移能量至少为 $c|p|$。齐次实场保留全部所需的空间反射正性。因而按坐标置换，
$$
 \begin{aligned}
        \sum_{x_3}T(l,j,x_3)
           &\le \frac1{2\pi}\int_{-\pi}^\pi F_j(p)\,dp\\
           &\le \frac{F_{\lfloor j/2\rfloor}(0)}{2\pi}
                         \int_{-\pi}^\pi e^{-c j|p|/2}\,dp
              \le C B j^{-1}e^{-\tau j/2}.
 \end{aligned}
$$
谱锥可用于指定频率，因为在绝对可和时刻，逐时刻 Fourier 系数连续，对正谱矩的上界可由几乎处处延到每一点。对 $j\ge4/\lambda$ 加上 $e^{c_0\lambda j}$ 后仍可求和，小 $j$ 部分直接用 $F_l(0)$，得 (4)。这里 $c_0>0$ 取充分小。

## 按质量步长展开转移

置 $b=\lceil1/\lambda\rceil$，将 $l\ge b$ 写成 $l=d+k b$，$b\le d<2b$，$k\ge0$。记 $C_m$ 为第一类 Chebyshev 多项式，$C_m(\cos\theta)=\cos(m\theta)$。对实频率 $p$ 置
$$
       A_m(p)=\int (e^\tau r)^d
             C_m((e^\tau r)^b)\,d\omega_p(r).
$$
由 (3) 有 $|A_m(p)|\le C B$。另一方面按多项式展开，它是 $e^{\tau(d+j b)}F_{d+jb}(p)$ 的有限线性组合，$0\le j\le m$，系数绝对值和至多 $3^m$，由三项递推即得。由于 $\tau b$ 有统一上界，(4) 给
$$
           |A_m(p)|\le C B e^{C m}
                   \qquad(|\Im p|\le c_0\lambda).
$$
因此三线引理给出
$$
           |A_m(p)|\le C B
                      \exp(C m|\Im p|/\lambda)
                    \qquad(|\Im p|\le c_0\lambda).
$$

令 $S_k$ 为 $k$ 步简单对称随机走的和，则
$x^k=\mathbb E C_{|S_k|}(x)$，只需取 $x=\cos\theta$。由 (3)，
$$
              e^{\tau l}F_l(p)=\mathbb E A_{|S_k|}(p).
$$
右侧是有限和，实频率恒等式传至整个条带。因 $\mathbb E e^{v|S_k|}\le2e^{k v^2/2}$ 对 $v\ge0$ 成立，遂有
$$
        |F_l(p)|\le C B e^{-\tau l}
                              e^{C l(\Im p)^2/\lambda}
                           \qquad(|\Im p|\le c_0\lambda).
                                                                    \tag{5}
$$
取 $p=\pm\mathrm i v$，用 $T\ge0$ 及指数尾的最优 $v$，再对两根横轴求和即证 (1)。积分得 (2)。

若记 $\mathcal C=\{q\in\mathbb R^3:\sum_x e^{q\cdot x} T(x)<\infty\}$，则还有
$$
      |q_1|+ C |q_\perp|^2/\lambda<\tau,\quad
                    |q_\perp|\le c\lambda
                           \quad\Longrightarrow\quad q\in\mathcal C.
$$
这是在 (5) 中用 Cauchy 同时给两根横轴加权，再按 $l$ 求和。它给出每个格轴方向上收敛域边界的内切球，球半径至少为质量的固定倍数。这里不要求先有支撑端点附近的谱隙。
