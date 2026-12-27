# 真面磁窗的伸缩速度与有界量子实现

**研究推导，待复核。** 在[整锥](future.md)的假设下，即每只 $\rho>0$ 都有该文 (1)，见[双向反演](../fixed/inverse.md)。参照 Ising 的[小窗速度](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Magnetic/PlaneVelocity.lean)及[实局域估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Magnetic/PlaneEstimate.lean)，给出三维 XY 中的真实量子探针。下文把模差商改为模参数的实卷积，算子范数仅损失对数幂。没有把真面上的一般自伴实算子识别为对角乘子。

## 结论

取非负径向光滑概率密度 $g$ 支于单位开圆盘，非负偶光滑概率密度 $f$ 支于 $(-1,1)$，$f$ 取任意固定 Gevrey 阶 $\sigma>1$。对 $0<h\le1$，用同质量的 $g_h(x)=h^{-2}g(x/h)$ 和 $f_h(t)=h^{-1}f(t/h)$，令
$$
   N_h=\sqrt{k(h)},\quad
   m_h=\phi^1(0,g_h)\Omega,\quad
   \xi_h=\int f_h(t)e^{itH}m_h\,dt,\qquad
   Y_h=\left.\frac d{dr}\right|_{r=0}V(r)\xi_h=iD\xi_h .
$$
$k$ 为该磁聚点的分离单分量径向二点，$V(r)=e^{irD}$ 为整个物理未来锥的模伸缩群。则 $Y_h$ 在磁空间，受真实平面复共轭 $\mathscr T$ 固定，内部反号下为奇，保持第一分量的反射下为偶，且
$$
   \boxed{\begin{gathered}
      \|\xi_h\|+\|Y_h\|\le C N_h,\qquad
                           N_h\lesssim h^{-d_+},\qquad d_+<3/4,\\
      \forall L\ge1\quad \exists\ B_{h,L}=B_{h,L}^*
                        \in\mathcal R(B_{80h})^G,\qquad
      \mathscr T B_{h,L}\mathscr T=B_{h,L},\\
       \|B_{h,L}\|\le C L^{2\sigma+3/2}N_h,\qquad
       \|B_{h,L}\Omega-Y_h\|\le C e^{-L}N_h .
   \end{gathered}}                                                  \tag{1}
$$
其中 $B_r$ 表时间零的空间开圆盘。可保持同样的内部反号、反射性质。允许直接使用**原格**真面上该圆盘内的实对称有界量子算子列，范数同阶，真空向量的强误差上极限满足 (1)。取 $L=C_M(1+|\log h|)$ 可使向量误差 $O(h^M)$，任意 $M$。此时算子范数 $O_{\epsilon,M}(h^{-\epsilon} N_h)$ 对每个 $\epsilon>0$ 都成立。

在**任意**磁聚点上，无须先有整锥标准性或角取等，令
$$
       Y_{h,R}=i(K_{D(-R/2,2R)}-K_{D(-3R/2,2R)})\xi_h,
                 \qquad R=40h .
$$
则 (1) 与全部对称性、原格实现依旧成立。证明仅在将 $Y_{h,R}$ 认作 $iD\xi_h$ 时才用[整锥结论](future.md)。每个有限盘模群在磁空间的作用由[磁外网](../fixed/lift.md#连通开区的单次压缩)确定，故 $Y_{h,R}$ 同样不依赖实现列。固定比例 $R/h>10$ 也可，支撑半径相应换为 $2R$。

## 先有一份真面源

以物理格距 $1/n$ 表示，$m_{h,n}$ 为时间零的第一分量原格磁和，格胞权 $n^{-2}g_h(j/n)$，使用同一磁单位。以[原格二点的支配与极限](../fixed/continuous.md#轴谱的统一控制)在两维上积分，有
$$
       \lim_n\|m_{h,n}\|_2^2
           =\iint g_h(x)g_h(y)k(|x-y|)\,dx\,dy\asymp N_h^2 .
                                                                    \tag{2}
$$
二点幂界的上指数严格小于 $2$，故对角及其小邻域一致可删。$N_h$ 的增长用[原格两侧幂](subsequence.md#两个原格指数)。同一证明在一侧或两侧增加正热隙时将距离改为相应三维距离。因而正热平移的源有磁空间内的强极限，撤去正热隙仍强收敛到 $m_h$。具体地，固定 $s>0$ 时用[正整数热步及混合词](../stress/heat.md#复隙与边界)对正时间柱制备及自身比较 Gram 矩阵，得到 $e^{-sH}\phi^1(0,g_h)\Omega$。其与未平移源的范数平方差由零、$s$ 和 $2s$ 三个二点计算，再用 (2) 的同一支配送 $s\downarrow0$。这也给出时间零迹的定义，实时间卷积与一次 Wightman 窗相同，由谱表示即可。

按[配对支配](../../os/field.md#接触质量与连通矩)，对固定 $h$、充分细的原格，$m_{h,n}/N_h$ 有一致的次高斯尾，因 $2j$ 阶矩至多 $(2j-1)!!\,C^j$。在 $\pm C\sqrt L N_h$ 处截断，取该实奇乘子的物理压缩，再对 $G$ 平均，得 $A_{h,L}\in\mathcal R(B_{2h})^G$，满足
$$
       \|A_{h,L}\|\le C\sqrt L N_h,\qquad
       \|A_{h,L}\Omega-m_h\|\le C e^{-2L}N_h.
$$
压缩按[真面支撑](../comparison/tilted.md#物理读数的支撑)，向量误差由正交投影收缩，且 $m_h$ 属于磁空间。时间反演、内部反号和反射保持该误差界，可再分别对称化。它们保持 $G$ 不动代数，例如由[楔中的磁提升](boost.md#群与楔)在有界区域上用真空分离判定保持磁空间的物理算子就是不动元。具体地，若 $A\Omega$ 在磁空间，则 $(gAg^*-A)\Omega=0$ 对每个 $g\in G$ 成立，两项均在同一有界区域，故相等。

再取
$$
      X=\int f_h(t)e^{itH}A_{h,L}e^{-itH}\,dt
                      \in\mathcal F(D_{5h})^G .
$$
这是自伴、实的，$\|X\|\le C\sqrt L N_h$，$\|X\Omega-\xi_h\|\le C e^{-2L}N_h$。特别 $(\xi_h,\xi_h)$ 在局部 Tomita 图内，且
$$
             \|(hH)^j\xi_h\|\le C^{j+1}(j!)^\sigma N_h              \tag{3}
$$
由时间卷积的分部积分。取 $R=40h,\rho=5h$，用[整锥上局部速度 (4)](future.md#真实局部速度)得 $Y_h=i(K_+-K_-)\xi_h$ 及实性，其他对称性因 $V$ 保持磁空间及内部对称。范数由[实轴估计 (3)](heat.md#直到实轴)。

## 指数精度

对这两只盘的任一模生成元 $K$，有
$$
      \big\|\mathbf1_{\{|K|\ge n\}}\xi_h\big\|
                       \le C N_h e^{-c n^{1/(2\sigma+1)}} .
                                                                    \tag{4}
$$
沿用[实轴尾](heat.md#直到实轴)的有限差分。取 $r=h n^{-\sigma/(2\sigma+1)}$，$j=\lfloor\epsilon n^{1/(2\sigma+1)}\rfloor$。由 (3)，余项至多 $C N_h(C\epsilon^\sigma)^j$。每个热项的高度在 $[r,h]$，故热尾求和至多
$$
             C 2^j N_h \exp(-\gamma n^{1/(2\sigma+1)}).
$$
取 $\epsilon$ 小，补上有限个小 $n$ 即得 (4)。

固定实偶 $\chi\in C_c^\infty(\mathbb R)$，在 $[-1,1]$ 上为一。取实 Schwartz 核 $w$ 使 $\int w(t)e^{itx}dt=ix\chi(x)$，并令 $w_P(t)=P^2w(Pt)$。对 $K=K_\pm$ 分别取
$$
            B_\pm=\int w_P(t)e^{itK_\pm}X e^{-itK_\pm}\,dt .
$$
因 $D_{5h}$ 同时在两只开盘内，积分是各盘代数内的自伴元，$\|B_\pm\|\le P\|w\|_1\|X\|$，且
$$
            B_\pm\Omega=iK_\pm\chi(K_\pm/P)X\Omega .
$$
取 $P=C_* L^{2\sigma+1}$，$C_*$ 充分大。用 (4) 的二进尾和，切掉 $\xi_h$ 的高谱部分所失至多 $C e^{-L} N_h$。将 $\xi_h$ 换成 $X\Omega$ 另付 $CP e^{-2L} N_h$。故 $B_{h,L}=B_+-B_-$ 给出 (1)，它在时间零 $\mathcal R(B_{80h})$ 中，因为两盘都在 $D_{80h}$ 内，见[水平投影 (1)](boost.md#水平投影与物理网)。$\mathscr T$ 交换两盘又反转 $i$，$w_P$ 实奇，遂有 $\mathscr T B_+\mathscr T=-B_-$。$G$ 和内部对称与两盘模群对易。

最后由[局域酉的共同实现](../comparison/tilted.md#物理读数的支撑)，把归一后的自伴收缩写成一只酉与伴随之平均，在真空上作强实现，再取实部、内部反号及保持第一轴的反射投影。已用超滤时取相应强上极限。若只要在真磁向量上的同一误差和范数界，亦可取实现磁聚点的原收敛列上通常的上极限。事实上 $\xi_h,Y_h$ 由磁场固定，后者因[整锥限制](future.md#伸缩与限制)由磁外网决定，常数统一；若一条子列上误差下确界超出该界，换用其自由超滤即可矛盾。
