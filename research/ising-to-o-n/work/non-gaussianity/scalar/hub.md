# 弱连接的根闭迹与一个对数凹性判据

**研究推导，待复核。** 取[两根到面端](sign.md)的 W、牛顿核、$N\ge3$，再取[可积纪录](cone.md)。沿同一格距子列。$D,U$ 为镜面两侧，$g$ 为 $D$ 内非负非零光滑紧支窗，$f$ 为 $U$ 内同样的窗。令
$$
    a=G(f,f),\quad b=G(g,f),\quad s=t^2/2,\qquad
    d(s)=H-\lim_R\mu^{t f}_{gg}(\mathrm{触面}).
$$
用[面密度表示](../reservoir/defect.md)取共同子列，得到 $0\le d(s)\le H$ 且 $d(s)\to0$ 当 $s\to\infty$，后者由[大场真实命中](../polar/range.md)在 $U$ 中用递增内盒。含远处周期对面的约定同[首触前缀](../reservoir/prefix.md)。所以未归一的留侧质量满足
$$
    \mathbb E[A_R(\xi)e^{t X_f}]\longrightarrow
                                     e^{a s}(C+d(s)) .               \tag{1}
$$
这里 $A_R$ 是给定镜面时两端为 $g$ 的留侧总质量，$X$ 是任一轴。另一种试验是取 $X=Y$，用到面两臂 $B_{R,Y}$，由 W 及 (1) 得
$$
    \mathbb E[B_{R,Y}e^{tY_f}]
                  \longrightarrow e^{a s}(H+2s b^2-d(s)).           \tag{2}
$$
若 (1) 左端的对数关于 $s$ 在极限凹，因 $\log(C+d(s))$ 有界，下有界凹函数在正半轴必不减，而大场极限是其下界，故 $d\equiv0$。下文说明只需一个**根闭迹**的类似性质。无需 (2) 的对数凹性。

## 给窗口接一点

有限图把实自旋记为 $Y_i=\sqrt2 s_i$，$M_g=\sum_i g_iY_i$ 是 $N$ 维向量，$g_i$ 含格点磁窗单位。加一枚独立球面点 $o$，在原指数上再加
$$
                         \delta\,Y_o\cdot M_g,\qquad\delta\ge0 .
$$
令 $\mathcal R_\delta(s)$ 为从 $o$ 回 $o$ 的普通桥严格留在 $D_R\cup\{o\}$ 的质量，乘加点后含 $tX_f$ 的配分，再除以原图无场配分。根处允许零步。写 $\kappa=N/2$。有
$$
 \begin{aligned}
     \mathcal R_\delta(s)
         ={}&\frac1\kappa\mathbb E e^{tX_f}
           +\frac{\delta^2}{N(\kappa+1)}
                                \mathbb E[|M_g|^2e^{tX_f}]\\
          &+\frac{\delta^2}{\kappa(\kappa+1)}
                                  \mathbb E[A_R(\xi)e^{tX_f}]
                        +O_s(\delta^4).                             \tag{3}
 \end{aligned}
$$
余项在格距上极限后一致于 $0\le\delta\le1$。确实零步在根处扣量，剩余平方半径 $r$ 的积分权 $r^{\kappa-1}dr$，根的二阶矩为 $(2r/N)I$，给前两项。非零步的二阶部分从根走出再走回，起终两次停留使根的积分为 $\int_0^1(1-r)r^{\kappa-1}dr=1/(\kappa(\kappa+1))$。两条新边的步权分别为 $\delta g_i,\delta g_j$，中间恰好是原图留侧桥。任意更高次幂均非负，只有偶次。余项放开限制并取 $\delta=1$，以一根横色读普通根二点，至多付 $2\mathbb E e^{tX_f+\sqrt2 |M_g|}$。用有限个轴向指数上控和磁指数矩界即可。相同正项控制容许先在有限周期作 (3)。

由 W，第二项中的期望趋于 $e^{a s}(N V+2s b^2)$。因此沿共同聚点，
$$
  \log\mathcal R_\delta(s)
      =a s-\log\kappa
        +\frac{\delta^2}{\kappa+1}
                   \left[\frac{\kappa}{N}(N V+2s b^2)+C+d(s)\right]
        +O_s(\delta^4).
                                                                    \tag{4}
$$
于是如下检验足以证明零场硬命中饱和。取任意固定 $u,v\ge0$ 并置 $w=(u+v)/2$，若有
$$
 \boxed{\quad
   \limsup_{\delta\downarrow0}\delta^{-2}\limsup_R
         \big(\log\mathcal R_\delta(u)+\log\mathcal R_\delta(v)
                            -2\log\mathcal R_\delta(w)\big)\le0 ,
          \quad}                                                     \tag{5}
$$
则 (4) 使 $d$ 本身凹，故恒零。对每个 $g$ 只需检验一枚对侧 $f$，极化即可恢复不同端点。若用全有限图的对数凹性作充分条件，允许根与 $D_R$ 中所有点相连。比 (5) 更强的条件是根量作为 $t$ 的偶整函数只有纯虚零点且为相应稳定多项式的局部一致极限，每项乘积对数显然对 $s$ 凹。

## 有限图的系数式

把 $D_R\cup\{o\}$ 记为 $I$。令 $J$ 含新边，作用写成 $\sum_{i<j}J_{ij}s_i\cdot s_j$，故 $J_{oi}=2\delta g_i$。取充分大的正整数 $m$，定义
$$
    M=m\,{\rm Id}-J/2,\qquad
    A=M^{-1},\quad K=(M_{I,I})^{-1},\quad
    K^-=(M_{I\setminus\{o\},I\setminus\{o\}})^{-1}.
$$
小矩阵用零延拓。$K-K^-=K_{\cdot o}K_{o\cdot}/K_{oo}$，$A-K$ 半正定。置 $Z=\operatorname{diag} z_i$。全图的根量对 $s$ 的依赖可以由下式给出，在固定图先令 $m\to\infty$，忽略与 $s$ 无关的正倍数，或先除以 $s=0$ 的值：
$$
 \boxed{\quad
  [\textstyle\prod_i z_i^m]\;
   \det(I_{\rm mat}-AZ)^{-\kappa}
   \frac{\det(I_{\rm mat}-K^- Z)}{\det(I_{\rm mat}-K Z)}
       \exp\big\{s f^{\mathsf T}(M-Z)^{-1}f\big\}.
      \quad}                                                        \tag{6}
$$
$I_{\rm mat}$ 为全空间单位阵，$f$ 含格点磁窗单位。也可用 $m$ 份相同的槽重复每个点，抽取一次多线性系数。

确实按[实高斯逼近球面](../../continuity/real-wick.md#由实高斯回到球面)在每点改用 Lebesgue 权 $|x_i|^{2m}e^{-m|x_i|^2}$，场端仍用 $\sqrt2 x_i$。用 $z_i$ 提取平方幂。在提取以前，全图高斯配分给 (6) 的第一项和指数。根路不接场腿，每步限于 $I$，故另乘
$$
      [(M-Z)_{I,I}^{-1}]_{oo}
         =K_{oo}\frac{\det(I_{\rm mat}-K^- Z)}
                         {\det(I_{\rm mat}-K Z)} .
$$
这是按根路裸权的径向 Laplace 变换，未对真空圈施加 $I$ 限制。系数提取以后半径平方的独立参考律为形状 $m+\kappa$、率 $m$ 的 Gamma 律，趋于一。在任意固定实场强下受限根路放开到横向物理二点，至多是两倍根半径平方乘全配分，有一致高矩界。固定图的半径连续性也由非负路径展开及紧集上一致收敛得到。故归一化系数趋于所需的固定球面比。

(6) 中的行列式商只计所有通过 $o$ 且留在 $I$ 的圈对数项，和无约束真空因子不同。已知的[球面锥管稳定性](../../continuity/cone-source.md)可以用在每一条给定路径的余图上，尚不能对这份和直接使用。此处没有证明 (5)。
