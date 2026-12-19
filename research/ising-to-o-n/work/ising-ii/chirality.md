# 任意外角的中性差与双向无穷路

三维最近邻 XY，取 $m_*=0$，$\pi$ 是[平移不变的零场态](../continuity/state.md)，$\eta$ 为任意 Gibbs 态。对边 $e=ij$ 写 $C_e=\cos(\theta_i-\theta_j)$。对有限支撑的耦合乘数 $t_f\ge0$（即除有限多条边外均为一）记
$$
 Z_\lambda(t)=\lambda\left(\exp\left\{\sum_f\beta(t_f-1)C_f\right\}\right),
 \qquad \lambda_t=\frac{\lambda\exp\{\sum_f\beta(t_f-1)C_f\}}{Z_\lambda(t)} .
$$

**结论。** 下式定义一族非负有限测度 $M_e$ 在全格非负整数边重数 $n$ 上的全部有限维生成函数，
$$
 \boxed{\quad
 \int\prod_f t_f^{n_f}\,dM_e
   = Z_\pi(t) Z_\eta(t)
       [\pi_t(C_e)-\eta_t(C_e)] .
 \quad}                                                               \tag{1}
$$
其总量是 $D_e=\pi(C_e)-\eta(C_e)$。$M_e$ 几乎处处，$n$ 的正边集上从 $i,j$ 出发存在两条顶点不交的无限自避路。因此将 $e$ 作为一条额外标记边加入后，正边集有一条穿过该标记边的双向无穷自避路。

若 $\eta\ne\pi$，就至少有一条最近邻边的这种测度非零。这用[有限降耦和方格恢复](../continuity/state.md#平移不变-gibbs-态)，只须共同的最近邻余弦值，最终由 $\pi$ 的 Gibbs 极端性去掉全局旋转及反射平均，亦见[任意边界的径向输运](../lee/phase/exterior.md#用自由闭迹作为参考)。这里的图带两端奇度，并非平稳真空图。没有在一般 $\eta$ 下排除所述无穷路。

## 双角展开

先取有限内部 $V$ 和固定外部 $B$，保留接触内部的边。外部角在第一份全为零，第二份为任意 $\tau$。两份内部角分别作 $\alpha-\delta,\alpha+\delta$ 代换，令 $\alpha_b=\delta_b=\tau_b/2$。这是双角上的满射群同态。写
$$
 I_{n,e}=\int\sin(\alpha_i-\alpha_j)
                 \prod_{f}\cos^{n_f}(\nabla_f\alpha)\,d\alpha_V,
 \qquad w_n=\prod_f(2J_f)^{n_f}/n_f! .
$$
用[任意边相位的平方展开](annulus/twist.md#任意角度与全对齐比较)，(1) 的有限图左侧可取
$$
                M_e(n)=\frac{2 w_n I_{n,e}^2}{Z_+ Z_\tau},              \tag{2}
$$
其中分母为改动前的两配分函数。事实上余弦差变为两个正弦的积乘二，指数逐边幂展开给 (2)，改变耦合只多出 $\prod t_f^{n_f}$。任意更高的有限乘数仍绝对可和。翻转每一点的方向可见，内部顶点中只有 $i,j$ 必须有奇度，其余均偶。

## 去掉一个顶点的检验

看 $n$ 的正边支撑，不加标记边。若从 $\{i,j\}$ 到 $B$ 无两条顶点不交的路，则有至多一个顶点 $v$ 的割，允许 $v$ 是源或端点。可将每个顶点拆为容量一的入出两端，每条正边给双向无限容量连接，再用整数最大流最小割。删去 $v$ 后，对所有不含边界的分量同时做反射
$$
                         \alpha_x\mapsto 2\alpha_v-\alpha_x .
$$
空割时可取反射轴为零。各余弦因子都不变，包括接到 $v$ 的边。标记正弦变号，因为两个标记点都在这些分量中，或者一个就是 $v$ 而另一个在这些分量中。故 $I_{n,e}=0$。这一步允许分量内有圈，也不需要给定 $n$ 后的带符号角积分非负。

在大盒给定第二份外角按 $\eta$ 取样，取 (2) 的平均。将第一份正边界送到无限体积，第二份用 DLR，得 (1) 的右端。更具体地，展开 (1) 的乘积后是两个独立期望之积的差，分母完全约去，一份收敛，另一份在有限盒已是所需值。任意固定有限边集上的重数有统一指数矩，因为 $t_f\ge1$ 时 (1) 的有限图上界为
$$
              2\exp\{2\beta\sum_f(t_f-1)\}.
$$
故有有限维弱极限，且由生成函数确定，给出全格测度。两条不相交的路达到任何固定大盒外的事件只依赖有限边集，遂在极限也有全质量。可数相交后用有限分枝选取相容的自避前缀，即得结论。

例如，取任意 $k$ 个两两边不交的有限割 $S_1,\ldots,S_k$，每个割都将 $i,j$ 同时与无穷远隔开。令 $t$ 在 $S_a$ 上等于 $r_a\in[0,1]$，其余均为一，则
$$
 0\le Z_\pi(t)Z_\eta(t)[\pi_t(C_e)-\eta_t(C_e)]
       \le D_e\prod_{a=1}^k r_a^2.
$$
因为两条不交路各自至少要使用每个割的一条边。若把 $r_a$ 全取在 $[1,\infty)$，最后的不等号反向。另对任意非负有限支撑边长 $l_f$，用 $d_l(x,\infty)$ 表示从 $x$ 到无穷远的任意自避路总长的下确界，有
$$
 \sum_f l_f\int n_f\,dM_e
   \ge D_e\big(d_l(i,\infty)+d_l(j,\infty)\big).
$$
左端每个边矩可在 (1) 对 $t_f$ 求导读出。特别地，不必在有限体积的实际外角下作带符号开路的概率归一化。

## 边相位的导数

固定有限图上各边方向，记 $Z(A)$ 为加入边角 $A$ 的配分，固定外点均取零角。使 $A$ 编入原外角 $\tau$，即原内部各边 $A_e=0$，边界项按外角的有向差赋值。定义实单位向量
$$
 v_n(A)=\sqrt{w_n}\,\int\prod_f
         \cos^{n_f}(\nabla_f\alpha+A_f/2)\,d\alpha_V
             \big/\sqrt{Z(A)Z(0)} .
$$
对 $A,B$ 用双角代换，
$$
 \langle v(A),v(B)\rangle=
 \frac{Z((A+B)/2)Z((A-B)/2)}{Z(0)\sqrt{Z(A)Z(B)}} .
$$
故对任意边方向向量 $a,b$，
$$
 4\langle \partial_a v(A),\partial_b v(A)\rangle
       =\big[\nabla^2\log Z(A)-\nabla^2\log Z(0)\big]\,(a,b).                       \tag{3}
$$
为取导数，只需指数级数的一、二阶重数矩可和。等式也说明该 Hessian 差半正定。若把 $v$ 的归一化分母暂不微分，所得导数记作 $v'_e$，则
$$
 4\|v'_e\|^2=J_e\sum_n(1+n_e)M_e(n).
$$
这是把 $n_e+1$ 次方中的一次余弦换为正弦，重编号后用 (2)。另一方面 $v'_e=\partial_e v+\tfrac12(\partial_e\log Z(A))v$。由 (3) 读出
$$
 \int n_e\,dM_e
  =\frac{J_e}{2}\big[\langle\cos(2\nabla_e\theta)\rangle_+
                      -\langle\cos(2\nabla_e\theta)\rangle_\tau\big].
                                                                         \tag{4}
$$
在这里消掉了端角背景中的流均值平方，不能直接用该背景的流方差代替二次谐波。式 (4) 也可将 (1) 对 $t_e$ 求导得到，因此可原样传到无限体积。

## 一个只含正边权的算子判据

仍在有限图，固定一个内点 $i$。在所有边重数的计数测度上取 $\ell^2$，记 $d_j(n)=\sum_{f\ni j}n_f$。对于 $f=jk$ 定义矩阵元非负的算子
$$
 (A_{jk}g)(n)=
    \frac{\sqrt{2J_f n_f}}{1+d_j(n)}\,g(n-\mathbf1_f),
$$
在 $n_f=0$ 时取零。它不使用边界角。$\|A_{jk}\|\le\sqrt{J_f/2}$，由 $\sqrt a/(1+a)\le1/2$ 可见。对 $j\ne i$，沿所有从 $j$ 首次到达 $B$ 而此前不经过 $i$ 的最近邻行走求和，允许重访节点，
$$
 \mathcal A^{(i)}_{jB}=
       \sum_{j=x_0,\ldots,x_m\in B}
                   A_{x_0x_1}\cdots A_{x_{m-1}x_m}.                    \tag{5}
$$
固定有限图时按算子范数绝对收敛。事实上在任何一条给定行走的矩阵元中，每次从节点 $v$ 出发贡献至多 $\sqrt{2J_{\max}}/\sqrt{1+d_v}$。从前向后读时 $d_v$ 每经过一次出发至少减少一。故有 $k_v$ 次出发的节点共给分母至少 $\sqrt{k_v!}$。整个乘积是带权移位，范数由相同上界控制。固定图上阶乘足以超过行走数的指数增长。

对任意外角有
$$
 \boxed{\quad
 0\le\langle C_{ij}\rangle_+-\langle C_{ij}\rangle_\tau
       \le 2m_i^+\,\|\mathcal A^{(i)}_{jB}\|^2,
 \qquad m_i^+=\langle\cos\theta_i\rangle_+ .\quad}                    \tag{6}
$$
证明时在 (2) 中把 $e$ 换成 $ij$，允许这两个点不相邻，令
$$
 u_j(n)=\sqrt{2w_n/(Z_+Z_\tau)}\, I_{n,ij}.
$$
有 $u_i=0$。任意内点 $j\ne i$ 满足精确递推
$$
                         u_j=\sum_{k\sim j}A_{jk}u_k .
$$
事实上 $f(\alpha_j)=\sin(\alpha_i-\alpha_j)$ 满足 $-f''=f$。将一次导数移到边角余弦积，用
$$
 f'(\alpha_j)\partial_{\alpha_j}\cos(\alpha_j-\alpha_k)
       =\sin(\alpha_i-\alpha_k)-f(\alpha_j)\cos(\alpha_j-\alpha_k)
$$
即给 $[1+d_j(n)]I_{n,ij}=\sum_{k\sim j} n_{jk} I_{n-\mathbf1_{jk},ik}$。

对边界点 $b$，有
$$
 |u_b(n)|\le g(n):=
 \sqrt{2w_n/(Z_+ Z_\tau)}
 \left|\int e^{\mathrm i\alpha_i}\prod_f\cos^{n_f}(\nabla_f\alpha)
                        \,d\alpha_V\right|,
 \qquad \|g\|^2=2m_i^+ .
$$
后式用双角的第一份插入 $e^{\mathrm i(\alpha_i-\delta_i)}$。每个矩阵元非负，逐次递推后 $|u_j|\le\mathcal A^{(i)}_{jB}g$。递推在每个固定 $n$ 上自动终止，因为每步减少总次数。最后 $\|u_j\|^2$ 正是 (6) 的差，即得结论。

因而若在一列穷竭上对每条固定近邻边有
$$
 m_i^+\,\|\mathcal A^{(i)}_{jB}\|^2\longrightarrow0 ,
$$
则任意 Gibbs 态都等于 $\pi$。这项条件只含无偏移的磁化和无角矩阵。与[径向输运判据](../lee/phase/exterior.md#全对齐的路径律)不同，它把外角的影响全部压进同一个边界向量的范数，不含任意角下的路径配分比。不过转移乘积的范数取在所有重数上，还未取得临界时所需的增长估计。也可把 (5) 的输入限制在与内点 $i$ 奇度、其余内点偶度相容的子空间，因 $g$ 在其外为零。
