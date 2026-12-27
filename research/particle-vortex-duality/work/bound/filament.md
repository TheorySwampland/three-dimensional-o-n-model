# 真三维扰动下稳定的远尾整数分支

**条件定理，研究推导待复核。** 三维最近邻自由 XY，临界标准柱上界，$\beta_\chi/2\le b_R\le\beta_\chi$，$R m_{\rm ax}\to\mu\in(0,\infty)$。先取任一真空流极限 $X$，再送 $L\to\infty$。不加任何普通磁场极限或质量可见性条件。写
$$
       Y_L(G)=L^{-1}X(G(\cdot/L)),\qquad
          Q(G)=a_2\|\operatorname{curl}G\|_2^2 .
$$
取[法管标定](normal.md)所给 $F$，要求中心线 $\gamma$ 对某个线性高度有恰好两个临界点，且均非退化。例如可取
$$
              (\cos t,\sin t,\epsilon\cos 2t)
$$
的弧长参数，读第一坐标，$\epsilon$ 可非零。此条件在 $C^2$ 小扰动中保持，因而标定所得整族 $\gamma_\lambda$ 都由[两条单调弧](bridge.md)组成。无需测试有对称性或能由平面压回。

记 $q=Q(F)>0$，$d(F)=\mu/\alpha$，并按[驻线 (2)](normal.md)记
$$
             v_0=v(\alpha)>0,\qquad b=v'(\alpha)>0,\qquad
                        z=x-\alpha q .
$$
存在常数 $C_*$，只由固定法管数据、$\mu$ 和管外振幅余量决定。对 $x\ge0$，若 $z\le0$ 或 $q+z\ge C_*$，则
$$
          R_F(x)=\lim_L -L^{-1}\log\Pr\{Y_L(F)>x\}
$$
存在，任一侧、严格或非严格均同。$z\le0$ 时为 $x^2/(2q)$。若 $z\ge0$ 且 $q+z\ge C_*$，则
$$
 \boxed{\begin{aligned}
     R_F(x)&=\min_{j=\lfloor z/v_0\rfloor,\,\lfloor z/v_0\rfloor+1}
               \left\{j H(\lambda_j)+\lambda_j x-q\lambda_j^2/2\right\},\\
             &\hspace{16mm}q\lambda_j+jv(\lambda_j)=x,\qquad
                                        \lambda_j\text{ 近 }\alpha.
 \end{aligned}}                                                       \tag{1}
$$
$H(\lambda)=\mu\operatorname{length}(\gamma_\lambda)-\lambda v(\lambda)$。在 $\alpha q+[jv_0,(j+1)v_0]$ 中，只要 $q+jv_0\ge C_*$，两支恰好有一次切换，
$$
 \boxed{\begin{aligned}
    x_j&=\alpha q+(j+\tfrac12)v_0+O\big((q+j)^{-1}\big),\\
     R'_{F,-}(x_j)-R'_{F,+}(x_j)&=
               \frac{v_0}{q+jb}+O\big((q+j)^{-2}\big)>0 .
 \end{aligned}}                                                       \tag{2}
$$
当 $q$ 固定、$x\to\infty$ 时，特别有
$$
 R_F(x)=\alpha x-\frac{\alpha^2 q}{2}
       +\frac{v_0^3}{2 b z}\operatorname{dist}(z/v_0,\mathbb Z)^2
           +O_F(z^{-2}).                                              \tag{3}
$$

这些结论适用于一整个测试开集。还可使 (1)–(2) 从第零支起给出**全部**正侧的率。事实上在管外另加振幅严格小于 $a$ 且支撑远离法管的光滑紧支测试，允许有很大的旋度平方积分，保持外部振幅余量即可。以互离的固定小窗或一只高频窗即可使 $q>C_*$。在保持严格余量的充分小 $C^3$ 扰动下仍可行。若 $q$ 较小，本页不单独解决所有中间的 $x$。

## 从标定选出整数

由[整数流闭集上界](quantum.md)，尾率的下极限至少为
$$
         \min_{N\in\mathcal I}
             \mathcal A_x(N),\qquad
   \mathcal A_x(N)=
           \mu\|N\|_{\rm TV}+\frac{(x-N(F))_+^2}{2q}.               \tag{4}
$$
极小值由好率取得。以下说明在所述范围所有极小者都能由已知开集下盖实现。$z\le0$ 时用 $\mu\|N\|_{\rm TV}\ge\alpha N(F)$ 直接得到唯一极小 $N=0$，真空平方下盖即足够。

取 $z\ge0$，$D_0=q+z$ 充分大，$\ell_0(x)=\alpha x-\alpha^2 q/2$。对 $|\delta_j|=|z-j v_0|\le C$、$j\ge0$，$q+j\asymp D_0$。由于 $v'$ 严格正，方程 (1) 有唯一邻近解，且
$$
             \lambda_j=\alpha+\frac{\delta_j}{q+j b}
                                            +O_C(D_0^{-2}).
$$
令 $A_j(x)=jH(\lambda_j)+\lambda_j x-q\lambda_j^2/2$。对 $\lambda$ 的表达式在所选 $\lambda_j$ 取驻值，因此
$$
 \begin{aligned}
      A_j(x)&=\ell_0(x)+\frac{\delta_j^2}{2(q+jb)}
                                            +O_C(D_0^{-2}),\\
      A'_j(x)&=\lambda_j .
 \end{aligned}                                                        \tag{5}
$$
由 $H''=-v'$ 的 Taylor 估计即可，三阶余项至多 $Cj|\lambda_j-\alpha|^3$。该支由 $N=j[\gamma_{\lambda_j}]$ 真实给出，因 $x-jv(\lambda_j)=q\lambda_j>0$。第零支取 $N=0$。

特别，取最近整数便将最小值上估为 $\ell_0(x)+C/D_0$。令 $N$ 为任一极小者，$V=N(F)$，$D=\mu\|N\|_{\rm TV}-\alpha V$。有
$$
             \mathcal A_x(N)-\ell_0(x)=
              D+\begin{cases}
                   (V-z)^2/(2q),&V\le x,\\
                    \alpha(V-x)+\alpha^2 q/2,&V>x.
                \end{cases}                                         \tag{6}
$$
从而 $D\le C/D_0,\ |V-z|\le C$，包括 $V>x$ 时由 (6) 给 $q=O(1/D_0)$ 的情形。于是 $\|N\|_{\rm TV}\le C(1+z)$。用[同一个整数的标定 (3)](normal.md#回路只付同一个整数)，得到某个 $|j|\le C(1+z)$，对 $\lambda=\alpha\pm D_0^{-1}$ 均有
$$
              D\ge(\lambda-\alpha)(V-jv_0)-C |j|D_0^{-2}.
$$
故 $|V-jv_0|\le C$，即 $|\delta_j|\le C$。$j$ 必非负。若 $j<0$，由 $\mu\|N\|_{\rm TV}\ge-\alpha V$ 得 $V\ge -D/(2\alpha)$。在标定式取固定的 $\lambda>\alpha$，则 $H(\lambda)<0$，于是
$$
                      D\ge(\lambda-\alpha)V+jH(\lambda)
                           \ge-O(D)+|H(\lambda)|,
$$
与 $D\to0$ 矛盾。

对该 $j$ 用 $\lambda=\lambda_j$ 及平方费用的对偶下盖，
$$
          \mathcal A_x(N)
             \ge jH(\lambda_j)+\lambda_j x-q\lambda_j^2/2 .
$$
每一支已有实际候选，故对极小者必须取等。标定的等号条件迫使 $N=j[\gamma_{\lambda_j}]$。这一步也排除了任意额外小圈，包括绕行数为零的小圈。

## 切换及实际下盖

在 $k v_0\le z\le (k+1)v_0$，对全部剩余的有限候选，(5) 的 $q+jb$ 可换成 $q+kb$，总误差仍为 $O(D_0^{-2})$。除 $k,k+1$ 外，与最近格点的距离平方相比其余都至少大 $v_0^2$。故只有这两支可能最优。由 (5)，$A_k-A_{k+1}$ 的导数为 $v_0/(q+kb)+O(D_0^{-2})$，故该差严格递增，左右端值异号，得到 (2)–(3)。

对胜出的任一 $j$，取
$$
           Y_j=j[\gamma_{\lambda_j}]
                +a_2\lambda_j\operatorname{curl}\operatorname{curl}F .
                                                                    \tag{7}
$$
则 $Y_j(F)=x$。由[单调双弧及整数重数](bridge.md)和[平方平移](quantum.md#两种读数合并)，此邻域代价为 (4) 对应的精确值。把第二项系数略增再撤掉增量即可处理严格尾。$z\le0$ 时仅保留第二项，$\lambda=x/q$。这就证明率的存在及公式。

(7) 还给出条件集中。固定上述任一 $x$，在 $Y_L(F)>x$ 的条件下，与全部胜出者不交的任一闭集均有严格负的长度阶对数上限。确实若 (4) 的约束取等，平方项由 Cauchy 也必须取 (7) 的唯一最小范数代表。用[好率闭集上界](quantum.md)，避开有限个极小者必有固定正费用余量。各胜出者的每一开邻域在该条件下对数除以 $L$ 趋零，由上一段即得。非切换点只有一枚确定极限。切换处不据此认定两支的概率比例。

## 开集之外的几何输入

标定 (2)–(3) 适用于任意光滑嵌入闭线，不涉及单调投影。若另有[当温一荷可见与盒和 (1)](relay.md)，所有 $\gamma_\lambda$ 均可用完整整数流下盖，故可去掉两临界点的要求，甚至可取打结的中心线。在该组条件及 $a_{2,R}\to a_2$ 下，$R,L$ 也可任意同时取限。无磁场条件时，本页对只有一个非退化波峰及波谷的中心线给出完整远尾。
