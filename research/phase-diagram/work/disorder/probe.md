# 局部齐向源下横向二点的平方误差

研究推导，待复核。有限铁磁球面图，$N\ge3$，度和边强有上界。固定非空有限点集 $A$，只在该集沿 $X$ 轴加齐场 $t$，$0<t\le1$。$Y$ 为正交轴。记
$$
 \begin{aligned}
       K_{ij}&=\langle Y_iY_j\rangle_0,\qquad
       k_i=\sum_{j\in A}K_{ij},\qquad m_i(t)=\langle X_i\rangle_t,\\
       T_{ij}(t)&=\langle Y_iY_j\rangle_t,\qquad
       C_{ij}(t)=\operatorname{Cov}_t(X_i,X_j),\\
       B_{ij}(t)&=T_{ij}(t)+C_{ij}(t),\qquad D_{ij}(t)=T_{ij}(t)-C_{ij}(t).
 \end{aligned}
$$
这里 $T$ 是横向二点。对任意固定有限支撑的场，以下各式也可在无场偶周期局部极限上使用，逐项解释见末节。

## 结论

设 $S\ge1$ 满足 $k_i\le S$ 对 $i\in A$ 成立，且
$$
          \sum_i k_i^{16/5}\le C_0 |A| S^{16/5}.
$$
置 $M=t S$，$\delta=S M^{6/5}$。有非负数 $b_i,E_{ij}$，$i,j\in A$，使
$$
 \boxed{\begin{aligned}
      m_i(t)&\le M,\qquad \sum_{j\in A} T_{ij}(t)\le S,\\
      T_{ij}(t)&\ge c K_{ij}-b_i,\qquad
                    \sum_{i\in A} b_i\le C|A| M^2\delta,\\
      T_{ij}(t)^2&\le C K_{ij}^2+ E_{ij},\qquad
                    \sum_{i,j\in A} E_{ij}\le C|A| S M^2\delta .
 \end{aligned}}                                                       \tag{1}
$$
常数只依赖 $C_0,N$、度和边强上界。未假设 $T(t)\le K$。$\delta$ 小时，第三行的误差比只用单点 $M^2$ 乘磁化率小一个因子。

## 混合二阶导数的平方根

写 $z=X+\mathrm iY$。给定独立两组源 $p_i z_i+q_i\bar z_i$，以 $Z(p,q)$ 记配分。$p_i=q_i=t\mathbf1_{i\in A}/2$ 时，对应两个二阶对数导数为
$$
     \partial_{p_i}\partial_{q_j}\log Z=B_{ij},\qquad
          -\partial_{p_i}\partial_{p_l}\log Z=D_{il}.
$$
由[同号源的齐次稳定逼近](../anisotropy/harmonic.md#改变场强的两个界)，可以在实稳定多项式上使用 Rayleigh 比较。具体地在[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中置 $q_j=1/y_j$，乘足够高次 $\prod y_j^{n_j}$，所得为 $(p,y)$ 的实稳定多项式。对严格正的 $p,q$，在这些变量上记 $H_{ab}$ 为二阶对数导数取负号。则
$$
  H_{ab}\ge0,\qquad
    |\partial_c H_{ab}|\le2\sqrt{H_{ab}H_{ac}H_{bc}} .
$$
这是[实稳定三阶界 (4)](stable.md#实稳定多项式的两个局部界)，直接对 $1+s\partial_c$ 变换后的 Rayleigh 二次式取判别式。取 $a=p_i,b=y_j,c=p_l$ 得三个 $H$ 分别为
$q_j^2 B_{ij},D_{il},q_j^2 B_{lj}$，这里 $B,D$ 暂按源导数来定义。在严格正点取逼近极限并约去 $q_j^2$，再由连续性允许零源。故在所给实场上逐项有
$$
    B_{ij},D_{ij}\ge0,\qquad
    |\partial_{p_l} B_{ij}|\le2\sqrt{B_{ij} D_{il} B_{lj}}.           \tag{2}
$$

令 $d_i(t)=\sum_{l\in A}D_{il}(t)$。由共同旋转 $m_i=t\sum_{l\in A}T_{il}$，因此
$$
    -t\partial_t(m_i/t)=d_i\ge0,\qquad
     0\le m_i\le t k_i,\quad
     \sum_{l\in A} B_{il}\le2 k_i.                                   \tag{3}
$$
另一方面同号两腿矩非负，故 $D_{ij}\le m_i m_j$。

总荷平衡使 $B_{ij}(cp,c^{-1}q)=B_{ij}(p,q)$，所以在共同场处 $\partial_t B_{ij}=\sum_{l\in A}\partial_{p_l}B_{ij}$。用 (2) 对 $l$ 求和及 Cauchy，任取 $i,j\in A$ 得
$$
  |\sqrt{B_{ij}(t)}-\sqrt{2 K_{ij}}|
           \le\sqrt{2S}\int_0^t \sqrt{d_i(s)}\,ds = e_i .            \tag{4}
$$
可先把平方根内的 $B$ 加任意正数再送零。注意这里对 $D$ 只用到一行的亏损。

## 总误差

由[当前场上的平均 (2)](average.md#有限图的微分式)和 (3)，
$$
    \sum_{i\in A}d_i(s)
     = \sum_{i\in A}[m_i(s)-s m_i'(s)]/s
     \le C s^{-2}\sum_i m_i(s)^{16/5}
     \le C |A| S(s S)^{6/5}.                                       \tag{5}
$$
因而由 (4) 的积分 Cauchy，
$$
       \sum_{i\in A} e_i^2 \le C |A| M^2\delta .
$$
$2T=B+D$，故 $T_{ij}\ge K_{ij}/2-e_i^2$，同时
$T_{ij}\le C(K_{ij}+e_i^2+D_{ij})$。后者给
$$
          T_{ij}^2\le C K_{ij}^2+C(e_i^2 T_{ij}+D_{ij}^2),
$$
只需分 $T_{ij}$ 是否超过足够大常数倍的 $K_{ij}$。由 (3) 的行和及 $D_{ij}^2\le M^2 D_{ij}$，再用 (5)，得到 (1)。

## 固定支撑的无限图

取三维无磁化的唯一平移不变零场态，指数乘有限处所给的场后归一。固定 $A$ 后，全部局部读数及其有限支撑的导数都能由偶周期盒取极限，特别 (2) 至 (4) 仍成立。对 (5) 另作处理，以免用到周期零模的额外估计。

给定 $X,Y$ 平面的全部正交补坐标。零场条件角模型是半径表给出的圆周铁磁的自由极限，由[给定正交补的方向律](../../../ising-to-o-n/work/embedding/charge-axis.md#给定正交补的方向律)。这里无磁化的唯一平移不变态是平移遍历的。给定后加场仅为固定有限处重加权，故也是条件圆周自由盒中加同一场所得的极限。先在每张表的有限圆周自由盒上使用[反向前缀微分](average.md#微分后的路径传播)。左端只含 $A$ 内有限个读数，有极限。右端所用全部谐波均值随盒不减，由 Ginibre，故可用单调收敛。用真实场下的条件角均值和全方差公式，按[在当前场强下平均](average.md#在当前场强下平均)去条件。给定其余半径时单点半径不小于 $1/2$ 的概率仍有统一正下界，由球面的局部 Gibbs 更新。所有非负和可用 Tonelli。最后的全模型同号腿上界由固定标签的周期极限传递。这样得到 (5)，右侧只需全格的 $\sum k_i^{16/5}$，不要求同一量的有限周期和有界。
