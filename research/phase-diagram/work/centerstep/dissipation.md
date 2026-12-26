# 终点最优输运的矩阵导数估计

**研究推导，待复核。** 在真实有限图上，用[全边读数](fourth.md)。保留普通自由柱及可能接入的两段延长柱，在 $00,11$ 两图中只改两组接入边，其余边即使位于不接入的段内也保留。当一条接入边关闭时，仍生成该边读数，只用独立标准高斯。这样每份读数的空间相同，且四图交比不变。未接入段的配分及高斯化的常数按左右独立相消。以下可允许两份图在 $S_0$ 条边上的作用不同，最大度六，所有边强在 $[0,\beta]$。对上述柱 $S_0=O(S)$。

## 结论

两份读数密度记为 $e^{-V_0},e^{-V_1}$，用平方代价的 Brenier 配对 $x,y=T(x)=\nabla\psi(x)$。写
$$
 U=DT,\qquad C=(U-I)(U+I)^{-1},\qquad
 \delta=x-y,\qquad
 \mathcal D=\mathbb E\operatorname{Tr}(U+U^{-1}-2I).
$$
对标量函数使用下式的二次型及在第一份读数律下对称的扩散算子
$$
 \Gamma(f,g)=\nabla f\cdot U^{-1}\nabla g,\qquad
 \mathscr L f=\operatorname{Tr}(U^{-1}\nabla^2 f)
                                -\nabla V_1(T)\cdot\nabla f .
$$
则
$$
 \boxed{\quad
       \mathbb E\sum_{i,j}\Gamma(C_{ij},C_{ij})
               \le C_0(\mathcal D+\mathbb E|\delta|^2+S_0).
       \quad}                                                       \tag{1}
$$
$C_0$ 只依赖 $\beta,N$，$i,j$ 取全部实读数坐标。左侧还有带谱权的加强式 (5)。按[位移和二阶代价](stiffness.md)，对真柱右侧可用 $\mathcal D+S$ 的固定倍控制。相同论证适用于这里的全图表示。每一距离改动边至少两格的点都有[该文 (7)](stiffness.md#只改变一星的高斯)的条件方差下界，在柱的侧边和未接入段外边只须把六边星换成实际度数的星，每点至少两条真边即可。改动附近用一致位移界。

## 单点结构

定义线性算子 $B_a$，把边读数 $z$ 送至各点的场
$(B_a z)_u=\sum_{e\ni u}\sqrt{\beta_{a,e}}\,z_e$。全图表示给
$$
 V_a(z)=\tfrac12|z|^2-\sum_u\log\Phi_N((B_a z)_u)+\text{常数}.
$$
每个输入、输出分量只与固定个数的邻项有关，单点对数配分的一至三阶导数有界。因此 $M_0=\nabla^2 V_0(x),\ M_1=\nabla^2 V_1(y)$ 满足
$$
 \|M_0\|_{\rm op}+\|M_1\|_{\rm op}\le C_1,\qquad
 \|M_1-M_0\|_{\rm HS}^2\le C_1(|\delta|^2+S_0).                    \tag{2}
$$
每条边的 $|\delta_e|\le4\sqrt\beta$ 仍由[单方向分部](shift.md#最优输运上的一致位移界)得到。又有
$$
       \mathscr L x=-\nabla V_1(y),\qquad
       \mathscr L y=-\nabla V_0(x),\qquad
       \Gamma(\delta_i,\delta_j)=(U+U^{-1}-2I)_{ij}.              \tag{3}
$$
前两式及散度形式
$\mathscr L f=e^{V_0}\operatorname{div}(e^{-V_0}U^{-1}\nabla f)$
都由 $\log\det U=V_1(T)-V_0$ 的一阶微分得到。

## 正的三阶导数项

正光滑读数律在全空间给[光滑微分同胚](../oneaxis/micro.md#固定反对称矩阵)。对上述行列式等式微分两次，得
$$
    \mathscr L U=U M_1 U-M_0+G,\qquad
          G_{ij}=\operatorname{Tr}
              (U^{-1}(\partial_i U) U^{-1}(\partial_j U)).
$$
取
$$
   k(u)=2\log((1+u)/2)-\log u,\qquad
   k'(u)=\frac{u-1}{u(u+1)},\qquad c(u)=u k'(u)=\frac{u-1}{u+1}.
$$
以 $U$ 在所看一点的正交特征基写 $\lambda_i$，$\psi_{iab}$ 为该标架的三阶导数。矩阵迹的二阶链式法则给
$$
\begin{split}
 \mathscr L\operatorname{Tr}k(U)
  &= \operatorname{Tr} k'(U)(U M_1U-M_0) + \mathcal G ,\\
 \mathcal G
  &=\sum_{i,a,b}
   \left[\frac{k'(\lambda_i)}{\lambda_a\lambda_b}
        +\frac{(k')^{[1]}(\lambda_i,\lambda_a)}{\lambda_b}\right]
                                                   |\psi_{iab}|^2  \\
  &=\sum_{i,a,b}
        \frac{2|\psi_{iab}|^2}
               {\lambda_a\lambda_b(1+\lambda_i)(1+\lambda_a)} .
                                                                    \tag{4}
\end{split}
$$
上标 $[1]$ 表示一阶差商，重根按导数取值。最后一步用 $k'(u)+v(k')^{[1]}(u,v)=c^{[1]}(u,v)$。链式法则在这里也可直接分别微分 $\log\det(I+U)$ 和 $\log\det U$ 得到，不要求谱单纯。

因 $(\partial_b C)_{ia}=2\psi_{iab}/[(1+\lambda_i)(1+\lambda_a)]$，可写
$$
      \mathcal G=\sum_{i,a,b}
          \frac{(1+\lambda_i)(1+\lambda_a)}
               {2\lambda_a\lambda_b}|(\partial_b C)_{ia}|^2
           \ \ge\ \tfrac12\sum_{i,a}\Gamma(C_{ia},C_{ia}).        \tag{5}
$$
(4) 右侧第一项为
$$
     \operatorname{Tr}(U+U^{-1}-2I)M_1
                  +\operatorname{Tr} k'(U)(M_1-M_0).
$$
其中第一项的记号表示矩阵乘积取迹。按 (2)，绝对值合计至多为
$C_2(\operatorname{Tr}(U+U^{-1}-2I)+|\delta|^2+S_0)$。对第二项只须把 $k'(\lambda)$ 在 $\lambda\le1/2$ 处用 $\lambda+\lambda^{-1}-2$ 的常数倍控制，其余部分按平方用同一量控制并取 Cauchy。下节给 $\mathbb E\mathscr L\operatorname{Tr}k(U)=0$，即得 (1)。注意在 (4) 的两项三阶导数中，分开估计会丢失较大特征值上的分母。

## 无穷远分部

本节先在固定有限图上证明
$$
       \|U(x)\|_{\rm op}+\|U(x)^{-1}\|_{\rm op}
                                 \le C_{\rm 图}(1+|x|).             \tag{6}
$$
该常数不进入 (1)。下述截面极值论证只需 (2)、光滑性及 $|T(x)-x|\le C_{\rm 图}$。对逆映射亦可同样做。

固定 $x_0$，设 $p_0=T(x_0)$，取截面
$$
  \zeta(x)=1-\psi(x)+\psi(x_0)+p_0\cdot(x-x_0)>0 .
$$
由位移有界，$\psi(x)-|x|^2/2$ 为 Lipschitz 函数。因此截面有界，$|x-x_0|+|T(x)-p_0|\le B_{\rm 图}$，且 $\zeta\le1$。在此截面和单位方向 $v$ 上将
$$
         \zeta^k e^{a|T-p_0|^2/2}\,v^{\mathsf T}Uv
$$
取最大。$a,k$ 为稍后选择的正常数。极大点取 $v=e_1$ 的特征基，$\lambda_1$ 为最大特征值。对 $e_1$ 固定不动，有
$$
 \mathscr L\log U_{11}\ \ge\
   -C_1(\lambda_1+\lambda_1^{-1})
       +\sum_{j>1}\frac{|\psi_{11j}|^2}{\lambda_1^2\lambda_j}.
$$
确实 $G_{11}/\lambda_1$ 中含两次 $(1,j)$ 对，梯度平方扣去一次。又由 (3) 和位移界
$$
 \mathscr L(|T-p_0|^2/2)\ge\operatorname{Tr}U-C_{\rm 图}(1+|x_0|),
 \qquad
 \mathscr L\zeta\ge -C_{\rm 图}(1+|x_0|).
$$
极值的一阶条件给 $\psi_{11j}/\lambda_1=-k\partial_j\zeta/\zeta-a\lambda_j (T-p_0)_j$。于是对 $j>1$，
$$
   \frac{|\psi_{11j}|^2}{\lambda_1^2\lambda_j}
       \ge \frac{k|\partial_j\zeta|^2}{\lambda_j\zeta^2}
                        -\frac{a^2}{k-1}\lambda_j |(T-p_0)_j|^2 .
$$
取 $a>2C_1+2$，再取 $k$ 足够大使 $a^2 B_{\rm 图}^2/(k-1)\le a/2$。在极大点对目标函数的对数用 $\mathscr L$，前面的正项吸收 $j>1$ 的截断梯度代价。剩下
$$
          \lambda_1\le C_{\rm 图}\left[
             (1+|x_0|)/\zeta+1/(\lambda_1\zeta^2)\right].
$$
这给 $\lambda_1\zeta\le C_{\rm 图}(1+|x_0|)$。再把极大值和 $x_0$ 处比较，得到 (6)。

最后取标准紧支截断 $\chi_R(x)$，在半径 $R$ 内为一，$2R$ 外为零。由 (6)，$\operatorname{Tr}k(U)$ 至多按 $\log(2+|x|)$ 增长，$\mathscr L\chi_R$ 在截断环带一致有界。因读数律有高斯尾，
$$
   \mathbb E\chi_R\mathscr L\operatorname{Tr}k(U)
       =\mathbb E(\operatorname{Tr}k(U))\mathscr L\chi_R\longrightarrow0.
$$
(4) 中不含三阶导数的一项已绝对可积，另一项非负。取单调趋一的截断即可完成分部。
