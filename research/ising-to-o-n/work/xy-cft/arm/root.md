# 在指定根把远端换成一枚中间点

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。用全格零场的复二点 $G_\infty$，记 $g_s=G_\infty(0,se_1)$，$b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle_\infty$，$d_s=b_s/g_s$，$\Gamma_s=s^3 b_s$。固定两个端点 $x,y$，$s\le|x-y|_\infty$。记 $Q_s(x)$ 为半径 $s$ 的格点立方盒，$D_s=\sum_{i\in Q_s(x)}T_i$。则在实色横向路上
$$
 \boxed{\qquad
   \limsup_{\rm box}\ \mu_{xy}\{D_s\le z\Gamma_s\}
      \le C e^{-c\sqrt{\log(1/z)}}\,G_\infty(x,y),
                   \qquad 1/\Gamma_s\le z\le1 .
 \qquad}                                                         \tag{1}
$$
$\mu_{xy}$ 取单实色未归一单位，有限自由盒先穷竭。允许将左边改用任意非负纵场，因逐路撤场只增大测度。改计不同访问点数后可取全部 $0<z\le1$。与[体窗起步](lower.md)不同，两个端点都指定。与[振幅反射下尾](../pressure/tail.md)相比，允许 $D_2=3/2$ 而不需用累计二荷和作单位。

## 两个有限图不等式

用[零场的时间衰减](damping.md)，初图为有限自由盒。上标 $q$ 表示任意平方振幅削弱，所有标签也带实际振幅。记 $C_q(P)$ 为复荷矩，$G_q(a,b)=C_q(a-b)$，$H^q_{ab}(i)=C_q(2i-a-b)$。取点 $w,i$，下文均与 $x,y$ 互异。则
$$
  \begin{split}
   G_q(x,w)G_q(i,y)
        &\ge G_q(i,w)G_q(x,y)-C_q(w+y-x-i),\\
   H^q_{xy}(i)G_q(i,w)
        &\ge H^q_{xw}(i)G_q(i,y)-H^q_{yw}(i)G_q(i,x).
  \end{split}                                                       \tag{2}
$$
首式由[四条外腿 (1)–(2)](../../switch/identity.md#四个外腿)得出。在该文 $P=wy\mid xi$ 的记号下，另外两种二点积的差是 $[n_P(n_Q-n_R)]$ 或其负，绝对值至多 $[n_P^2]$。第二式是[同号三角](../../large-charge/collisionlimit.md#两条格点比较)。两式均可先将正振幅吸入耦合，各项的外腿因子相同。

## 一个尺度的换端

以 $D=|x-y|_\infty$、$A=G_\infty(x,y)$，取大整数 $L$、$r\ge r_0$、$l=Lr\le D/10$，置 $w=x+l e_1$。记 $I=Q_r(x)\setminus Q_{\lfloor r/2\rfloor}(x)$。对 $i\in I$，有
$$
   \begin{aligned}
    G_\infty(i,w)&\asymp g_l,& H^\infty_{xw}(i)&\asymp g_l b_r,\\
    C_\infty(w+y-x-i)&\le C g_l A L^{-\alpha},
       &H^\infty_{yw}(i)&\le C A b_l .
   \end{aligned}                                                    \tag{3}
$$
$\alpha>0$ 可取小于 $D_2-2\Delta$ 的固定数。第一行的三点用[原格两近腿比较 (1)](../pole/lattice.md#结论)，将两枚近腿重合在 $i$，取 $L$ 大于固定常数。第二行依次用[一端裂腿 (3)](../pole/history.md#结论)和[一枚远端 (2)](../../large-charge/onefar.md#结论)，其中 $d_l/d_r\lesssim L^{-\alpha}$。以上所有上界均可用 Ginibre 传到 $q$ 图。

记当前端点质量 $A(q)=G_q(x,y)$，局部误差
$$
     E_r(q)=\frac1{|I|}\sum_{i\in I}
         \left[\frac{(G_\infty-G_q)(i,w)}{g_l}
          +\frac{H^\infty_{xw}(i)-H^q_{xw}(i)}{g_l b_r}\right].
$$
该量非负，逐份削弱后不减。对每一份 $q$，断言
$$
       \frac1{\Gamma_r}\int D_r\,d\mu^q_{xy}
             \ge c_1 A(q)-C_1 E_r(q)A(q)-C_1 L^{-\alpha}A .        \tag{4}
$$
确实若 $E_r(q)$ 小于固定常数，则至少一半 $i\in I$ 满足 (3) 第一行两个下界的固定倍数。对这些点，(2) 首式给 $G_q(i,y)\ge c A(q)-C L^{-\alpha}A$，再用第二式及 $G_q(i,x)\le C g_r$ 得
$$
                  H^q_{xy}(i)\ge c b_r A(q)-C b_r L^{-\alpha}A .
$$
这里误差使用 $b_l g_r/g_l\le C b_r L^{-\alpha}$。按[一访](pairing.md#一枚访问点)有 $\int T_i\,d\mu_{xy}^q=H^q_{xy}(i)/4$。求和即得 (4)。若误差不小，则放大 $C_1$ 即够。换端只在当前图使用 (2)，含真正远端的误差项才回到未削弱图。

## 较大尺度的影响

在任意当前图 $q$ 上，以 $\mathbf1_{Q_R(x)}/\Gamma_R$ 运行[时间衰减](damping.md#有场的随机削弱)至 $q(t)$，$0\le t\le1$。若 $R\ge l$ 或 $R=r$，则存在固定 $\nu>0$ 使
$$
     \mathbb E_q E_r(q(t))\le E_r(q)+
           C\sqrt t\,\min(1,(l/R)^\nu).                            \tag{5}
$$
先设 $R\ge l$。对 $u=x$ 或 $u\in I$，
$$
       \int D_R\,d\mu^q_{uw}\le C g_l\Gamma_R(l/R)^{2\nu}.
$$
在距 $x$ 为 $O(l)$ 的部分用[普通桥上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)，得 $C g_l\Gamma_l$。对更远的二进档 $a\asymp|j-x|_\infty$，按[两端近团的二荷上界](../pole/exponent.md#两端的逐点上界)有 $H_{uw}^q(j)\le C b_a^2 g_l/b_l$，该档求和至多 $C g_l\Gamma_a b_a/b_l$。如[条件误差](damping.md#两个尺度)用 $\Gamma_a/\Gamma_R,b_a/b_l$ 的幂次比较求和。$R=r$ 时直接用上占据，得 $C g_l\Gamma_r$。

于是 $E_r$ 的第一部分在平均后增量至多为上述界乘 $C t/(g_l\Gamma_R)$。第二部分的平均增量至多
$$
    \frac C{g_l\Gamma_r}\int D_r(1-e^{-tD_R/\Gamma_R})\,d\mu^q_{xw}.
$$
对第一因子用同一上占据的二阶矩 $C g_l\Gamma_r^2$，第二因子平方至多为 $tD_R/\Gamma_R$，所以 Cauchy 给 (5)。所有上界保留 $g_l$ 而不损失端距。

## 选取间隔

从 $r_1=\lfloor s/(10L)\rfloor$ 起，以 $r_{j+1}=\lfloor r_j/L^2\rfloor$ 向下取 $k$ 级，均保持 $r_j\ge r_0$。每级用 $R=r_j$ 运行同一固定小时间 $\lambda$。记 $q_j$ 为进入第 $j$ 级的表，$q_j(t)$ 是该级已进行 $t$ 后的表。写 $S_j=\mathbb E A(q_j)$。先把自由盒取大，使全部所用 $E_{r_j}(\mathbf1)$ 至多为 $L^{-\alpha}$，由有限个二点和三点自由穷竭即可。取 $\alpha$ 更小使 $\alpha\le\nu$。大尺度与当前中间点的间隔至少一倍 $L$。由 (5) 的几何和，
$$
        \mathbb E E_{r_j}(q_j)\le C L^{-\alpha} .
$$
在本级用 $A(q_j(t))\le A(q_j)$ 及 (5) 的 $R=r_j$ 情形，得到
$$
 \mathbb E[A(q_j(t))E_{r_j}(q_j(t))]
                     \le C A L^{-\alpha}+C\sqrt\lambda\,S_j .
$$
由衰减恒等式，本级 $A$ 的平均负导数为 (4) 左边的平均乘二。以 (4) 积分，并用本级平均质量至少是 $S_{j+1}$，得到
$$
     (1+c_2\lambda)S_{j+1}
       \le (1+C_2\lambda^{3/2}) S_j+C_2\lambda A L^{-\alpha}.
$$
选定 $\lambda$ 使 $S_{k+1}\le C A(e^{-c_3 k}+L^{-\alpha})$。当前步骤的误差要乘 $S_j$，若一律以初始质量 $A$ 代替便无法得到这项结论。

最后取 $n=\log(1/z)$ 充分大，$L=\lceil e^{\sqrt n}\rceil$，$k=\lfloor c_4\sqrt n\rfloor$，$c_4>0$ 足够小。由于 $z\Gamma_s\ge1$ 及 $\Gamma_s\le s^3$，所有格点取整后仍可保证 $r_k\ge r_0$ 以及 $3\log(s/r_k)\le n$。$\sum_j1/\Gamma_{r_j}\lesssim1/\Gamma_{r_k}$。由 $b$ 单调，在 $D_s\le z\Gamma_s$ 上
$$
       \sum_{j=1}^k\lambda D_{r_j}/\Gamma_{r_j}
               \le C\lambda z\,\Gamma_s/\Gamma_{r_k}
               \le C\lambda z(s/r_k)^3\le C\lambda .
$$
而 $S_{k+1}=2\int\exp(-\sum_j\lambda D_{r_j}/\Gamma_{r_j})\,d\mu_{xy}$，故上面的收缩式给 (1)。有界 $n$ 只须调常数。此法的绝对误差来自 (3) 含 $y$ 的两项，尚未将尺度间隔取成常数。
