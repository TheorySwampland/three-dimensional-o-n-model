# 一次负源分区同时控制任意加权板的保留质量

**研究推导，待复核。** 取三维最近邻自由 XY，$\beta_\chi$，零场。用[薄板](barrier.md)的全格二点 $G$、轴值 $g(d)=G(de_1)$、$X_R=\sum_{Q_R}G$、$a_R=X_R/R^3$、$D_R=a_R X_R$。$G^D$ 为诱导子图的自由二点，在其外延零。下文不需要板上权重逐点一致，也不限制板之间的重叠。

## 分区和总代价

固定 $L<\infty$，$0\le w\le R^{-3}$ 支于 $Q_{LR}$。给定有限多个确定的非负表 $\rho_j$，各自支于一块有限点集 $S_j$，取正整数 $d_j$。令
$$
     m_j=\sum_x\rho_j(x),\qquad
     b_j=\frac{|S_j+Q_{d_j}|}{X_{d_j}},\qquad
     B=\sum_j\sqrt{m_j b_j}.
$$
任取 $\varepsilon>0$，有同一个有限点集 $D$ 满足
$$
 \boxed{\begin{aligned}
    0\le G(w,w)-G^D(w,w)&\lesssim_L \varepsilon a_R,\\
                    \sum_j\rho_j(D)&\lesssim_L
                                      \varepsilon^{-1} a_R B^2.
 \end{aligned}}                                                     \tag{1}
$$
这里 $\rho_j(D)=\sum_{x\in D}\rho_j(x)$。只要求 $\rho_j$ 是选取分区**以前**给定的上包络，允许用来控制在所得 $D$ 上重算的路径或磁矩读数。$w$ 的第一项同时控制由它所支配的任意两个非负端窗的损失。

略去 $m_j=0$ 的项。若全部为零，第一式由自由穷竭即可。令 $p_j=\rho_j/m_j$，$u_j$ 为 $S_j+Q_{d_j}$ 上的均匀概率。这样对每个 $x\in S_j$，
$$
                    G(x,u_j)\ge 1/b_j .
$$
对任意 $\theta_j\ge0,\ \sum_j\theta_j=1$，取
$$
                   h=\frac{\varepsilon}{2}
                            \sum_j\theta_j(p_j+u_j).
$$
由于 $G(w,x)\lesssim_L a_R$ 一致于 $x$，有 $G(w,h)\lesssim_L\varepsilon a_R$。取自由盒足够大，使 $G(w-h,w-h)$ 的误差至多 $\varepsilon a_R$ 并容纳全部支撑。按[有号源的分区上界 (2)](bond.md)，有一组分区 $D,E$ 满足
$$
 \begin{aligned}
   [G(w,w)-G^D(w,w)]+[G(h,h)-G^E(h,h)]
                              &\le 2G(w,h)+\varepsilon a_R .
 \end{aligned}                                                       \tag{2}
$$
两个方括号逐项非负。第二个至少为
$$
   \sum_{x\in D} h_x G(x,h)
       \ \ge\ \frac{\varepsilon^2}{4}
                    \sum_j\frac{\theta_j^2}{b_j}p_j(D).
$$
这一步在两个非负和的乘积中保留相同编号的项即可，同点上的不同编号不会冲突。取 $\theta_j=\sqrt{m_j b_j}/B$，即得 (1)。

## 每个二进宽度的折叠费用

设 $0<\kappa<1$ 固定，$d_j$ 取 $1,2,4,\ldots$ 至 $C R$，每个宽度至多固定数目的项，且
$$
                 |S_j+Q_{d_j}|\le C R^2 d_j.
$$
例如可取长宽 $O(R)$、厚 $O(d_j)$ 的轴向板或固定比例增厚的子集。假定每项的总费用满足
$$
              m_j\le C R a_R\,d_j^{2-\kappa} g(d_j) .               \tag{3}
$$
可以把 $g(d_j)$ 换成 $X_{d_j}/d_j^3$ 乘固定常数，特别也可取固定正倍率的轴值。若 $\rho_j$ 是概率表乘此系数，以下结论亦同。

对 $0<\zeta<1$，先对 $d_j\ge R^\zeta$ 的项使用 (1)，因为
$$
        m_j b_j\lesssim R^3 a_R d_j^{-\kappa},\qquad
        B^2\lesssim X_R R^{-\zeta\kappa}.
$$
小于 $R^\zeta$ 的各项不使用分区，直接用 $g(d)\lesssim1/d$ 或 $X_d\lesssim d^2$。结果是同一个 $D$ 有
$$
 \boxed{\begin{aligned}
     G(w,w)-G^D(w,w)&\lesssim_L\varepsilon a_R,\\
     \sum_j\rho_j(D)&\lesssim
         \varepsilon^{-1}D_R R^{-\zeta\kappa}
                           +\sqrt{D_R}\,R^{-1/2+\zeta(1-\kappa)} .
 \end{aligned}}                                                      \tag{4}
$$
第二式常数还依赖 $L,\kappa,\zeta$ 和所给包络常数。小宽度只要求不带幂降的 $m_j\lesssim R a_R d_j^2g(d_j)$ 时，将第二项换成 $\sqrt{D_R}R^{-1/2+\zeta}$ 即可。厚度一的镜面及其相邻边也允许按 $O(R a_R)$ 单独支付。

特别地，可取 $\zeta=1/4,\ \varepsilon=R^{-\kappa/16}$。只要 $D_R\le R^{\kappa/16}$，便同时有
$$
       G(w,w)-G^D(w,w)=O(a_R R^{-\kappa/16}),\qquad
             \sum_j\rho_j(D)=O(R^{-\kappa/8}) .
$$
因此若在一列小振幅尺度上，跨板的两窗在全格有 $\gtrsim a_R$ 的二点，而在每个有限诱导图中其穿越质量被 $a_R\sum_j\rho_j(D)+o(a_R)$ 一致控制，就得到矛盾。本页未另行假设诱导图的步列权受全格逐条支配。
