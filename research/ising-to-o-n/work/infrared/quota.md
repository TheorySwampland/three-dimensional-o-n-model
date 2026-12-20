# 指定每点两种补充荷的均值

在[连续配平](relax.md)里还可以不指定补荷强度，而在每个点把两个方向的平均补充荷数都定成同一个正数。大参数仍收敛到同一个经典作用，导数则换成四个磁化的对数比。在任意固定裸端源下，竞争压强在新参数靠近零处严格上升。对全图补荷的有限柱，在足够大处也严格上升。下文未证明中间段的单调性。

## 极小化

有限连通球面图，$N\ge3$，$z=T+\mathrm i Z$，配分对数 $P(q,p)$，指数中的外场是 $q\cdot z+p\cdot\bar z$，两荷分别非负。选非空点集 $E$，对各 $i\in E$ 取 $\chi_i>0$，定义
$$
  B_\chi(q,p)=
      \inf_{a_i,b_i>0}\left[P(q+a,p+b)
                              -\sum_{i\in E}\chi_i\log(a_i b_i)\right].
                                                                         \tag{1}
$$
$E$ 外 $a_i=b_i=0$。先令 $q,p$ 各有一正分量。用 $\log a_i,-\log b_i$ 作坐标，目标严格凸。其 Hessian 是这些附加标号的[有符号计数协方差](../center-plane/charge.md#全图的二阶符号)，正定性也可直接由零次、每标号单次项均有正权看出。

极小点存在。若某一坐标的绝对值趋于无穷，考虑新增源的每一种单标号 $k$ 次项，它都能由另一种原荷沿固定路相接。因此对任意固定整数 $k$，对数配分至少为
$k\max(0,\max_i\log a_i,\max_i\log b_i)-C_k$。取 $k>2\sum_i\chi_i$ 再计入负号的线性代价，即得有界的子水平集。由正定性，极小点唯一且依赖正参数光滑。

在极小点计算
$$
 M_i=\langle z_i\rangle,\quad N_i=\langle\bar z_i\rangle,\quad
 m_i=\sqrt{M_i N_i},\quad h_i=\sqrt{a_i b_i}.
$$
一阶条件及包络求导为
$$
 \boxed{\qquad
              a_i M_i=b_iN_i=\chi_i=h_i m_i,\qquad
       \partial_{\chi_i}B_\chi=2\log(m_i/\chi_i).
 \qquad}                                                              \tag{2}
$$
两个等于 $\chi_i$ 的数正是把新增源独立标号后各自出现的平均次数。对原有荷作有符号对数变化时，$B_\chi$ 的 Hessian 是全部标号 Laplace 矩阵对新增标号取的 Schur 补。特别地，不同原负荷的对数混合偏导非正。

若只有一侧原荷，则 (1) 等于去掉原荷后的值。理由是去掉原荷只会降低配分，而一边将新增两荷互为倒数地伸缩，一边利用荷守恒使唯一的原荷趋于零，可得反向界。这时先令 $a_i=b_i=h_i$，不损失极小值，因为固定乘积后关于相对伸缩的对数目标是偶凸函数。只在 $\log h$ 上求极小，新增两种同点荷各一次或各 $k$ 次的项都严格正，故仍有唯一极小点，(2) 也仍成立。

## 一致的局部强度范围

记 $w_i=\operatorname{Cov}(n_{i,+},n_{i,-})$，其中 $n_{i,+},n_{i,-}$ 为两个新增荷标号的次数。令 $Y$ 为一根未受场轴，记 $K_{ij}=\langle Y_iY_j\rangle$。则
$$
 \boxed{\qquad
      h_i^2=\chi_i^2+w_i+(N-2)h_i^2 K_{ii},\qquad
             \chi_i^2\le h_i^2\le\chi_i^2+\frac N2\chi_i.
 \qquad}                                                              \tag{3}
$$
确实，
$w_i+\chi_i^2=a_i b_i\langle |z_i|^2\rangle$
是两个次数的混合矩。由其余轴的正交对称得第一个等式。又 $0\le w_i\le\chi_i$，因为该对之间的权非负，至多是一个标号的总行权，也就是次数方差，后者由同号二阶偏导非正至多为均值。整体转动、$K\ge0$ 与 (2) 还给出
$$
       \chi_i=a_i M_i= 2a_i [K(p+b)]_i
                                 \ge 2 a_i b_i K_{ii}.
$$
这证明全部断言。特别地，只要 $\chi_i$ 不小，极小点上的 $h_i-\chi_i$ 一致有界，完全不需控制原端荷的大小。

在 $E$ 的各点分别并入新增源的比值给出另一种表达。取
$\lambda_i=\tfrac12\log(a_i/b_i)$，则
$$
               2\log\frac1{m_i}
                    =\log\left(1+\frac{w_i}{\chi_i^2}\right)
                              -\log(1-(N-2)K_{ii}) .                  \tag{4}
$$
所以只需计入一个同点的次数协方差和一条实轴的同点二阶矩。

## 竞争压强的积分

取两个非零负荷 $p_L,p_R$ 和非零正荷 $q$。以下 $\chi_i=\chi$，用上标 $A\subset\{L,R\}$ 表示负荷为 $p_A=\sum_{a\in A}p_a$。对任一四元组记
$\delta B=B^L+B^R-B^{LR}-B^\varnothing$。
设 $I(\chi)=\delta B_\chi$，则
$$
 \boxed{\qquad I'(\chi)=2\sum_{i\in E}
                  \log\frac{m_i^L m_i^R}{m_i^{LR}m_i^\varnothing}.
 \qquad}                                                              \tag{5}
$$
有 $I(0+)=\delta P$。事实上，由 (3) 已知 $h_i\to0$，线性项的贡献 $-\sum 2\chi\log h_i$ 趋于零。取 $a_i=b_i=\chi$ 作试验给上界，去全部补荷给反向界。对非空 $A$，$P(q+a,p_A+b)\to P(q,p_A)$ 还意味着 $a_i,b_i\to0$，因为任意单标号的一次项系数严格正。故这些组的 $m_i$ 都趋于严格正的常数。

空集的情形，真实场下由整体转动有 $m_i^\varnothing=2(Kh)_i\le 2\sum_{j\in E} h_j$。结合 (3) 给出 $c\sqrt\chi\le m_i^\varnothing\le C\sqrt\chi$ 于 $0<\chi\le1$，常数可以依赖图和 $E$。这样
$$
                    I'(\chi)=|E|\log(1/\chi)+O(1)
                                 \qquad (\chi\downarrow0).            \tag{6}
$$

当 $\chi\to\infty$ 时，$I(\chi)$ 趋于[连续配平](relax.md)中在同一补荷集上的经典竞争压强。在此只使用 $E=V$ 或柱中段 $E=B$。证明由 (3) 可把 $h_i$ 限于 $[\chi,\chi+N/4]$。在这盒子上取[大补荷极限](relax.md#大补荷极限)或[中段极限](relax.md#只在中段加补荷)，仍一致成立，因为所有 $h_i$ 一致趋于无穷，角变换和紧集收敛都不要求它们完全相同。而
$$
         L_\chi(h)=\log A_N(2h)-2\chi\log h
$$
在上述区间上振幅为 $O(1/\chi)$，由单点球面积分得 $L_\chi'(h)=2+O(1/h)-2\chi/h$。所以除去共同项后，极小值的极限保持。因此沿用[裸端荷](relax.md#裸端荷的竞争)，$E=V$ 或 $E=B$ 都给
$$
            I(0+)=I(\infty)-
                    2\int_0^\infty\sum_{i\in E}
                            \log\frac{m_i^L m_i^R}
                                    {m_i^{LR}m_i^\varnothing}\,d\chi,
        \qquad 0\le I(\infty)\le C S/n .                              \tag{7}
$$
这里端强的增长范围与该文相同。无穷端积分取截断极限。由 (3)，$E=B$ 时仅用绝对值即可把
$0<\chi\le n^{-2}/\log^2(2n)$
的部分限制到 $O(S/(n\log(2n)))$，因为 $\log(1/m_i)\le\tfrac12\log(1+N/(2\chi))$。

## 全图补荷的末端符号

固定有限柱，全图 $E=V$ 补荷，左右原端强度都正。记 $\ell^\sigma$ 为[经典极小势](rate.md#大补荷的第一个修正)，空集则先去掉原正荷，取 $\ell^\varnothing=0$。置
$$
 A_i^\sigma=\frac{N-1}{4}
 \left[q_i e^{-\ell_i^\sigma}+p_{\sigma,i}e^{\ell_i^\sigma}
          +\sum_{j\sim i} J_{ij}\cosh(\ell_i^\sigma-\ell_j^\sigma)
 \right].
$$
这里空集行使用 $q=0$。以 $C_\sigma$ 表示[经典边能](rate.md#大补荷的第一个修正)，则
$$
 \boxed{\quad
 I'(\chi)=\frac{N-1}{4\chi^2}
           \left(I(\infty)+\delta C\right)+O(\chi^{-3}) .
 \quad}                                                               \tag{8}
$$
系数严格正，见[柱上的符号](rate.md#柱上的符号)。

确实，记 $L(h)=A_N'(2h)/A_N(2h)$，此处 $A_N$ 一律为单点配分函数。由[球冠展开](rate.md#大补荷的第一个修正)，分别对各点补荷强度求导，在 (1) 的极小点上有
$$
                 m_i^\sigma=L(h_i)+\frac{A_i^\sigma}{2h_i^2}
                                             +O(\chi^{-3}).
$$
逐点形式可由同一 Taylor 展开得到。先在紧集上对 $\lambda$ 一致地展开，二阶项为
$\sum_i (4h_i)^{-1} (e^{-V_\lambda}\Delta_i e^{V_\lambda})(s_*)$。
对 $h_i$ 求一次导数，余项为 $O(\chi^{-3})$，因为各点 $h_j=\chi+O(1)$。极小势偏离 $\ell^\sigma$ 仅 $O(1/\chi)$，代回已求导的二阶项仍只贡献同阶误差。经典极小点上梯度项为零，逐点 Laplace 算子留下的正是 $-4A_i^\sigma$。

由单点展开
$L(h)=1-(N-1)/(4h)+O(h^{-2})$ 和 $L'(h)=O(h^{-2})$，代入 $h_i m_i^\sigma=\chi$，
$$
                   h_i=\chi+(N-1)/4+O(\chi^{-1}).
$$
因此四行的 $L(h_i)$ 都可换为共同的 $L(\chi+(N-1)/4)$，误差 $O(\chi^{-3})$。取对数，由 (5) 得
$I'(\chi)=\chi^{-2}\sum_i\delta A_i+O(\chi^{-3})$，即 (8)。

结论只在每张有限图的末端成立。要把 (7) 用于[两端原负荷的四图交替差](../center-plane/one-end.md#剩余量的符号)，还需要与图长、延伸长和原端强度相容的积分下界。
