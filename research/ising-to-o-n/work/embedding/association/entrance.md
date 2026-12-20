# 有序分支的入口律与对数代价

在[正向连续性](continuous.md)和[有限簇增长](growth.md)的设定中固定根 $o$，$m=\nu_o(1)>0$。以下只用最大态读数 $F(t)=r_xM_x(t)$ 和事件
$$
                  A=\{F>0\}.
$$
所有 $\nu_j,\check\nu_j$ 下振幅均非退化。故 $A$ 是第一色有序的事件，与固定的 $x$ 无关，有限个非退化坐标改变不影响它。这是因为正边界磁化在连通图上同时为零或同时正，而有限正的相互作用改变按局部密度重加权一一对应两种 Gibbs 规格的态。置
$$
  G_Y(o,j;t)=u_o u_j T_{oj}(t),\qquad
  v_j=2G_Y(o,j;t)\frac{d\nu_j}{d\nu_o}(t).
$$

## 同一份入口测度

令 $t(s)$ 是从 $\check\nu_o/m$ 出发的[单调连续路径](trajectory.md)，并取
$$
           \zeta=\inf\{s\ge0:F(t(s))>0\}.
$$
空集下取 $\infty$。另取从 $\nu_o/m$ 出发的[有限簇增长](growth.md)，振幅列为 $t^{(n)}$，终点为 $t^{(\infty)}$。两者无需在同一概率空间。则有正测度等式
$$
 \boxed{\qquad
   \rho_o
   :=m\,\mathbb E\big[e^{-\zeta}\mathbf1_{\{\zeta<\infty\}}
                       \delta_{t(\zeta)}\big]
    =m\,\mathbb E\big[\mathbf1_A(t^{(0)})\delta_{t^{(\infty)}}\big]
    \ \le\ \check\nu_o .
 \qquad}                                                             \tag{1}
$$
总质量为 $\nu_o(A)$。特别地，在 $\nu_o(A)>0$ 时，限制到此分支后，可取一条起点律为 $\rho_o/\nu_o(A)$ 的单调连续路径，保持同一个坐标速度场 $v$，其指数停止律为 $\nu_o|_A/\nu_o(A)$。此路径在零时刻第一色唯一，在**所有正时刻**第一色有序、第二色唯一，且 $F$ 从零绝对连续地长起。

### 两次求和

取任意连续可微柱测试 $B$。因为 $H(s)=F(t(s))$ 非降、连续且 $H(0)=0$，在 $\zeta<\infty$ 时 $H(\zeta)=0$，$s>\zeta$ 时 $H(s)>0$。对 $e^{-s}B(t(s))$ 从 $\zeta$ 积分到无穷，使用路径速度和指数停止律，得到
$$
        \rho_o(B)=\nu_o(\mathbf1_A B)
           -2\sum_j \nu_j\big[\mathbf1_A G_Y(o,j;t)\,\partial_{t_j}B\big].
                                                                         \tag{2}
$$
和只有有限项。以 $e^{-\zeta}$ 对有限入口的路径加权归一，再从 $\zeta$ 平移时间原点，直接得到所述分支路径及其指数停止律。第二色唯一性在任意正时刻成立，见[起点的失磁](trajectory.md#第二色必须在零时刻丧失磁化)。

另一方面，在增长链所有有限步 $A$ 不变。对任一固定簇 $C$，可在[逐簇散度](growth.md#逐簇散度)的两边乘以 $A$ 的指示函数。确实，对该簇内部坐标全部固定为 $1/2$ 后计算 $A$，就得到同一个事件且只读 $C$ 外。由等式对外部连续柱测试成立，即可按有限测度逼近乘入这个指示函数。因而每步对 $B$ 的期望改变量乘以起点的 $\mathbf1_A$ 后，按全部簇相加给出 (2) 的导数和。可先取递增 $B$ 按 Tonelli 求和，再把一般光滑柱测试写成两个递增测试之差。终点对连续柱函数有逐点收敛，故 (1) 成立。

总质量只需取 $B=1$。例如令 $A_Y$ 表示第二色有序，则
$$
     \rho_o(A_Y)=m\Pr\{\zeta=0,\ t(0)\in A_Y\}.
$$
因为所有严格正时刻第二色都唯一。这是对两种不同路径起终点事件的比较，不要求两个有序事件必同时发生。

## 正幂趋零与逃逸

任取 $p>0$。由[绝对连续的链式公式](continuous.md#没有正向余项)沿路径对 $H^p$ 求导，再按指数时间积分，有
$$
      \boxed{\qquad
       \nu_o(F^p)=
           2p\sum_j\nu_j\big[
                 \mathbf1_A G_Y(o,j;t)\, F^p\partial_{t_j}\log F
                          \big].
       \qquad}                                                       \tag{3}
$$
在 $A^c$ 上整个被积式定义为零。即使 $0<p<1$ 也可先用
$(H+\epsilon)^p-\epsilon^p$，再按单调收敛处理导数。将 (3) 右侧的测度记作 $\chi_p$，保留 $t$ 和 $j$。则
$$
      \lim_{p\downarrow0}\chi_p(dt,\mathbb Z^3)=\rho_o(dt)
                       \quad\text{弱收敛},\qquad
      \lim_{p\downarrow0}\chi_p\{j\in D\}=0
                       \quad\text{对每个有限 }D .                    \tag{4}
$$
首式可直接对 $e^{-s} B(t(s))H(s)^p$ 分部积分，把导数落在 $H(s)^p$ 上的贡献留在一侧，余下两项送极限即得 (2)。测试一还控制了总质量。

后一式只须注意，对每个 $j$，
$$
                 0\le\partial_{t_j}\log F\le C_\beta/t_j
                               \qquad\text{于 }A .
$$
有限正边界图中对每条关联边用[单边对数导数](crossing.md#第一色在固定边上的相对响应)上界 $1/J$，而 $\partial_{t_j}J=J/(2t_j)$，再加 $j=x$ 时 $r_x$ 的对数导数。送正边界到无穷即得此式。又 $\nu_j(1/t_j)<\infty$。事实上由[单轴奇读数的旋转](palm.md#奇读数的旋转)，$t_j$ 在 $\nu_j$ 归一后的分布是把均匀圆周下的 $\cos^2\theta$ 分布乘 $2\cos^2\theta$。因为对任意多项式 $B$，$L(X_j B(t_j))$ 只保留角频率一，余弦一次项的系数恰为 $\int 2\cos^2\theta B(\cos^2\theta)\,d\theta/(2\pi)$。因此 $\nu_j(1/t_j)=2\nu_j(1)$，每个固定项总质量是 $O_j(p)$。

## 一个精确的发散判据

当 $\nu_o(A)>0$ 时，(3) 的无幂版本必须发散，
$$
        \sum_j\nu_j\big[
                   \mathbf1_A G_Y(o,j;t)\,\partial_{t_j}\log F
                     \big]=\infty .
$$
这在入口路径上还有逐路径形式。在有限 $\zeta$ 的样本中，每个 $b>\zeta$ 均满足
$$
           \int_\zeta^b
                  \sum_j v_j(t(s))\partial_{t_j}\log F(t(s))\,ds
                          =\infty .
$$
因为从任意 $\zeta<a<b$ 开始积分等于 $\log(H(b)/H(a))$，而 $H(a)\to0$。故完整磁化的链式公式无余项，并不意味着取对数后速度仍在起点可积。若能独立证明上述期望级数有限，或证明分支路径上有正概率在某个入口右邻域可积，就能排除这个有序分支。
