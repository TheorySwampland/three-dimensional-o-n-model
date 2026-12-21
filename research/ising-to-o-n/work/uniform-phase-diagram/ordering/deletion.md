# 一阶矩处的折角恰为删去无限路径的代价

沿用[返回级数矩](moment.md)与[平衡律](equilibrium.md)的记号，$1\le N<\infty$，$s=\log\beta$。定义
$$
       H_s=\mathcal D_s(\Pi_s^{\rm f}),\qquad d_s=i(\Pi_s),\qquad
       C_s=(s-\log(N/6))_+ .
$$
先在原温度取平衡律，**删去所有双向无限线**再量自由能亏损。允许留下的有限环彼此有任意相关。下文为研究证明，待复核。

## 结论

在一阶矩处，任取 $u,v\ge0$ 有
$$
 \boxed{\begin{aligned}
      \Psi(s,s,q)&=0 \qquad (0<q\le1),\\
      \lim_{\epsilon\downarrow0}
      \frac{\Psi(s,s+\epsilon u,1+\epsilon v)}{\epsilon}
                       &=u d_s+v H_s .
 \end{aligned}}                                                      \tag{1}
$$
对任意 $w>0$，
$$
 \boxed{\quad
      0\le H_s\le C_s d_s,\qquad
      H_s\ge p(s)-p(s-w)-w\,[p'(s)-d_s].
       \quad}                                                       \tag{2}
$$
因此 $H_s>0$ 等价于 $d_s>0$。在 $N\ge2$，由[无限密度公式 (2)](equilibrium.md#有限环留下的图)，这又等价于 $m_*(e^s)>0$，且 $H_s$ 连续。这里读的是在对数体积增长率上对**矩次数**的导数。每一份有限环面都有 $\mathbb E A_s=1$，不妨碍在有序点上每个 $q>1$ 的矩都按体积指数增长。

## 一阶的全部极大律及取右导

在 $q=1,\ t=s$，由[忘色公式 (4)](equilibrium.md#涂色与忘色)，目标是 $-\mathcal D_s(\mu)$，最大值为零。一份联合律 $\omega=(B,R)$ 是极大律当且仅当等概率交错后无色图为 $\Pi_s$。取全蓝，任意 $q$ 的目标仍为零。$q<1$ 的上界用 Jensen 与有限环面的一阶恒等式。

对每个一阶极大律，
$$
       k(R)\le d_s,\qquad
       a_s(\omega)=\mathcal D_s(B)\le H_s .                         \tag{3}
$$
事实上 $B^{\rm f}=\Pi_s^{\rm f}$，擦去蓝色无限线且保持红图，用[删减比较 (7)](equilibrium.md#涂色与忘色)得
$$
       a_s(\omega)\le a_s(B^{\rm f},R)
                         \le\mathcal D_s(B^{\rm f})=H_s .
$$
若 (3) 的第二个上界取等，则 $(B^{\rm f},R)$ 合并后仍为 $\Pi_s$。比较总密度，知 $i(B)=0$。若第一个上界取等也有 $i(B)=0$。这两种情形均只能是按有限、无限拆开 $\Pi_s$ 所得的同一份联合律 $\omega_s^*$，因为合并后按有限、无限保序拆分会逐样本恢复输入。由[拆分公式 (6)](equilibrium.md#涂色与忘色)，$\omega_s^*$ 确实同时达到两个上界。

在 $(s,s+\epsilon u,1+\epsilon v)$ 处，目标可写为
$$
       -\mathcal D_s(\mu)+\epsilon v a_s(\omega)
                        +\epsilon u(1+\epsilon v) k(R).
$$
下界取 $\omega_s^*$。对上界，令 $\epsilon\downarrow0$ 时取任意极大律，由[矩控制 (6)](moment.md#上极限及紧性)取局部收敛子列，$k(R)$ 也收敛。$a_s$ 沿该列有共同上界，故 $-\mathcal D_s(\mu)\to0$。由上半连续性，子列极限是一阶极大律。去掉非正项后用 $a_s$ 的上半连续性及 (3)，即得 (1)。当 $u+v>0$，上述极限必为 $\omega_s^*$，还得到 $\mathcal D_s(\mu)=o(\epsilon)$。

## 大小与连续性

对每个 $t<\log(N/6)$，由[返回级数 (1)](moment.md#变分公式)逐条估计 $A_t\le(1-6e^t/N)^{-1}$，故 $\Psi(s,t,q)\le0$。固定任意容许 $\omega$，用[矩变分式 (2)](moment.md#变分公式)令 $q\to\infty$，再令 $t\uparrow\log(N/6)$，得
$$
          a_s(\omega)\le (s-\log(N/6)) k(R).
$$
特别在 $\omega_s^*$ 得 (2) 上界。更一般地，按有限、无限拆分任意律，由[保序拆分 (5)](equilibrium.md#涂色与忘色)有
$$
       \mathcal D_s(\mu^{\rm f})\le
                  \mathcal D_s(\mu)+(s-\log(N/6))i(\mu).             \tag{4}
$$
由 $\mathcal F_{s-w}(\Pi_s^{\rm f})\le p(s-w)$ 及 $k(\Pi_s^{\rm f})=p'(s)-d_s$ 得 (2) 下界。$p$ 可微，故 $d_s>0$ 时取足够小的 $w$ 下界严格为正。

还有一个连续性传递。若 $s_j\to s$ 且 $d_{s_j}\to d_s$，每份 $\omega_{s_j}^*$ 都是一阶极大律。任一局部聚点是一阶极大律且红密度为 $d_s$，故为 $\omega_s^*$。对这批律，$\mathcal F_{s_j}(B)$ 和 $a_{s_j}$ 分别上半连续而和为收敛到 $p(s)$ 的 $p(s_j)$，极限处的和又为 $p(s)$。故二者分别收敛，$H_{s_j}\to H_s$。当 $N\ge2$，$d_s$ 的连续性由最近邻差的公式和[齐向态连续性](../../continuity/sphere.md)给出。相同子列论证说明此时 (1) 中第二行的极限在 $s$ 的紧集上及 $u,v$ 的非负有界集上一致。

## 矩的有限增长门槛

令 $q>1$，由[去色公式 (3)](moment.md#变分公式)，
$$
  \Psi(s,s,q)=0
   \quad\Longleftrightarrow\quad
  1-\frac1q\le
       \inf_{\mu:\ \mathcal D_s(\mu^{\rm f})>0}
                   \frac{\mathcal D_s(\mu)}
                        {\mathcal D_s(\mu^{\rm f})} .                \tag{5}
$$
这里零表示没有正的体积指数，不等同于有限环面矩一致有界。若对某 $\tau>0$ 有 $\mathcal D_s(\mu)\ge\tau i(\mu)$ 对所有 $\mu$ 成立，则由 (4)，$(q-1)C_s\le\tau$ 时 (5) 左侧成立。在 $N\ge3$ 的有限磁化率区，这个前提由[路径代价变分式 (1)](../../phase-diagram/variational.md)、[长度门槛 (1)](../../phase-diagram/threshold.md)和[磁化率定理](../../phase-diagram/susceptibility.md)给出。这里不从 $H_s=0$ 单独推断存在这样的 $q>1$。

## 若出现重入

设 $N\ge2$，$s_1<s_2$ 而 $m_*(e^{s_1})>0=m_*(e^{s_2})$。对每个充分接近一的 $q>1$，存在 $(s_1,s_2)$ 内非空开区间，使在其上[去色公式 (3)](moment.md#变分公式)的**每一份**极大律都满足
$$
       k(\mu)+(q-1)i(\mu)
                < p'(s)-(q-1)\frac{H_{s_1}}{4(s_2-s_1)} .          \tag{6}
$$
确实 (1) 给 $\Psi(s_1,s_1,q)-\Psi(s_2,s_2,q)\ge(q-1)H_{s_1}/2$。而 $p(s)+\Psi(s,s,q)$ 是仿射函数
$q\mathcal F_s(\mu)-(q-1)\mathcal F_s(\mu^{\rm f})$ 的上确界，故凸且在可微点每个极大律给出相同斜率 $k(\mu)+(q-1)i(\mu)$。积分得一个可微点满足严格界。再由凸函数在可微点附近的次梯度收敛及 $p'$ 连续，得所述开区间。

与[给路径长度加源](../../phase-diagram/variational.md#三严格损失与趋零的正源)相比，(6) 要求亏损来自同一份图律在删线前后的联合最优选择，同时还要抵消无限线自己的正斜率 $(q-1)i(\mu)$。尚缺排除这种总密度下降的单侧估计。
