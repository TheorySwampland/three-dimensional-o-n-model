# 全删环境、两根轴的能量差与一条标记路

在三维最近邻球面模型固定有序点，$2\le N<\infty$。取原纯态 $\nu$ 的磁化沿 $X$。按[全删模型](state.md)取联合律 $\mathbb P(d\mathcal R)Q_1(d\sigma\mid\mathcal R)$，红图 $\mathcal R$ 是全部双向无限线，余下的 $N$ 维自旋写作 $\sigma$。联合期望记 $\mathbb E$。给定红图时 $Q_1$ 关于整个 $O(N)$ 不变，取一可数稠密子群后用连续性即可共用满测集。以下为研究证明，待复核。

## 两种读法

取非负非零光滑紧支实测试 $f,g$，下标 $b$ 表示边中点除以 $R$ 后取值。令 $X,Y$ 为正交单位轴，分量用上标表示。定义
$$
 \begin{aligned}
 U_R&=R^{-2}\sum_b f_b(k_b(\mathcal R)-d/3),\\
 B_{ij}&=\beta R^{-2}\sum_{b=xy} f_b
                 (\sigma_x^i\sigma_y^i-\sigma_x^j\sigma_y^j),\\
 Z_R&=R^{-5/2}\sum_x g(x/R)\sigma_x^Y .
 \end{aligned}
$$
$i,j$ 是正交单位轴，$k_b$ 计格边副本。原自旋 $S$ 上相同的磁窗记作 $\Phi_R$，$B_{ij}$ 换成原自旋后再按原均值中心化记作 $B_{ij}^0$。取 $j\perp X$，允许 $j=Y$。则对实数 $t$ 和 $F(v)=1,v^2$ 都有
$$
 \boxed{\quad
 \mathbb E\,[e^{\mathrm i t(U_R+B_{Xj})} F(Z_R)]
       =\nu[e^{\mathrm i t B^0_{Xj}} F(\Phi_R)]+O_t(R^{-1}).
       \quad}                                                        \tag{1}
$$
这给出一份热读数与一份纯环境读数的和。关于第二项单独有
$$
                        \sup_R\mathbb E B_{Xj}^2<\infty.               \tag{2}
$$
只需 $R\ge1$。在 $N=2$ 不能把这两根轴同时投影为原纯态的两根横轴。

为证 (1)，先在正场有限图揭示全部开链，红图包含场腿。按[揭示公式](filtration.md#一有限图的整个揭示过程)，余下自旋用随机维数、零场的规格。令 $\delta_b=t f_b/R^2$。在原图把第 $X$ 轴边强改成 $\beta e^{\mathrm i\delta_b}$，第 $j$ 轴改成 $\beta e^{-\mathrm i\delta_b}$。每条开链都只用 $X$，故分拆后红色贡献为 $e^{\mathrm i\sum_b\delta_b k_b(\mathcal R)}$，余图自旋上另有同样的两份边强改动。插入 $Y$ 磁窗平方时，两个标签只能互连，故等式仍成立。先固定 $R$，再取体极限及撤场，由[条件律的辨认](filtration.md#二辨认撤场后的条件律)传递。此时红图每键均值 $d/3$，也等于原图的单键能量差。两侧自旋作用增量均可换成其线性项，余项一致为 $O_t(R^{-1})$，而两磁窗同律且二阶矩有界。由此得 (1)。

去掉红色因子并只在余图上作两次微分，图侧是对每个有限环独立上色，各以概率 $1/N$ 给 $+1,-1$，余色给零。故
$$
     \mathbb E B_{Xj}^2
        =\frac2N\,\mathbb E\sum_{L\ {\rm 有限环}} l_f(L)^2+O(R^{-1}),
         \qquad l_f(L)=R^{-2}\sum_{b\in L} f_b .                     \tag{3}
$$
误差是同一条边强的二阶导数项。这个公式也可在固定 $R$ 下直接从特征函数求导，有限支撑上的副本数有全部矩。[有限环平方和 (4)](../ordering/segment.md#图的恒等式)给出 (2)。

## 第二轴正好是磁窗轴时

用 $G=(-D\Delta)^{-1}$，$C=m^2G/(2d)$，与[二阶长波](quadratic.md)相同。则
$$
 \boxed{\quad
      \lim_R\mathbb E[B_{XY} Z_R^2]
              =-\frac{m^2}{2d}\int f(Gg)^2 =:-c(f,g)<0 .
       \quad}                                                        \tag{4}
$$
在 $N\ge3$ 时用第三轴替代 $X$，由全删自旋的旋转不变性及[投影分布](state.md#定理)，可以用原纯态两根横轴的能量差计算，由[独立分解 (3)](quadratic.md#陈述)即得。以下只用一根原横轴，另给出标记路在每个有限 $N\ge2$ 的一致可积性。

在原模型作 $Y$ 两标签展开，起止点 $x,y$ 的附加权为 $R^{-5} g(x/R)g(y/R)$，用原配分作分母。记正测度为 $\mathcal W_R$，总质量 $\nu\Phi_R^2$，两标签间的路为 $\gamma$。取体极限再撤场；固定起止点的路可按[步数尾](../arm/visit.md#结论)截断。于是
$$
 \begin{aligned}
            \mathcal W_R[l_f(\gamma)]&=-\mathbb E[B_{XY} Z_R^2],\\
            \mathcal W_R[l_f(\gamma)>v]&\le C v^{-3/2}\quad(v\ge1).
 \end{aligned}                                                       \tag{5}
$$
这里按所走的每份格边计，不取净流。第一式由余图两轴改动的导数，普通环的导数因均匀上色为零，标记路给负号。更精确地，不求导时余图的配分比插入 $Z_R^2$ 给
$$
  \mathcal W_R\!\left[e^{-\mathrm i t l_f(\gamma)}
         \prod_{L\ {\rm 有限环}}\left(1-\frac2N+\frac2N\cos(t l_f(L))\right)
                        \right]
          =\mathbb E[e^{\mathrm i t B_{XY}}Z_R^2]+O(t^2/R)
                    \qquad(|t|\le1).                                \tag{6}
$$
可先在有限图上计算，极限中只需辨认接触支撑的有限环。插入磁窗的两标签路固定后，背景是[删路后升维的图](../ordering/ray.md#有限段两端的来源)，对固定路其权相对原背景按访问表作有界重权，故[局部开闭识别](../ordering/finite.md)仍适用。也可在正场有限图的等式中直接对左侧实部作下文估计后再取极限。固定 $R$ 时所有涉及的局部副本矩有界，这从有限图把所读边的耦合乘固定常数即可得到。

用 (2)、[磁窗全部矩](../../continuity/transverse.md)和 Hölder，
$\mathbb E[|B_{XY}|^{3/2}Z_R^2]\le C$。因余图所有环因子都实且模至多一，用 (6) 实部得
$$
        \mathcal W_R[1-|\cos(t l_f(\gamma))|]\le C |t|^{3/2}.
$$
对 $0\le t\le 1/v$ 取平均，因 $s^{-1}\int_0^s(1-|\cos u|)\,du$ 在 $s\ge1$ 上有严格正下界，得到 (5)。

最后由[端点替换 (1)](../ordering/transfer.md#端点替换)和[全路径极限](../ordering/wiener.md#定理)，在时间和路径一起缩放下，$\mathcal W_R$ 的标记路边缘趋于
$$
          \frac{m^2}{2d}\int dx\,g(x)\int_0^\infty
                           \mathbb E_x[g(B_s)\,\delta_{B|_{[0,s]}}]\,ds .
$$
确实按起点平移后先取 $s\le T$ 的连续截断；在有界时间上两端权和截断后的占用读数为一致有界 Lipschitz 测试，格起点求和用 Riemann 和，晚步余量按[访问尾](../ordering/infinite.md#缩小起点窗)和[标记路长尾](../arm/visit.md#结论)控制。常数为 $2d\alpha^2$。对 $l_f(\gamma)$ 先截断，再用 (5) 去截断；布朗极限中对另一个时刻积分，按 Markov 性得 $c(f,g)$。这就给出 (4)。
