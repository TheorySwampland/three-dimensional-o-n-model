# 磁通与物质流的高动量首项和质量差

**研究推导，待复核。** 固定 $\kappa>0$，依[共同参数次序](step.md)预留本文所需的有限个常数，再取充分小的 $d,e>0$。先用[共同物理质量轴](unique.md)上任一压强可微点真空，也允许任何折点的两侧真空。$q_t$ 是 $T$ 在[原有中心](thermal.md)的均值密度，$Y=J/c_e$，$c_e=e/(2\pi)$。以 $p$ 表示动量**长度**，$f_t$ 为[无隙磁通谱](spectrum.md#从法向读数取零横动量)的归一横向乘子，即 $\widehat C_Y=\Pi_T f_t(p^2)$。$\Delta$ 表示这类真空间的任一后值减前值，特别允许同一折点的后、前两份真空。

## 结论

有 $\delta>0$，使 $p\to\infty$ 时
$$
 \boxed{\begin{aligned}
     1-f_t(p^2)&=\frac{e^2}{16 p}+O(p^{-1-\delta}),\\
       \Delta f(p^2)&=-\frac{e\,\Delta q}{p^2}+O(p^{-2-\delta}).
 \end{aligned}}                                                     \tag{1}
$$
这里 $\Delta f(p^2)$ 是乘子之差。常数对每个固定实质量紧集和其中的上述真空一致。第二式确定差的首项，未将各份真空的二次阶余项分别识别为常系数。对[整数物质流](../diagonal/matter.md#物质流谱与接触项) $K$，写 $\widehat C_K=\Pi_T D_t(p)$，则
$$
             D_t(p)=p/16+O(p^{1-\delta}),\qquad
             \Delta D(p)=\Delta q/e+O(p^{-\delta}).
\tag{2}
$$
因为 $D_t(p)=p^2(1-f_t(p^2))/e^2$。特别，若 $t$ 是压强折点，则
$$
   \lim_{p\to\infty}p^2[f_{t+}(p^2)-f_{t-}(p^2)]
                     =2e^2[P'_+(t)-P'_-(t)]>0 .
\tag{3}
$$
因此两侧磁通边缘必然不同。这里没有断言存在折点。

## 从局部方差到别名和

先固定两个可微点。由[可微点的全族唯一性](unique.md#结论)，可在每层取同一大环面列、用同一中心和两份物理质量增量。以 $a=d5^{-h}$，$g=e\sqrt a$，$l=-\log g$，$s=5^{N-h}$。读任意两条高度 $h$ 的单位键，位置取原点及 $x$，$|x|_\infty\le B_0 l$，方向任意。$w$ 为它们的线性组合，系数模至多一。$B_0$ 是本页末段选出的固定数。将[局部键角变分 (3)](probe.md#读数与结论)和[两个高斯系数的消元 (1)、(7)](vertex.md)相接。

* 首式中的 $L_t$ 用[真空纯角 Hessian (1)](../current/hessian.md#结论)换成带钉行列式二导，再与粗量的 $\mathbb E_{\rm G}(D_w-J_w^2)$ 合并，得到 $\mathcal D_1(v)/16$。
* 第二式用 $\tau_s(D_w-J_w^2)\to\mathcal D_2(v)$。
* 两式中 $v$ 按 $\mathcal C_\infty v=d w$ 确定至核空间，在所有面测试中可取投影解 $v=\mathcal C_\infty^\dagger d w$。因为另一解的差给连续测试的横向零向量。

这里所有误差可保留某个正幂，且对所述两键位置一致。为明确这一点，[一步投影](reduction.md#两阶结论)的余量和[热场常模差](mean.md#结论)都为固定正幂。[变分展开 (6)](probe.md#分出两种阶数)中零阶自由替换给 $O(a^\zeta)$ 乘对数幂。方向至多两条，因此取覆盖其邻域的根盒仍只有 $O(l^3)$ 站，树路填充仅多固定对数幂。所有远站的误差按到两条键的距离求尾。选取[一步公式](step.md#一步公式)的 $B_*$ 时先取大于 $10 B_0$，并为所需指数尾留足余量，再选活动窗口 $K$。在[纯角 Hessian 估计](../current/hessian.md#结论)中只需固定两条、无位置依赖的版本。$s$ 及体积的极限始终逐个固定 $h$ 取，所以无需这些极限的统一速率。

定义两个误差函数
$$
        E_1(p)=1-f_t(p^2)-\frac{e^2}{16 p},\qquad
        E_2(p)=\Delta f(p^2)+\frac{e\,\Delta q}{p^2}.
$$
于是对 $j=1,2$，有某个 $\delta_0>0$ 使
$$
    \left|\int_{\mathbb R^3} E_j(|u|/a)
                        |\Pi_T(u)\widehat h_v(u)|^2
                                      \frac{d^3u}{(2\pi)^3}\right|
                         \le C_{B_0} a^{j+\delta_0}.
\tag{4}
$$
这里 $h_v$ 为[帐篷测试](../diagonal/projection.md#两次极限)。第一行的权来自 $g^2=e^2 a$，第二行来自 $g^2 a/e=e a^2$。后者的负号来自变分公式中 $J_w^2-D_w$。

## 一个有界的周期矩阵

用面标号，写 $P_2(u)=*^{-1}\Pi_T(u)*$，即连续恰当面投影。令
$$
   b(v)=\int_0^1 e^{itv}\,dt,\qquad
   R_{\mu\nu}(u)=b(u_\mu)^2 b(u_\nu)^2 b(u_\lambda),
                       \qquad \{\mu,\nu,\lambda\}=\{1,2,3\}.
$$
以 $R$ 为相应对角阵，$u_n=\theta+2\pi n$。在 $[-\pi,\pi]^3$ 除原点外置
$$
 \begin{aligned}
  \mathcal C(\theta)&=\sum_{n\in\mathbb Z^3} R(u_n)P_2(u_n)R(u_n)^*,\\
  M(\theta)&=\mathcal C(\theta)^\dagger d(\theta),\\
  G_{a,j}(\theta)&=M(\theta)^*
                \left[\sum_n E_j(|u_n|/a)R(u_n)P_2(u_n)R(u_n)^*\right]
                                                        M(\theta).
 \end{aligned}                                                       \tag{5}
$$
$d$ 在键和面起点的 Fourier 约定下取格外差分。按[折回公式及统一像空间下界](../diagonal/projection.md#有限环面)，$\mathcal C=\mathcal C_\infty$，$\|M(\theta)\|\le C|\theta|$。$(5)$ 中 $R$ 是从细频率到粗频率的平均，故合成窗用 $R^*$。将 (4) 按频率胞拆开，左边正是 $\int \widehat w^* G_{a,j}\widehat w$ 的绝对值，采用归一化环面体积。实极化得每个矩阵元满足
$$
              |\widehat G_{a,j}(x)|\le C_{B_0} a^{j+\delta_0}
                         \qquad (|x|_\infty\le B_0 l).
\tag{6}
$$
实方向足够，因为核的格点系数为实数且整体为对称型，平移一枚键的读数给指定的两点系数。

矩阵 $G_{a,j}$ 有两个与质量无关的界。

1. 它在整个实环面上一致有界。确实 $0\le f_t\le1$，$q_t$ 在紧段上有界，$n=0$ 的 $a^j/|\theta|^j$ 至多二次奇性由两端 $M$ 的一次零点抵消。其它项用 $|b(u_{n,k})|\le C/(1+|n_k|)$ 求和。
2. 在任何固定的非零实动量紧集附近，它有一个共同而且一致有界的复邻域。将共轭符号以参数取负延拓，将 $|u|^2$ 改为 $u\cdot u$。在足够小的邻域内，所有 $u_n$ 的平方实部均至少为其实点值的固定正倍数。由[正质量积分](spectrum.md#从法向读数取零横动量)，$z/(z+a^2 m^2)$ 在这个域内一致有界，谱总质量至多一。平方根取正实分支。各坐标的 $b$ 仍有上述可和乘积界。$\mathcal C^\dagger$ 可写成 $(\mathcal C+I-P_{\rm cur})^{-1} P_{\rm cur}$，$P_{\rm cur}$ 为粗恰当面投影，离开零点有解析式。由像空间统一下界，逆在小邻域保持有界。

## 只用对数个格步恢复非零点值

说明一个局部插值事实。若一族周期函数 $F$ 在实环面上模至多 $C$，且在给定紧集附近的统一复盒中模至多 $C$，则该紧集上
$$
       |F(\theta)|\le C'(1+N)^3
           \max_{|x|_\infty\le3N}|\widehat F(x)|+C'e^{-cN}.
\tag{7}
$$
证明用三个变量张量积的核
$$
        K_N(v)=\prod_{i=1}^3
              \left[\sum_{k=-2N}^{2N}e^{ikv_i}\right]
                                    \cos^{2N}(v_i/2).
$$
每个因子的 Fourier 系数至多一，$[-N,N]$ 上为一，$[-3N,3N]$ 外为零。故卷积保留各坐标次数至多 $N$ 的三角多项式。固定小实盒外核的绝对积分至多 $C N^3 e^{-c_0 N}$。以 $\theta$ 为中心，在附近用 $z_i=e^{iv_i}-1$ 作局部坐标，将 $F(\theta+v)$ 展成 $z$ 的幂级数。将实盒取到足够小，截至每种坐标的次数 $\lfloor\beta N\rfloor$，在实盒上误差至多 $C e^{-c_1\beta N}$，在整个实环面多项式的上界至多 $C e^{C_1\beta N}$，均由 Cauchy 估计。取 $\beta<1$ 使 $C_1\beta<c_0/2$。卷积与多项式精确配对，内外误差均指数小。按有限 Fourier 系数展开卷积即 (7)。

选固定的 $\theta_*>0$ 充分小，取 $\theta\in[\theta_*,5\theta_*]$ 沿第一轴。此段的解析性半径下界只涉及自由几何和正谱核。取 $B_0$ 充分大，$N=\lfloor B_0 l/3\rfloor$，使 $e^{-cN}\le C a^3$。这是[前述选参](#从局部方差到别名和)中 $B_0$ 的唯一大数要求。由 (6)–(7)，在这段上有
$$
                     |G_{a,j}(\theta e_1)|\le C a^{j+\delta_1}
\tag{8}
$$
某个 $\delta_1>0$，已吸收对数幂。

## 在一根轴上解掉折回

取沿第二轴的键分量。在第一轴频率 $\theta e_1$，它的外差分只有 $12$ 面分量。其余两坐标有非零折回的项因 $b(2\pi n)=0$ 全部消失，$12$ 面上 $P_2$ 为一。$\mathcal C$ 在该方向的非零本征值为 $\sum_{m\in\mathbb Z}|b(\theta+2\pi m)|^4$。故 (8) 除掉这段上的固定正因子后给
$$
     \left|E_j(\theta/a)
           +\sum_{m\ne0}\frac{\theta^4}{(\theta+2\pi m)^4}
                        E_j(|\theta+2\pi m|/a)\right|
                                 \le C a^{j+\delta_1}.
$$
先前固定 $\theta_*$ 时使 $5\theta_*<\pi$，并使该段上非零折回权之和至多 $1/2$，两者可同时满足。于是所有其它频率都高于 $\theta/a$。对每个充分大的 $p$，可选 $a=d5^{-h}$ 使 $p a\in[\theta_*,5\theta_*]$。记 $S_j(P)=\sup_{p\ge P}|E_j(p)|$，它有限。对 $p\ge P$ 取上确界，得
$$
                  S_j(P)\le C P^{-j-\delta_1}
                                      +\tfrac12 S_j(P).
$$
吸收即得 (1)，并由 (2) 的定义得到物质流结论。

在端点真空处，沿可微质量取单侧极限。局部矩收敛给均值和磁通二点分布收敛，乘子在每个非零动量上也收敛，因为[正谱表示](spectrum.md#从法向读数取零横动量)在相应小复盘上一致有界，任一局部一致聚点由分布极限确定。所有界只依赖质量紧集，故两份单侧律均保留 (1)。最后用[端点的热均值](unique.md#两份单侧律与折点)即得 (3)。
