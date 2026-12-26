# 每条磁腿用同一个正窗

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的两份[聚点或聚点混合](../average.md#核的共同控制) $P,Q$。单位可用盒单位或[体窗方差单位](../normalization.md)。可有接触项，不假设两份的任何指数。给定 $n\ge2$，固定一张实磁分量表，也可用一张平衡复荷表。$S_P,S_Q$ 记分离磁矩。

固定任意 $\sigma,\lambda>0$，以 $t\in\mathbb R$、$u\in\mathbb S^2$ 为参数，取
$$
                 f_{t,u}(x)=
          \exp\big(-\sigma(\log |x|-t)^2+\lambda u\cdot x/|x|\big),
                       \qquad f_{t,u}(0)=0 .
$$
所有窗都是一个正 Schwartz 窗的转动和伸缩，形状固定，$f_{-t,u}=f_{t,u}\circ I$，$Ix=x/|x|^2$。按所选表记普通联合矩
$$
                 C_P(t,u)=\mathbb E_P\prod_{i=1}^n
                                      \Phi^{c_i}(f_{t_i,u_i}).
$$
只在 $\sum_i t_i=0$ 上取参数。若在其中一个任意小的相对开片，甚至任意正测度集上有
$$
                       \boxed{\qquad C_P(t,u)=C_Q(-t,u),\qquad}    \tag{1}
$$
则在全部非零互异点上
$$
            S_P(X)=S_Q(X)=S_P(\mathcal J_n X),\qquad
                 \mathcal J_n X=\Big(\prod_i|x_i|\Big)^{2/n}IX .   \tag{2}
$$
若均无接触，反向也成立。可把全部 $t_i$ 限在零附近，所有方向限在同一个任意小的角帽，因而只需几乎相同的正窗。与[半径乘积的薄层投影](shell.md)相比，不再限制实际格点位置，没有格距相关的薄层。

## 去掉相对半径的光滑化

沿用[全阶磁矩测度](../../os/field.md#对称联合矩与增长)，记该张表的完整测度为 $\mu_P$。它在任一点为零的集合上没有质量。这由配对上盖中每一条二点测度在单个位置的局部边缘绝对连续得到。令
$$
          \ell_i=\log|x_i|,\quad \omega_i=x_i/|x_i|,\quad
          a=n^{-1}\sum\ell_i,\quad v_i=\ell_i-a.
$$
取 $e^{-\sigma\sum_i\ell_i^2}\,d\mu_P(X)$ 在 $(v,\omega)$ 下的像 $\eta_P$。这是有限测度并有任意实指数矩，因为每个径向高斯乘任意固定幂仍是 Schwartz 窗。对零和 $t$，
$$
       e^{\sigma\|t\|^2} C_P(t,u)
              =\int \exp\left(2\sigma t\cdot v+
                             \lambda\sum_i u_i\cdot\omega_i\right)
                                              \,d\eta_P(v,\omega).
$$
两边的参数函数都在实参数域解析，故 (1) 延到全部参数。

对每个固定 $t$，把两边之差在 $v$ 上带相应的指数权积分，记所得角测度之差为 $\tau$。它满足 $\int e^{\lambda\sum u_i\cdot\omega_i}d\tau(\omega)=0$ 对所有 $u$ 成立。再按 $d\overline\tau(u)$ 积分，展开指数即得
$$
             \sum_{\alpha\in\mathbb N^{3n}}
                 \frac{\lambda^{|\alpha|}}{\alpha!}
                       \left|\int \omega^\alpha d\tau(\omega)\right|^2=0.
$$
多项式在紧球面乘积上稠密，故 $\tau=0$。再对每个连续角测试，在 $\sum t_i=0$ 的空间作 Laplace 唯一性，可直接延到纯虚参数后用 Fourier 唯一性。得到
$$
                  \eta_P(dv,d\omega)=\eta_Q(-dv,d\omega).           \tag{3}
$$
式 (3) 是**推前测度**的恒等式。这里没有把格点极限测度强行限制到某个半径积等值面。

## 将剩余的伸缩平均移出反演

在 $X=(e^{v_i}\omega_i)_i$ 互异的区域上，碰撞对角不参与 (3)，因为共同乘 $e^a$ 保留互异。按 $d^3x_i=e^{3\ell_i}d\ell_i\,d\omega_i$ 换元，略去两侧相同的常数和 $e^{-\sigma\sum v_i^2}$，得到
$$
             \widetilde S_P(X)=\widetilde S_Q(IX),
                    \qquad \prod_i |x_i|=1 ,
$$
其中
$$
             \widetilde S_P(X)=
                     \int_{\mathbb R}e^{-n\sigma a^2+3na}
                                               S_P(e^a X)\,da .      \tag{4}
$$
此式最初几乎处处成立。$\widetilde S$ 在整个分离域欧氏不变、实解析。具体地，按 $e^a$ 换元并重设盒单位仍为同类聚点，在任意分离紧片有共同复解析邻域及共同上界。恢复原单位的每腿因子至多 $C e^{C|a|}$，因为其平方为常数倍的 $e^{-3a}$ 乘半径 $e^a$ 的盒二点质量，小盒用单位盒上界，大盒由共同的远距 $C/|x|$ 界控制。体窗单位与盒单位的比较由紧性和两种探针在每份聚点上的正方差得到。故高斯积分保留共同解析邻域，密度等号也逐点成立。

由[固定半径的动极点](unit.md)得
$$
         \widetilde S_P(X)=\widetilde S_Q(X)
                          =\widetilde S_P(\mathcal J_n X)
$$
于全部非零互异点。对每张 $X$ 用 $e^b X$ 代入，$\mathcal J_n$ 与共同倍率交换。若 $H(a)$ 是 (2) 中任意两项在 $e^a X$ 上的差，就有
$$
                 \int e^{-n\sigma(a-b)^2+3n(a-b)}H(a)\,da=0
                                     \qquad (b\in\mathbb R).
$$
提出仅依赖 $b$ 的因子，再对 $e^{-n\sigma a^2+3na}H(a)\,da$ 用一次 Laplace 唯一性，即得 (2)。

若无接触，完整磁矩由分离核积分给出。$\mathcal J_n$ 在对数半径坐标中是正交映射 $\ell\mapsto 2a-\ell$ 并保持 $\sum\ell_i$，故保持 $d^{3n}X$。同时它将 $\sum_i(\ell_i-t_i)^2$ 换成 $\sum_i(\ell_i+t_i)^2$，方向不变。这就给出反向。

## 原格的同一窗检验

对每个格距 $b$ 用[体窗方差单位](../normalization.md)，记正负各半的复荷联合矩为 $C_b$。每个 $n=2m\ge4$ 任取一个在 $t\mapsto-t$ 下对称的正体积小紧片，其中 $\sum t_i=0$。在其上均匀取参数，若
$$
          \lim_{\delta\downarrow0}\ \liminf_{b,c\downarrow0}
           \Pr_{t,u}\{C_b(t,u)+\delta\ge C_c(-t,u)\}
                                                   >\tfrac12 ,       \tag{5}
$$
则全格距至 $n$ 阶磁矩收敛，极限共形，$1/2<\Delta<3/4$。在无界多个偶数阶有 (5) 当且仅当取得[非高斯共形全极限及任意正归一化的非零弱子列分类](../transfer.md)。

确实，对任意两份聚点，闭半线和有界逆 Fatou 先给 (5) 中不含 $\delta$ 的两份极限比较，再互换聚点和 $t,-t$ 即得两向概率都超过一半。因此 (1) 在正测度集成立。由 (2)，每份聚点都有相同的分离 $n$ 点。将磁腿按异号两两分为互远的点对，由[跨组配对](../../os/cluster.md)得到各对二点的乘积。让各对长度同时为 $r$，取非负 $m$ 次根，得所有聚点有相同的分离二点。已知有[无接触的非高斯聚点](../../non-gaussianity/recurrence/strict.md)，方差单位遂使所有聚点均无接触。此后接[全列的固定阶及全阶结论](bare.md#固定阶及全列)即可。反向由 (1) 及格点联合矩收敛得到，固定 $\delta>0$ 的概率趋一。

若只用同一条严格复返子列的同一格距，(5) 等价于该份场至 $n$ 阶共形，见[一枚动根](radius.md)。若用二进前缀的有号平均，(1) 可直接接[平均双倍阶](mixture.md)，或在 $1221$ 表上用作[两项普通四点检验](filter.md)的第一项。这些格点比较均仍待证明。
