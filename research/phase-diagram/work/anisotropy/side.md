# 独立集上用真实点度的线性延拓

**研究推导，待复核。** 任意有限无向铁磁指数图，零场，$N\ge3$。令 $S$ 为任意独立集，$D$ 是余下的点，允许 $D$ 内有边。把高温展开中的边重数记作 $n_e$，联合概率正比于 $\mathbb E_0\prod C_e^{n_e}\prod J_e^{n_e}/n_e!$，其中 $C_{ij}=s_i\cdot s_j$。记
$$
       k_i=\tfrac12\sum_{e\ni i}n_e,\qquad
       \alpha=N/2,\quad \gamma=\alpha-1,\quad c_{ij}=J_{ij}/2,\quad
       g_{ij}=\langle C_{ij}\rangle .
$$
$k_i$ 是整数。本文先抽其中 $i\in S$ 的一份表，记为 $k$。

## 一个完全正矩阵

有一个有限正测度空间上的非负函数表 $\ell_i$ 和整数表 $k$，满足以下公式。为避免对零表作归一，联合测度记作 $\eta$，其在当前一节中不一定是概率。$\pi$ 是原高温表 $k$ 的概率律。

* 在 $S$ 内，逐样本同时有
  $$
               \ell_i=\frac{\sum_{j\in D} c_{ij}\ell_j}
                                      {\alpha+k_i}.                 \tag{1}
  $$
* 对任意点对有
  $$
      \boxed{\qquad
        \int \ell_i\ell_j\,d\eta
            =g_{ij}
              -\mathbf1_{\{i=j\in S\}}\mathbb E_\pi
                                           \frac{\gamma}{\gamma+k_i}.
             \qquad}                                               \tag{2}
  $$
  特别右侧矩阵属于完全正锥。只要 $D$ 非空，任选 $o\in D$，则 $\ell_o^2 d\eta$ 下的 $k$ 边缘正好是 $\pi$。这也是任意其它 $o\in D$ 的边缘，不需要二部图。
* 若以 $\pi_k^{ij}$ 表示 $\langle C_{ij}\rangle$ 在高温展开中按 $S$ 上**连同外腿**的半度 $k$ 分组的贡献，$i\ne j$，置 $d_a=\mathbf1_{a=i}+\mathbf1_{a=j}$（$a\in S$），则
  $$
              \int \ell_i\ell_j\mathbf1_{\{k=b\}}\,d\eta
                           =\pi_{b+d}^{ij}.                         \tag{3}
  $$
  在 $i=j\in S$ 时则等于 $(b_i+1)\pi_{b+e_i}/(\alpha+b_i)$。负下标读零。

这里的计数没有加独立的 Poisson 入边。与[一阶删边](../inequality/thin.md)相比，(1) 利用了独立集上每条真边同时带出一个半径因子。只取半正定序时，(2) 也有按真实自旋条件化的证明。

## 先积掉独立集

对每个 $i\in S$ 写 $H_i=\sum_{j\in D}c_{ij}s_j$。在原配分中把独立集积分掉，每点给出
$$
        \int e^{2H_i\cdot s_i}d\omega(s_i)
           =\sum_{k_i\ge0}\frac{|H_i|^{2k_i}}
                                  {k_i!(\alpha)_{k_i}} .
$$
在 $D$ 上用原来的内部边权，再乘这些指定次项并归一，记为 $\mu_k$。对 $k$ 求和时的权正是 $\pi$，可逐点给 $H_i$ 乘形式变量比较。插入一枚向量腿 $s_i$ 时，原第 $2k_i+1$ 次边项积分后给出的正是上式第 $k_i$ 项再乘 $H_i/(\alpha+k_i)$，由求导可知，故包括外腿后半度为 $k_i+1$。插入不同点的一枚腿时可同时使用这个公式。于是只需把 $D$ 上的 $\mu_k(C_{jl})$ 写成非负函数的 Gram 阵，保持同一个 $k$ 即可。延拓后的对角元为
$$
       \sum_k\pi_k\mu_k\frac{|H_i|^2}{(\alpha+k_i)^2}
          =\sum_b\pi_{b+e_i}\frac{b_i+1}{\alpha+b_i}
          =\mathbb E_\pi\frac{k_i}{\gamma+k_i},
$$
代回就是 (2) 及两个同点读数。带零权的 $k$ 不用定义条件概率。

### 非负 Gram 阵

先取 $N=3,4,6$ 中的任一个，数域按[各阶行列式](../inequality/frame.md)。在 $D$ 上除了每个 $H_i$ 的指定次幂，先把 $D$ 内部边换成有限个 $1+C_e$ 因子。这里可以是多重边。用一张非负数组 $v_{\lambda j}$ 同时包含两类线性组合，一类为 $c_{ij}$ 各用 $k_i$ 次，另一类为 $e_j+e_l$ 对应每条内部边 $jl$ 各用一次，忽略固定的 $2^{-1}$。令 $T$ 为这一列簇的总数。给 $j\in D$ 放入 $a_j$ 行，取 $T$ 列矩阵 $Y$，第 $\lambda$ 列在点 $j$ 行上的元为独立的 $\mathbb F$ 高斯，模方均值 $v_{\lambda j}$。用
$$
      H_Y(p)=[t_1\cdots t_T]\det\big(
         D_p+Y\operatorname{diag}(t)Y^*\big),
$$
$D_p$ 按每点的 $a_j$ 行重复。则对 $r\ge0$ 有
$$
 \begin{aligned}
 &\mathbb E_0\left[\prod_{\lambda=1}^T
             \left|\sum_{j\in D}v_{\lambda j}s_j\right|^2
                   \frac{z(p)^r\bar z(q)^r}{(r!)^2}\right]\\
 &\hspace{15mm}=2^{-r}
       \sum_{\sum a_j=T+r}\frac{\mathbb E H_Y(p)H_Y(q)}
                                   {\prod_{j\in D}a_j!(\alpha)_{a_j}},
                  \qquad z_j=(s_j^1+\mathrm i s_j^2)/\sqrt2 .
 \end{aligned}                                                       \tag{4}
$$
这是[关联矩阵公式 (1)](../inequality/incidence.md#每条边给一列)将每列的两点指示换成任意非负列。给第 $\lambda$ 列一个独立标准实 $N$ 维高斯，按 $\sqrt{t_\lambda}v_{\lambda j}$ 加到第 $j$ 点的场，积分后取全部 $t_\lambda$ 的一次项即可。行列式部分就是[完全正协方差公式 (2)](../inequality/frame.md#完全正协方差的多项式)。两侧从高斯向量得到的 $2^{-T}$ 相消。

$r=1$ 时 $H_Y$ 线性且系数非负。由旋转平均，对应的矩阵是 $D$ 上点积二点的正倍数。普通 $D$ 内指数边可用 $1+C_e$ 的非负展开。所有向量可以先按其总和作归一，所需总测度即 $\sum_{j,l\in D}\mu_k C_{jl}\le |D|^2$。有限维完全正锥闭，故极限也可取这一形式。乘 $\pi_k$ 后合并就是所需的 $\eta$。$D$ 为空时图无边，(2) 右侧为零，可直接取零测度。

一般 $N\ge3$ 先保留三根轴并固定其它坐标。每个平方因子成为一个非负常数加上保留轴中非负线性组合的模方，内部指数边仍是正键，投影半径只需吸收进各列和内部键。点积二点在去条件前等于前三轴的点积期望乘 $N/3$，因为 $\mu_k$ 仍有共同旋转对称。故对每份条件图用三分量论证，再作正混合即可。只需识别有限维 Gram 阵，无须选择逐参数依赖的具体分解。比如以有限维完全正锥的对偶测试来推断属于此锥。

## 同号荷上的逆 Wishart 表示

再以 $N=3,4,6$ 对应的数域，考虑 (4) 的一般 $r\ge1$。对 $D$ 内指数边作刚才的正混合。对每个 $k$，在 $D$ 上先取未归一化的两份行列式表示，记 $\mathcal M(p)=\sum_{j\in D} p_j M_j$，$M_j\succeq0$。令 $d\lambda_{r,k}$ 表示选定 $k$ 后用原配分归一、包含该项系数及 (4) 的常数的测度，使
$$
      \int\det\mathcal M(p)\det\mathcal M(q)\,d\lambda_{r,k}
                =\frac{\pi_k\mu_k[z(p)^r\bar z(q)^r]}
                            {(r!)^2} .
$$
可取 $\sum_{D}M_j=I_r$，故测度质量有共同上界乘 $\pi_k$。给每个 $i\in S$ 另取独立的 $(r+k_i+2\gamma)\times r$ 标准 $\mathbb F$ 高斯阵 $G_i$。$2\gamma=1,2,4$ 恰是整数。取
$$
     D_i=\sum_{j\in D} c_{ij} M_j,\qquad
                  M_i=D_i^{1/2}(G_i^*G_i)^{-1}D_i^{1/2}.
$$
若 $p_i q_i=0$ 对所有 $i\in S$ 成立，记 $M(p)=\sum_{\rm 全图}p_i M_i$，则
$$
   \boxed{\quad
      \frac{\langle z(p)^r\bar z(q)^r\rangle}{(r!)^2}
        =\sum_k\int\mathbb E_G\det M(p)\det M(q)\,d\lambda_{r,k}.
          \quad}                                                     \tag{5}
$$
这里两个表在 $D$ 上完全任意。只在 $S$ 上要求支撑不交。

证明时在 $i\in S$ 取 $l$ 枚同号腿。由于同号零向量内积为零，
$$
   \int z_i^l e^{2H_i\cdot s_i}d\omega(s_i)
      =\sum_{k_i\ge0}\frac{|H_i|^{2k_i}}{k_i!(\alpha)_{k_i}}\,
                                               \frac{z(H_i)^l}{(\alpha+k_i)_l},
$$
$z(H_i)=\sum_{j\in D}c_{ij}z_j$。在行列式中，对固定其余正定部分 $L$，$\det(L+t M_i)$ 的 $t^l$ 系数在积分 $G_i$ 后，恰好等于 $\det(L+tD_i)$ 相应系数的 $1/(\alpha+k_i)_l$。事实上把 $D_i^{1/2}L^{-1}D_i^{1/2}$ 对角化后，每个 $l$ 阶主子式对应 $(G_i^*G_i)^{-1}$ 的同阶主子式。其行列式期望等于
$$
        \prod_{a=1}^l(k_i+2\gamma+a-\gamma)^{-1}
                   =(\alpha+k_i)_l^{-1}.
$$
用其它 $r-l$ 列的正交补作 Schur 补，再用列正交化所得 Gamma 长度的负一次矩即证。在四元数域同样按 Gram 行列式使用。非负表上先用正定 $L$，连续延拓至半正定，再对各点相继作这一步。由于 $p_i q_i=0$，同一点只涉及一份行列式，正好恢复刚才的同号腿公式。各项系数非负给出可积性，随后可对实表按多项式延拓。

若某一 $i\in S$ 同时被 $p,q$ 使用，(5) 可能有损失。例如在 $r=1$，两份都取该 $i$ 时，右侧由两阶逆矩及 (2) 读出只含 $\pi(k_i>0)$ 的贡献。该缺项不能用普遍正定性去掉。这里相应的方向选择只让 $i$ 指向其余点，区别于[严格双向定向](nonnull.md)。
