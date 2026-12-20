# 沿外场方向增加秩一耦合的最大值原理

取有限铁磁图上的 $O(N)$ 单位球面自旋，$N\ge4$。选正交两轴，记 $X_i,Y_i$ 为投影。固定非负向量 $b$，$B=\sum_i b_i$。在原指数上增加
$$
         r\sum_i b_i X_i+\frac{\lambda}2\left|\sum_i b_i s_i\right|^2,
                  \qquad r,\lambda\ge0.                              \tag{1}
$$
第二项即每条边 $ij$ 增加 $\lambda b_i b_j$，对角线只给常数。一律用 (1) 下的期望，写
$$
 m_i=\langle X_i\rangle,\qquad
 H_{ij}=\operatorname{Cov}(X_i,X_j),\qquad
 K_{ij}=\langle Y_i Y_j\rangle,\qquad m_b=\sum_i b_i m_i .
$$
由[协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)、条件横向符号和整体旋转，
$$
               |H_{ij}|\le K_{ij},\qquad m_i=r\sum_k b_kK_{ik}.       \tag{2}
$$

## 定量结论

取任一包含 $\operatorname{supp}b$ 的点集 $S$。若对某个 $0\le\delta\le1$，有
$$
 H_{ij}(r,0)\ge-\delta K_{ij}(r,0)
       \qquad(i,j\in S,\ r\ge0),
$$
则对同一批点对、每个 $r\ge0$ 和 $\lambda>0$，
$$
 \boxed{\qquad
 H_{ij}(r,\lambda)\ge
 \left[-\delta+c_N\delta\,
           \frac{\lambda}{r^2+\lambda+B^2\lambda^2}\right]
        K_{ij}(r,\lambda),\qquad
 c_N=\frac{N-2}{2(N+2)} .
 \qquad}                                                              \tag{3}
$$
在 $\delta=0$ 时，只要该点对在增边后的图上由正强度路径相连，$H_{ij}(r,\lambda)>0$。所以这种增边保持沿**整条给定射线**的正关联。取 $\delta=1$ 时，(3) 无条件成立。整个结论同时允许旧图不连通。

将 $r b$ 改写为到同一球面顶点的星形耦合，$H_{ij}$ 就是以此点为公共端点的两键协方差，见[条件星根](spoke.md#星根的条件化)。一个逆向读法是，若有负比值 $H_{ij}/K_{ij}$，可先尽量减掉现存的 $\lambda b_i b_j$。原图的负比值绝对上确界至少要达到 (3) 给出的下界，允许换测量点对和 $r$。若 $b$ 支撑内已缺边，这一减法不能直接使用。

## 热方程

允许外场方向换成向量 $x\in\mathbb R^N$，即指数第一项改为 $x\cdot\sum b_i s_i$。配分 $Z(x,\lambda)$ 连同额外有限实向量场一起满足
$$
                     \partial_\lambda Z=\tfrac12\Delta_x Z .
$$
令 $C_{ij}$ 为 $s_i,s_j$ 的协方差矩阵，$M_i$ 为向量均值。对 $\log Z$ 的方程在 $i,j$ 的额外向量场各求一次导数，再置额外场为零，
$$
 (\partial_\lambda-\tfrac12\Delta_x-\nabla_x\log Z\cdot\nabla_x) C_{ij}
                    = (\nabla_x M_i)(\nabla_x M_j)^{\mathsf T}.
$$
这里 $\nabla_x M$ 的列标为求导坐标。置 $r=|x|>0$，$e=x/r$，由旋转对称，
$$
 C_{ij}=H_{ij}ee^{\mathsf T}+K_{ij}(I-ee^{\mathsf T}),\qquad
 M_i=m_i e .
$$
用 $\Delta_x(ee^{\mathsf T})=2(I-Nee^{\mathsf T})/r^2$，省去固定点对下标，撇号指 $\partial_r$，得到
$$
 \begin{aligned}
 \mathcal L&=\tfrac12\partial_r^2+
      \left(\frac{N-1}{2r}+m_b\right)\partial_r,\\
 (\partial_\lambda-\mathcal L)H
      &=\frac{N-1}{r^2}(K-H)+m_i'm_j',\\
 (\partial_\lambda-\mathcal L)K
      &=\frac{H-K}{r^2}+m_i m_j/r^2 .                                 \tag{4}
 \end{aligned}
$$
在 $K>0$ 时令 $F=H/K$，则
$$
 \left(\partial_\lambda-\mathcal L-\frac{K'}K\partial_r\right)F
 =\frac{(N-1+F)(1-F)}{r^2}
       +\frac{m_i'm_j'-F m_i m_j/r^2}{K}.                             \tag{5}
$$
注意 $m_b+K'/K=\langle Y_i Y_j\sum b_k X_k\rangle/K$，其绝对值至多 $B$，因为给定除 $Y$ 符号外的投影后 $Y_iY_j$ 的条件均值非负。另一方面，在相同 $r,\lambda$ 取所有允许点对的最小比值 $F\le0$，则由 (2)，
$$
                  F m_i/r\le m_i'=\sum_k b_k H_{ik}\le m_i/r .
$$
故 $m_i'm_j'\ge Fm_i m_j/r^2$。此处用到了所有场点均在 $S$。这就是 (5) 的负最小值会被抬升的原因。

## 不除以横向核的证明

记 $D=r^2+\lambda+B^2\lambda^2$，$\phi=-\delta+c_N\delta\lambda/D$。在 $r>0$ 上有 $-1\le\phi\le0$，
$$
 \partial_\lambda\phi\le c_N\delta/D,\quad
 |\phi'|\le 2c_N\delta r\lambda/D^2,\quad
 \phi''\ge-2c_N\delta\lambda/D^2 .
$$
从 $2Br\lambda\le D$ 及前述条件均值界得到
$$
 K(\partial_\lambda-\mathcal L)\phi-\phi'K'
      \le c_N\delta(N+2)K/D
      \le\frac{N-2}{2r^2}K .                                         \tag{6}
$$
$K=0$ 时 $K'=0$，仍然成立。对 $U=H-\phi K$，(4) 给
$$
 (\partial_\lambda-\mathcal L)U
 =\frac{N-1+\phi}{r^2}\big[(1-\phi)K-U\big]+m_i'm_j'-\phi m_i m_j/r^2
            -K(\partial_\lambda-\mathcal L)\phi+\phi' K'.               \tag{7}
$$

令 $w=\epsilon e^{C\lambda}(1+r^2)$，取 $C>N+2B+B^2+1$。在任意有界时间段内考察有限个 $U+w$ 第一次取零。起点均严格正。因 $|H|,K\le1$，大 $r$ 无问题。$r=0$ 时由旋转不变性 $H=K\ge0$，故在该边界甚至在原点角落都有 $\liminf (U+w)\ge\epsilon$，用到了 $\phi\le0$。第一次取零只可能在 $r>0,\lambda>0$ 处。

在此时所有点对都有 $H\ge\phi K-w$。于是
$$
 \phi m_i/r-Bw\le m_i'\le m_i/r\le B,\qquad
 m_i'm_j'\ge\phi m_i m_j/r^2-B^2w .
$$
最后一式只在两导数异号时需要使用下界。由 (6)–(7) 及所选点对的 $U=-w$，
$$
 (\partial_\lambda-\mathcal L)(U+w)\ge
                    -B^2w+(\partial_\lambda-\mathcal L)w>0 .
$$
这与首次取零处的微分符号矛盾。令 $\epsilon\downarrow0$ 即证 (3)。若 $\delta=0$ 而正时间 $H=0,K>0$，则 (4) 的第一条演化式直接给严格矛盾。由球面矩展开，正强度路径给 $K>0$。

## 一类允许多层增边的图

上式可按如下顺序应用。先取互不相交的任意零场铁磁图，每个图指定至多两个场点，权为对应的 $b_i>0$。选取若干底图组成一组，组内任意两场点间加 $\lambda b_i b_j$，各组的 $\lambda\ge0$ 自选。再将若干组并成更大组，在大组内照样增边，重复有限次。最后放场 $r b$。则任意两个场点的 $H_{ij}$ 都非负。于是增添公共顶点来代表这些场时，任意两条这样的星边正关联。

只需验证单个底图的两个场点 $i,j$。在无场时把其余点积掉，$s_i,s_j$ 相对于球面乘积的密度是 $F(s_i\cdot s_j)$，且 $F$ 在 $[-1,1]$ 上有绝对一致收敛的非负幂级数。逐项展开铁磁键，在其余点用球面偶矩配对即可，闭迹给 $N$，同端开迹给一，跨端开迹给 $s_i\cdot s_j$。归一化常数严格正。

以 $P_l$ 记 $N$ 维球上 $P_l(1)=1$ 的带状球谐。核 $x\cdot y$ 的非负整数次幂是张量幂 Gram 核，所以其各次球谐系数非负，见[球谐展开](../embedding/association/path.md)。各阶系数之和由 $x=y$ 给出。因此 $F=\sum_l a_l P_l$，$a_l\ge0,\ \sum a_l<\infty$。若两个源强分别为 $u,v\ge0$，额外配分为
$$
           \sum_{l\ge0} a_l q_l(u)q_l(v),\qquad
 q_l(u)=\int_{S^{N-1}} e^{u e\cdot x} P_l(e\cdot x)\,d\omega(x).
$$
这是带状球谐的再生公式。用 $\nu=N/2-1$，由带状球谐的 Rodrigues 公式分部积分 $l$ 次，
$$
 q_l(u)=\Gamma(\nu+1)(2/u)^\nu I_{\nu+l}(u) .
$$
也可直接展开指数并用球面偶矩。相邻比 $q_{l+1}/q_l$ 是 $N+2l$ 维单位球面上加场 $u$ 后的第一坐标均值，因为 $I_{\nu+l+1}/I_{\nu+l}$ 正是该维配分的对数导数，由幂级数即可核对。所以它严格递增，其导数是正方差。于是 $q_l'(u)/q_l(u)$ 随 $l$ 不减。对 $u,v>0$，两个源强的对数配分混合偏导等于在权 $a_l q_l(u)q_l(v)$ 下两组对数导数的协方差，故非负。各阶求导可由球面有界积分和 $|P_l|\le1$ 支配。零强度由连续性得到。底图间独立，故逐层应用 (3) 即可。

该闭包没有证明一般图上的正关联。尤其[远处星边的判据](spoke.md)中，星根去掉后，同场的格点中有很多互不相邻的点，不能把正的秩一矩阵直接从最近邻耦合中扣除。
