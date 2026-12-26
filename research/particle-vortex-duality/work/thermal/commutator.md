# 带荷谱底给电流阈值的上界

**研究推导，待复核。** 设三维实时间理论有平移不变真空 $\Omega$，$U(t,\mathbf x)=e^{i(tH-\mathbf x\cdot\mathbf P)}$，联合谱在 $H\ge|\mathbf P|$，有局域守恒流 $j^\mu$ 实现内部 $U(1)$ 的局部电荷交换子。下文用[共同重构](../insertion/reconstruction.md)、[能量域](../insertion/strong.md)及[局部电荷](../insertion/charge.md)给出的性质。取流和带荷局域场的紧支光滑涂抹及其有限乘积，假定在共同光滑能量域上有温和矩阵元及局域交换关系。以这些多项式从真空生成的闭平移不变空间为准。

## 谱结论

以 $m_{j^0}$ 表所有 $j^0(f)\Omega$ 在时间方向的能量谱下确界。设 $B$ 为任一有界区域内的上述局域多项式，带非零整数荷 $q$，$B^*\Omega\ne0$。则
$$
       \boxed{\qquad
        m_{j^0}\ \le\ 2\,\inf\operatorname{supp}
              (B^*\Omega,\mathbf1_{dE}(H)B^*\Omega).
       \qquad}                                                      \tag{1}
$$
因而整个单流谱下确界 $m_j$ 至多是任一可见非零荷扇区能量下确界的两倍。**不要求底端有原子，不使用散射态或形式的外腿交叉。** 空间为二维，下文在两个空间方向上都用光锥局域性。文末另给仅有[坐标轴局域性](../insertion/axis.md)时对零横动量附近谱权的版本。

## 一个因果分布的频谱引理

对温和分布 $C(x)$ 取 Fourier 符号 $\exp(i\omega t-i\mathbf k\cdot\mathbf x)$。设
$$
       \operatorname{supp} C\subset
           \{(t,\mathbf x): |\mathbf x|\le |t|+a\},\qquad a<\infty.
$$
设存在 $b\ge0,\ d>2b,\ \mathbf p\in\mathbb R^2$，使
$$
             \widehat C=0\qquad
           \text{在 }\quad b-|\mathbf k-\mathbf p|<\omega<d .
                                                                    \tag{2}
$$
则 $\widehat C$ 在原点的一个开邻域中为零。邻域只需依赖 $b,d$。证明用一维辅助坐标将交换子转换为动量空间的波方程，以下给出所需的传播论证。

### 乘子和辅助波方程

先以半径 $\epsilon$ 的光滑近似单位在全部动量上卷积。取卷积核使对应的坐标乘子 $\eta_\epsilon(x)$ 连同各阶导数有 $C_{\epsilon,k}e^{-c_\epsilon |x|^{\alpha}}$ 的界，$\alpha>1/2$。可在每个坐标用
$$
             \prod_{n\ge1}\frac{\sin(\lambda n^{-h} x)}
                                  {\lambda n^{-h} x},
                     \quad 1<h<2,\quad\lambda=c_h\epsilon .
$$
这是独立均匀变量之和的特征函数，各变量支撑在 $[-\lambda n^{-h},\lambda n^{-h}]$，故取 $c_h$ 小即可使乘积核支撑在所需球内。实轴上至少 $c|\lambda x|^{1/h}$ 项的自变量模大于二。复数自变量距实点不超过一时，这些项的模各至多 $e^{\lambda n^{-h}}/2$，其它项至多 $e^{\lambda n^{-h}}$，调整有限个临界项即可。由 Cauchy 得导数界，$\alpha=1/h$。这也证明卷积核有光滑密度。各乘子在零处为一，给出总质量一的近似单位。

令 $z\in\mathbb R$ 是一个附加的动量坐标，置
$$
   W_\epsilon(\omega,\mathbf k,z)=
     \mathcal F_{x\to(\omega,\mathbf k)}
       \left[C(x)\eta_\epsilon(x)
                 \cos\!\left(z\sqrt{t^2-|\mathbf x|^2}\right)\right].
$$
余弦以 $t^2-|\mathbf x|^2$ 的整幂级数定义，过光锥没有分支奇点。严格地，乘子中另乘一个在 $\operatorname{supp} C$ 邻域为一的光滑截断，限在 $|\mathbf x|\le |t|+a+4$ 内，可用 $\sqrt{1+|\mathbf x|^2}-\sqrt{1+t^2}$ 作截断变量。于此域，根号内负部至多 $C_a(1+|t|)$。余弦及有限阶导数在每个紧 $z$ 区间至多为多项式乘 $e^{C\sqrt{1+|t|}}$。在根号内绝对值小于一时直接用整幂级数，其余处逐次求导即可。故乘以 $\eta_\epsilon$ 后为 Schwartz 函数，并在该空间光滑依赖 $z$。$W_\epsilon$ 是光滑函数，满足
$$
      (\partial_\omega^2-\Delta_{\mathbf k}-\partial_z^2)
             W_\epsilon=0,\qquad
       W_\epsilon|_{z=0}=\widehat{\eta_\epsilon C},\quad
              \partial_z W_\epsilon|_{z=0}=0 .                     \tag{3}
$$
截断与 $z$ 无关，波方程只用乘法恒等式。卷积后在 (2) 内任一固定正余隙的区域，充分小 $\epsilon$ 时轴上两项数据为零。由 (3) 递推，那里包括法向在内的所有阶导数都为零。

### 从一段类时线向双锥传播

若某个光滑齐次波在一段类时线上全部阶导数为零，则它在以两端为顶点的开双锥内为零。先平移并对动量坐标作实 Lorentz 变换，使线段成为 $(t,0)$，$t_1<t<t_2$。这只是波方程的坐标变换。取空间球谐分量 $u(t,r)$，空间维数记为 $N$，球面负 Laplace 本征值为 $\lambda$，则
$$
      u_{rr}=u_{tt}-\frac{N-1}{r}u_r+\frac{\lambda}{r^2}u.
$$
先将 $t_1,t_2$ 略向内缩。在 $0<r<(t_2-t_1)/2$ 设
$$
       A(r)=\int_{t_1+r}^{t_2-r}
                  \left(|u_r|^2+|u_t|^2+\frac{|u|^2}{r^2}\right)dt.
$$
求导，含 $u_{tt}$ 项按 $t$ 分部积分。与 $u_{tr}$ 的体项相消，端点通量 $2|\Re(u_r\overline{u_t})|$ 被积分区间收缩产生的负项覆盖。剩余体项至多 $C_\lambda A(r)/r$，用 $2|u_r u|/r\le |u_r|^2+|u|^2/r^2$ 即得。因轴上全部阶导数为零，$A(\delta)=O_k(\delta^k)$ 对每个 $k$ 成立。于是 $A(r)\le(r/\delta)^{C_\lambda}A(\delta)$，固定该球谐再送 $\delta\downarrow0$，得 $A(r)=0$。所有球谐完备，放回原端点即得结论。这里不从单一点的无穷阶平坦性推出解析性。

### 两条长线段

取 $b<b'<c<d'/2<d/2$。选一条垂直于 $\mathbf p$ 的空间单位方向 $\mathbf e$，$\mathbf p=0$ 时任意选择。考虑从
$$
                  (b'-K,\ \pm K\mathbf e,\ 0)
                \quad\text{到}\quad (d',0,0)
$$
的两条动量空间线段。它们是类时线段。线上 $|\mathbf k-\mathbf p|\ge|\mathbf k|$ 且 $\omega+|\mathbf k|\ge b'$，故两段在 (2) 的轴上有统一正余隙。由前两节，$W_\epsilon$ 在两个开双锥中恒零。

取小 $\delta>0$ 使 $c+\delta<d'-c$，再取 $K$ 足够大使
$$
                   K^2+(c+\delta)^2<(K+c-b')^2 .
$$
在 $\omega=c$ 的截面上，两个双锥之并包含整个 $|\mathbf k|^2+z^2\le(c+\delta)^2$ 的闭球。上锥面由第一不等式保证，下锥面只须选择使 $\pm\mathbf e\cdot\mathbf k\ge0$ 的线段。波方程的普通有限传播速度向较小 $\omega$ 传递此球内的零 Cauchy 数据，给出 $(\omega,\mathbf k,z)=(0,0,0)$ 的固定邻域上 $W_\epsilon=0$。也可直接在反向收缩球上对 $|\partial_\omega W|^2+|\nabla W|^2$ 作能量积分。取 $z=0$ 再令 $\epsilon\downarrow0$，邻域不依赖卷积尺度，证明频谱引理。

## 把引理用于局部电流

反设 (1) 不成立。取 $a_0$ 小于 $m_{j^0}/2$，使 $B^*\Omega$ 在能量 $[0,a_0]$ 中有非零谱权。再取足够小 $\epsilon_0>0$，使 $2(a_0+2\epsilon_0)<m_{j^0}$。选一枚动量球，中心 $\mathbf p$、半径 $\epsilon_0$，使这批能量中仍有非零权。以 $\Psi$ 表该联合谱投影作用于 $B^*\Omega$ 的结果，则
$$
             \langle\Omega,B\Psi\rangle=\|\Psi\|^2>0 .
$$
紧能量支撑保证 $\Psi$ 在光滑能量域内。读
$$
                    C^\mu(x)=\langle\Omega,[j^\mu(x),B]\Psi\rangle.
$$
它是温和分布，局域性给出前述允许宽度的锥支撑。令 $b=a_0+\epsilon_0$，$2b<d<m_{j^0}$。在第一项 $\langle\Omega,j^0(x)B\Psi\rangle$ 中，真空端只见单流谱，故 Fourier 支撑在 $\omega\ge m_{j^0}$。在第二项 $\langle B^*\Omega,j^0(x)\Psi\rangle$ 中，频动量为外向量 $\Psi$ 的谱点减去左向量的谱点，因而
$$
                  \omega\le a_0+\epsilon_0-|\mathbf k-\mathbf p| .
$$
这两个支撑陈述都可直接在涂抹场上使用平移谱定理。具体先以紧支光滑 $g$ 涂抹 $j^0$，读 $U(x)j^0(g)U(-x)$ 的矩阵元。两侧能量截断时用联合谱投影分成小盒，平移积分的 Fourier 测试只读两盒的差。场在两个有限能带间有界，对 Schwartz 测试先在固定紧集上一致逼近平移，再用快速尾。撤去左端的高能截断时右端能带固定，能量域估计使场作用后范数一致有界。第一项也可直接用 $j^0(\bar g)\Omega$ 的谱投影。令 $g$ 趋向点质量恢复原分布即可。于是 (2) 对 $C^0$ 成立，故 $\widehat C^0$ 在零处的开邻域中消失。

## 零动量与局部荷

取 $\rho\in C_c^\infty(\mathbb R)$，空间切口 $\chi\in C_c^\infty(\mathbb R^2)$ 在单位球中为一，$\chi_L(\mathbf x)=\chi(\mathbf x/L)$。对足够大 $L$，
$$
                  C^0(\rho\otimes\chi_L)
                     = q\,\langle\Omega,B\Psi\rangle\int\rho(t)\,dt .
                                                                    \tag{4}
$$
这里用[局部电荷交换子](../insertion/charge.md#局部电荷)在包含 $B$ 的固定有界区上，乘积用交换子的 Leibniz 律。对任意 $\rho$，空间积分由因果支撑在紧时间窗上稳定，守恒使其时间分布导数为零，故只需一枚积分一的局部荷窗来确定常数。

现在取积分一且 Fourier 支撑充分靠近零的 Schwartz 时间窗。仍有 (4) 的 $L\to\infty$ 极限。确实在交换子的锥支撑外乘上与 (3) 前相同的平滑截断，时间窗与该截断的乘积已经是时空 Schwartz 函数。送 $L\to\infty$ 在这个空间收敛，紧支时间窗也在此拓扑中逼近它。另一方面在 Fourier 空间，测试的时间频率只用零附近，空间因子是 $L^2\widehat\chi(L\mathbf k)$。在 $\widehat C^0$ 的零邻域内先减去空间零频附近的一枚固定光滑截断，剩余部分在 Schwartz 拓扑趋零，因而 (4) 左侧趋零。与 $q\|\Psi\|^2\ne0$ 矛盾，得 (1)。

## 用于二倍阈值

若在[升温联合列](background.md#热表与极限次序)上有 $R m_{\rm ax}\to\mu$，且磁场的一荷可见谱底为 $M$，则[原格下界的传递](chemical.md#磁流联合空间中的谱隙)及 (1) 给
$$
                   2\mu\ \le\ m_j\ \le\ m_{j^0}\ \le\ 2 M .        \tag{5}
$$
末步可用单个带荷磁场涂抹的谱下确界，也可用任意磁多项式逼近同扇区谱底。若已有[磁谱底等号](../mass/README.md#怎样排除重归一后的消失)，则 $m_j=m_{j^0}=2\mu$。另一充分条件是联合空间由磁场的正时间记录生成，此时[磁中性去真空谱底](../mass/limit.md#不借用粒子极点的谱底)给 $m_j\ge2M$，所以即使未识别 $\mu$ 也有 $m_j=m_{j^0}=2M$。这说的是谱支撑下端，没有给出阈值处的谱原子。

若仅有坐标轴局域性，即交换子支在 $|\mathbf x|_\infty\le |t|+a$，则对任一坐标 $i$ 可用 $t^2-x_i^2$ 作余弦的根号内变量，未用的动量坐标作参数。波方程只在 $(\omega,k_i,z)$ 上作，截断仍用最大范数锥的光滑扩大。两条线段改用该轴正负方向，(2) 中可将右侧所用下边界放宽为 $a_0+\epsilon_0+|p_i|-|k_i|$。故只要底部谱权可在某一坐标动量任意小的区域检出，同样得到相应的上界。完全光锥局域性下的 (1) 不需要这一附加条件。
