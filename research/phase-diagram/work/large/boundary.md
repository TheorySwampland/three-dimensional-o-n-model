# 任意边界的临界大分量极限

研究推导，待复核。记 $b=\beta/N$，$G_0=U(0)$，$U$ 为三维正格点 Laplace 算子的无质量格林核。固定 $b$ 所在的正紧区间。允许 $Q_R$ 外任意确定性自旋，个别出盒键亦可删除。尖括号表示此盒内期望。以下常数与外自旋、$R,N$ 无关。

## 结论

令 $\omega=R^{-1}+N^{-1/3}+|b-G_0|$。则
$$
 \boxed{\begin{aligned}
    \sup_{i\in Q_{R/2}}|\langle s_i\rangle|^2
       &\le C(R^{-1}+N^{-1/3}+(b-G_0)_+),\\
    \sup_{i,j\in Q_{R/2}}
     |\langle s_i\cdot s_j\rangle-U(i-j)/G_0|
       &\le C\omega .
 \end{aligned}}                                                      \tag{1}
$$
再取固定有限窗 $F\subset Q_{R/2}$，$N\ge |F|$。用 Gram 阵 $[U(i-j)/G_0]_{i,j\in F}$ 的任一实现，作全体同时的 Haar 正交旋转，所得律记作 $\nu_{N,F}$。在自旋乘积的欧氏距离下，
$$
              W_2(\operatorname{Law}(s_F),\nu_{N,F})
                      \le C_F\sqrt\omega.                            \tag{2}
$$
也可取任意无限体积 Gibbs 态，去掉 $R^{-1}$。由[阈值窗口](scale.md)，在 $\beta_*$、$\beta_c$ 以及有序集的每个边界点，任意两个 Gibbs 态的有限窗 $W_2$ 距离至多 $C_F N^{-1/6}$，点积均值之差至多 $C N^{-1/3}$。这是对任意边界的联合极限，度量没有把单点距离放大 $\sqrt N$，并未给出固定 $N$ 的唯一性。

## 小盒中的方差

先看 $Q_r$，$1\ll r\le cN^{1/3}$，$c$ 选为足够小的绝对常数。写 $m=|Q_r|$，$C_{ij}=s_i\cdot s_j$，$H_i$ 为紧邻 $i$ 的盒外自旋之和，只计保留的边。取含全部 $H_i$ 的固定 $d$ 维空间，$d\le C r^2$，另可添一个任意指定方向。取此空间的正交单位基，$M_i$ 为 $s_i$ 在基下的坐标列，逐点排成阵 $M$。增广 Gram 阵
$$
                     K=\begin{pmatrix} I_d&M^{\mathsf T}\\ M&C\end{pmatrix}
$$
在 $K>0$ 上关于 $M$ 和 $C$ 非对角独立条目的密度正比于
$$
         (\det K)^{(N-m-d-1)/2}
         \exp\left\{\beta\left(\sum_{ij\ {\rm edge}} C_{ij}
                                     +\sum_i H_i\cdot M_i\right)\right\}. \tag{3}
$$
这里用同一基写 $H_i$。将正交的 $d$ 个向量先放入，按[球面投影的望远镜计算](../../../ising-to-o-n/work/dimer-hit/cubic/saddle.md#约束鞍点)逐个加入其余向量即得。

对仿射方向 $L$，负对数密度的 Hessian 取值 $\frac{N-m-d-1}2\|K^{-1/2}LK^{-1/2}\|_{\rm HS}^2$。而
$$
    |u^{\mathsf T}Lv|^2\le
       (u^{\mathsf T}Ku)(v^{\mathsf T}Kv)\|K^{-1/2}LK^{-1/2}\|_{\rm HS}^2 .
$$
对 (3) 用 Brascamp–Lieb 方差不等式（凸域内可先在光滑凸紧子域上用 Neumann 形式，再取穷竭），分别取坐标向量或前 $d$ 维的任意单位向量。因此
$$
 \operatorname{Var}(C_{ij})\le C/N,\qquad
 \sup_{|v|=1}\operatorname{Var}(v\cdot s_i)\le C/N .                \tag{4}
$$
第二式允许依方向重新选基，尤其不要求 $v$ 和边界平行。维数限制只在这里使用。

## 平均方程

写
$$
 h_i=\langle s_i\rangle,\quad g_{ij}=\langle C_{ij}\rangle,\quad
 W=g-hh^{\mathsf T},\quad
 e_i=s_i\cdot\left(\sum_{k\sim i,\ k\in Q_r}s_k+H_i\right).
$$
这里及以下 $h$ 按行排列为 $m\times N$ 的阵。$W$ 正定，因为全支撑下系数不全为零的线性组合不为常向量。令
$$
 B=\operatorname{diag}(1-N^{-1}+b\langle e_i\rangle)-b A .
$$
球面切向分部给出
$$
 \begin{aligned}
 (Bh)_i &= bH_i-b\operatorname{Cov}(e_i,s_i),\\
 (Bg)_{ij} &= (1-N^{-1})\delta_{ij}
            +bH_i\cdot h_j-b\operatorname{Cov}(e_i,C_{ij}).
 \end{aligned}
$$
第二式在 $i=j$ 时亦由 $C_{ii}=1$ 直接验证。因 (4)，$\operatorname{Var}(e_i)\le C/N$，向任意单位方向投影后用 Cauchy 即得
$$
             |(Bh)_i-bH_i|\le C/N,\qquad
             BW=I+E,\qquad \sup_{ij}|E_{ij}|\le C/N .              \tag{5}
$$
特别向量误差的范数没有增加维数因子。取 $c$ 小使 $\|E\|_{\rm op}\le Cm/N<1/2$，$BW$ 相似于 $W^{1/2}BW^{1/2}$，故 $B$ 正定。

## 吸收对角误差

令 $T=B^{-1}$，$\Delta=\max_i|T_{ii}-W_{ii}|$。由 $W_{ii}=1-|h_i|^2$，[比较式 (1)](gram.md#工具) 给
$$
        \sup_i\sum_j T_{ij}
         \le C\{r^2+m(\Delta+(b-G_0)_+)\}.
$$
而 $W-T=TE$，$T$ 逐项非负，故
$$
      \Delta\le \sup_{ij}|W_{ij}-T_{ij}|
      \le (C/N)\{r^2+m(\Delta+(b-G_0)_+)\}.
$$
再减小 $c$ 吸收，右端可改为 $C(r^2/N+(b-G_0)_+)$。以下只需 $b$ 充分接近 $G_0$ 或 $b\le G_0$，其余情况结论平凡。

将 (5) 和此处的对角误差代入[内估计 (4)、(5)](gram.md#带误差的向量解)，$\eta=C/N$，$\delta=\Delta$。因 $r^3\le C N$，$r^2/N+(r/N)^{2/3}\le C/r$。在 $Q_{r/4}$ 有
$$
             |h_i|^2\le C(r^{-1}+(b-G_0)_+),\qquad
             |g_{ij}-U(i-j)/G_0|\le C(r^{-1}+|b-G_0|).             \tag{6}
$$

## 回到任意大盒

对 $i,j\in Q_{R/2}$ 取 $r=\lfloor\min(R/3,cN^{1/3})\rfloor$，有界小半径由平凡界处理。若 $|i-j|_\infty\le r/4$，以 $i$ 为心条件于半径 $r$ 盒外，用 (6)。否则同时条件于两点周围半径 $\lfloor r/16\rfloor$ 的两个盒的并之外。两盒条件独立，条件均值的乘积和 $U(i-j)$ 均为 $O(\omega)$。这就证明 (1)。

对固定窗只需处理可放进小盒中心 $Q_{r/4}$ 的情形。给定此盒外，取 (3) 中的空间，记投影为 $\Pi$。由 (4)、(6)，
$$
 \max_{i\in F}\langle|\Pi s_i|^2\rangle\le C(\omega+d/N)\le C\omega,\qquad
 \left\langle\|[C_{ij}]_F-[U(i-j)/G_0]_F\|_{\rm HS}^2\right\rangle
                  \le C_F(\omega^2+1/N).
$$
将 $[C_{ij}]_F$ 换成投影到正交补后的 Gram 阵 $S$，右端可改成 $C_F\omega$，因为投影范数至多一。给定 $S$ 和窗中 $\Pi s_i$，余下各向量可用该正交补内的均匀标架乘 $S^{1/2}$ 表示，由保持边界场的旋转不变性即知。记 $S_0=[U(i-j)/G_0]_F$，其最小特征值至少为 $1/(12G_0)$，由 Fourier 公式得到。因此
$$
     \|S^{1/2}-S_0^{1/2}\|_{\rm HS}
           \le \sqrt{12G_0}\|S-S_0\|_{\rm HS},
$$
在两边分别用 $S,S_0$ 的本征基展开即可。把 $S^{1/2}$ 换成 $S_0^{1/2}$ 的均方代价至多 $C_F\omega$。

最后将全空间的均匀 $|F|$ 标架 $V$ 投影到正交补再取极分解，得到后者的均匀标架 $V'$。有
$$
 \mathbb E\|V-V'\|_{\rm HS}^2
  =2\mathbb E\operatorname{tr}\big[I-(I-V^{\mathsf T}\Pi V)^{1/2}\big]
  \le 2 |F|d/N .
$$
这一步乘 $S_0^{1/2}$ 后代价仍为 $O_F(\omega)$。三步合并证明条件律的 (2)，其目标律不依赖于外部，故混合后同样成立。由 DLR，全部结论也适用于任意 Gibbs 态。
