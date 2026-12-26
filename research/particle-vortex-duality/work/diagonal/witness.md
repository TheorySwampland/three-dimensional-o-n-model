# 质量导数场在分离支撑上的非零见证

**研究推导，待复核。** 沿用[质量导数场](response.md#结论)的设定与同一族反项。此页写 $h=\delta_0$，$E=e\sqrt h=e^{-\ell}$，$L=5^N$，$\epsilon=h/L$，$Q_z=h(z+[0,1)^3)$。常数可依赖 $\kappa,h$ 和固定的 $s$ 内闭区间。需要独立于 $h$ 的上界时另行标明。

## 结论

先固定 $\kappa>0$，再固定充分小的 $h>0$。存在一对支撑有正距离的实光滑紧支测试 $f_0,f_1$ 及 $b>0$，使充分大的 $\ell$、区间中每个 $s$ 及每个联合连续聚点都满足
$$
        \boxed{\qquad
            \operatorname{Cov}_s(T(f_0),T(f_1))\ge b .
                \qquad}                                             \tag{1}
$$
两测试可取在两个有共同面的相邻格盒内部，互为关于公共面的镜像。因此在反射空间内 $T$ 产生非零中心化向量。证明还得到与末层径向读数的混合磁化率。

## 正律上的径向读数

在容许环面给原正律增添辅助变量。令 $(z_0,U_0)$ 为细格复标量及圆周键。由细到粗做 $N$ 次
$$
       U_{j+1}=\mathrm{avuC}(U_j),\qquad
       z_{j+1}=\mathrm{avz}(U_j)z_j+\xi_{j+1}.
$$
每层每站的 $\xi$ 相互独立且独立于原场，密度 $\pi^{-1}e^{-|\xi|^2}\,d^2\xi$。参见[平均与路径](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L44-L91)、[核与协变性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L127-L152)。粗键只用其两个端点对应细块内及连接两块的键。每个标量块的所有输运路径都在块内。逐层归纳，$z_N(q)$ 仅用 $Q_q$ 的原站点、两端都在盒内的键及该盒各层的噪声。集合在细格上取 $Lq+\{0,\ldots,L-1\}^3$。令
$$
 P=\ell^4,\quad c_P(u)=\max(-P,\min(u,P)),\qquad
 R_q=c_P(|z_N(q)|-h/E),\qquad O_q=\mathbb E_{\xi}R_q.
$$
噪声律在各层各站相位乘法下不变，故 $O_q$ 是规范不变的局部读数，用[联合局部律](local.md#结论)的变量即可读取。它在 $s$ 变化时保持同一个函数。$q$ 的平移给粗格平移，没有假设原路径选择保持镜面对称。

这里需要对**实际增广正律**的末层标量使用[粗面比较](../gauge/expansion.md#双向比较)。说明积分恒等式怎样推广。令 $F$ 为末层复标量和键的有界、可测、规范不变函数。把原积分乘以上述全部归一核及 $F(z_N,U_N)$。给定整条场历史，[逐步结构等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L87-L100)对每个实际的新标量 $\psi$ 成立。从最粗步开始求和，逐层以结构因子和下一层窗口的和换回上一层窗口，第一步得到一。于是可以在带 $F$ 的积分中展开相同的全部结构及末端窗口。反向计算每个结构时，轴规范变换、沿粗键的条件积分及首步闭整数换标保持带核的测度与终端读数，后续场同步作相应角点规范变换即可。也可先对未来各步作条件积分，用其规范不变性逐步换元。此时得到原来的末端密度乘 $F$。

后续[固定末端标签的分解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldUse.lean#L29-L119)是逐标签几乎处处等式。到[按族积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtC.lean#L78-L117)时把只读键的函数改成 $F(\mathrm{conf}(y))$ 即可，其可测性与有界性不变。结构数有限，各项绝对可积仍用原界乘 $\|F\|_\infty$。这给出带 $F$ 的同一族展开。该论证先在正律上定义独立噪声，展开后的各结构并不保有这种独立性。

## 末层矩与一阶均值

取[末层能量与导数](../gauge/expansion.md#附加的已有输入)的 $H,\ C=H^{-1},\ U_3$。以 $\mathcal R_s$ 表示该处的余项 $R$，含无孔的末层相互作用和负的站点对数雅可比。以 $r_q$ 表示站点 $q$ 的实径向标签索引。用 $O_*(E^j)$ 表示上界为 $C E^j(1+\ell)^k$，其中 $k$ 为固定有限数。有限环面有
$$
\begin{aligned}
 \langle O_q\rangle_s
  &=-\sum_j C_{r_q j}
       \left(\partial_j\mathcal R_s(0)
              +\tfrac12\sum_{u,v}U_{3,juv} C_{uv}\right)
                                  +O_*(E^2),\\
 \langle R_q^2\rangle_s&=C_{r_q r_q}+O_*(E).                         \tag{2}
\end{aligned}
$$
第一行的 $\langle O_q\rangle$ 等于增广律的 $\langle R_q\rangle$。具体在[双向比较 (3)](../gauge/expansion.md#双向比较)中分别用 $\sum_q R_q$ 与 $\sum_q R_q^2$ 作倾斜。中心附近无分量时，幺正规范标签上 $R_q$ 正好是该实标签，因为 $h/E>P$。坏中心及倾斜的误差和原处一样，只用读数的多项式界。由[分部积分及有限阶递推 (5)–(6)](../gauge/expansion.md#内盒的分部积分)，一次单项式保留到 $E$ 阶，就是高斯分部积分作用在 $\mathcal R_s'(0)y+U_3(y,y,y)/6$ 的负值。二次单项式保留零阶。平移不变性由粗格平移下的经典解与 [Loc](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L30-L42) 给出，故平移平均等于固定站点的值。

同一理由也给一个后续所用的零阶结论。取任意固定个数、固定粗格位置的 $R_q$ 与真实归一粗面
$X_p=(L^{-1/2}\mathcal Q_N\mathfrak f)_p$，每个固定阶的联合矩等于
$$
        \big((G_{r_q})_q, ((DG)_p)_p\big),
             \qquad G\sim\mathcal N(0,C)                            \tag{3}
$$
的对应矩加 $O_*(E)$。确实，先截断粗面并对整个单项式及其平移和使用双向比较。内盒的递推只保留高斯项，每次分部积分降两次，距离截断取内盒半径除以固定的充分大倍数。所有非高斯分支有 $O_*(E)$ 的可和界。解截断时用[真实面尾和主值比较](../gauge/expansion.md#读取四次系数)，径向槽只付固定次的 $P$。这些误差对所有 $N$ 和各层充分大容许环面一致。

由[实径向二次变分 (2)](../gauge/hessian.md#线性化)得到
$$
 C_{\rm rad}
      = L p_L(-\Delta_f+8\kappa\epsilon^2)^{-1}p_L^\mathsf T
                        +\mathrm{pin}(N)^{-1}I ,                    \tag{4}
$$
且径向标签与键标签在高斯律中独立。这里 $p_L$ 是 $L^3$ 个细站的普通算术平均，$-\Delta_f$ 为单位格差分。事实上取细径向变化为 $g u$，$g=E/\sqrt L$，消去细变量前的径向二次型为
$$
       (u,(-\Delta_f+8\kappa\epsilon^2)u)
                  +\mathrm{pin}(N)\|r-\sqrt L p_L u\|^2 .
$$
积分掉 $u$ 与作极小化只差与 $r$ 无关的高斯因子，给 (4)。
由[软钉公式 (5)](tree.md#合并高斯消元)，$\mathrm{pin}(N)^{-1}\le25/48$。第一项在热力学极限的对角元有绝对常数界。其 Fourier 积分在 $|k|\le L^{-1}$ 用 $CL/|k|^2$，其余用 $C L^3|\widehat p_L(k)|^2$，且每行平均权的平方和为 $L^{-3}$。这里先取每个固定 $N$ 的无限体积，以排除有限体积的常模放大。由 (2)、Jensen，对充分大的 $\ell$ 得层律上的
$$
       \operatorname{Var}_s O_q\le\langle R_q^2\rangle_s
                     \le C_{\rm abs},                               \tag{5}
$$
上界为绝对常数，$\ell$ 的门槛可依赖 $\kappa,h$。

## 混合磁化率

令 $B_z=(g^2/L)\sum_{\epsilon x\in Q_z}\rho_x^2$。对上述层律有
$$
   \boxed{\quad
       \sum_z\operatorname{Cov}_s(O_0,B_z)
                    =\frac{E}{4\kappa h}+o_{\kappa,h}(E).
                 \quad}                                             \tag{6}
$$
误差在所有 $N$ 及固定的 $s$ 内闭区间上一致。为证明它，对 $s,s+a$ 作有限差。$H$ 和 $U_3$ 不依赖 $s$，雅可比抵消。设 $\mathbf u$ 为每个实径向槽取一、其余取零的向量，$D_N^{\,v}=1+8\kappa h^2/\mathrm{pin}(N)$。由[真空质量差 (8)](pressure.md#真空上的质量差)，
$$
   \nabla(\mathcal R_{s+a}-\mathcal R_s)(0)
       =\left(\frac{2 h E a}{D_N^{\,v}}+O_*(E^2|a|)\right)\mathbf u .
$$
由 (4) 有 $(C\mathbf u)_{r_0}=D_N^{\,v}/(8\kappa h^2)$。代入 (2) 并送到每个固定 $N$ 的层律，得到
$$
          \langle O_0\rangle_{s+a}-\langle O_0\rangle_s
                            =-\frac{a E}{4\kappa h}+O_*(E^2).
                                                                    \tag{7}
$$
使用[逐层微分](response.md#有限差到每点导数)，左端在 $a=0$ 的导数为 (6) 左端的负值。二阶导数是 $\sum_{z,w}\operatorname{cum}(O_0,B_z,B_w)$，绝对和为 $O_{\kappa,h}(E)$。为此三槽先中心化，按[谱隙分组](response.md#谱隙去掉大支撑误差)取最大间隙。若单独一侧是 $O_0$，用 (5) 和 $\|B_z^\circ B_w^\circ\|_2\le C E$。若单独一侧是 $B_z$，用 $\|B_z^\circ\|_2\le C E$ 与 $\|O_0^\circ B_w^\circ\|_2\le C P E$。小间隙用同样的普通 Cauchy–Schwarz。故有 $C E$ 乘盒距指数衰减，求和后常数可依赖 $h$。在 (7) 取 $a=1/\ell$ 并留出区间余量，即得 (6)。

## 同盒方差的上界

在每个固定 $N$，站点实标量 $X_x=\rho_x^2-\langle\rho_x^2\rangle_s$ 的协方差 Fourier 乘子在零频率取最大值。为此先取任意有限支撑的横向复系数表 $\psi$，用 $X(t,\psi)$ 表示相应等时和。由[坐标格面与中键面谱](local.md#反射空间的谱)
$$
    \mathbb E\overline{X(0,\psi)}X(n,\psi)
           =\int_{[0,e^{-M_0\epsilon}]} v^{|n|}\,d\mu_\psi(v),
            \qquad \mu_\psi\ge0 .
$$
所以该量非负，时间 Fourier 和在零频率最大。用横向大方框截断平面波、除以框的面积并取极限，因固定层协方差绝对可和，得到每个横动量的同一断言。依次对三个坐标使用即可。于是
$$
    \operatorname{Var}_s B_0\le
                 \sum_z\operatorname{Cov}_s(B_0,B_z)
                  =E^2\big(1/(2\kappa)+O_{\kappa,h}(\ell^{-4})\big).
                                                                    \tag{8}
$$
不等式是把单盒指标的 Fourier 平方用 Parseval 积分，右侧用盒的平移铺满格点及[磁化率 (9)](response.md#有限差到每点导数)。这也把任意表的[标量二阶界 (6)](response.md#谱隙去掉大支撑误差)中的常数改为 $\chi_N(s)/E^2$。

## 从跨盒总和到相邻两盒

由 (5)、(8)，同盒的混合协方差不超过 $C_\kappa E$，常数与 $h$ 无关。先取 $h$ 足够小，再取 $\ell$ 足够大，(6) 因而给
$$
             \sum_{z\ne0}|\operatorname{Cov}_s(O_0,B_z)|
                                  \ge E/(8\kappa h).
$$
对 $z\ne0$，令 $m=|z|_\infty$，选达到最大值的坐标。在该方向上取 $Q_0$ 靠近 $Q_z$ 的边界中键面。由反射 Cauchy–Schwarz 及 (5)，
$$
 \begin{aligned}
     |\operatorname{Cov}_s(O_0,B_z)|^2&\le C_{\rm abs}\, b_m,\\
     b_m&=\operatorname{Cov}_s(B_0,B_{(2m-1)e_1})
                 \le e^{-2M_0h(m-1)} b_1 .
 \end{aligned}                                                       \tag{9}
$$
第一式仅对 $B_z$ 计算镜像盒，$O_0$ 的镜像内积用普通方差控制。第二式把相邻两盒取近面为时间零和一，写成格面反射空间中同一中心化向量与其 $1+2(m-1)L$ 步平移的内积，再用单步正谱及隙。立方群允许将方向改成第一轴。

各个 $m$ 的盒数为 $O(m^2)$，故 (9) 给 $b_1\ge c_{\kappa,h} E^2$，其中 $c_{\kappa,h}>0$。用 $B_z^\circ=(e/h)T_N^\circ(\mathbf1_{Q_z})$ 并按[盒测试收敛](response.md#连续场和响应)取极限，得到
$$
       \operatorname{Cov}_s(T(\mathbf1_{Q_0}),T(\mathbf1_{Q_{e_1}}))
                       \ge c_{\kappa,h} h^3 .
$$
最后由 (8) 的 $L^2$ 界，把一个盒指标在内部光滑逼近，另一个取公共面镜像。逼近误差一致小于上式右边的一半即可，得 (1)。
