# 同一三次多项式的近临界集合覆盖长弧

**原格研究推导，待复核。** C204 取 [C203](frozen.md#结论) 的 $\kappa,\mathscr R,H,\mathcal O,Y_j,\lambda_{O,i},\beta_{O,i}$。将 $\kappa$ 预取充分小，允许各固定的上游正幂大于 $10\kappa$。$\Phi$ 为磁点坐标函数，$\mathcal G_\ell$ 为 [C197 的步长度量](tilt.md#原函数用相同步长的配对)，$\Lambda=A_{\rm m}^{-1}D\Phi(x^\sharp)$。用
$$
      \widetilde x_j=
      \begin{cases}
       \widehat x_j,&j\text{ 是第二种内点且 }a_j\ge a^{1+\kappa/4},\\
       x_j^\sharp,&\text{其余},
      \end{cases}
               \qquad X_j=\Lambda_i(\widetilde x_j-\widetilde x_i).
$$
第一种取值所在的位置，称为保留位置。$i$ 必保留。在磁空间令
$$
       p(X)=\ell^{-1}\Lambda_i^{-\mathsf T}
                     (\mathcal G_\ell\widetilde F)
                         (\widetilde x_i+\Lambda_i^{-1}X),\qquad
        P_{\rm m}^\circ(X)=
                   \int_0^1\langle [p]_2(tX),X\rangle\,dt
$$
其中 $[p]_2$ 是在零的二阶 Taylor 多项式。$p$ 可要求三阶导数共同有界。记 $\mathcal T_i=\mathcal T(Z_i)$。

## 结论

在每个固定 $B$ 的 $I_i(B)$ 上，以磁空间与 $H$ 为变量的同一三次多项式
$$
      P(X,Y)=P_{\rm m}^\circ(X)
           -\frac12\sum_{O\in\mathcal O}
                      \big(\lambda_{O,i}-\beta_{O,i}(X)\big)Y_O^2
                           +\frac16\mathcal T_i(Y,Y,Y)
$$
满足
$$
 \boxed{\begin{aligned}
         |X_j-X^0(t_j)|&\le C_B\mathscr R^2,\qquad
                      |\nabla P(X_j,Y_j)|\le C_B a^{2+\kappa/2}.
 \end{aligned}}                                                     \tag{1}
$$
第二个上盖还适用于把样本点依次用直线段连接的所有位置。$X^0$ 为 C203 的真实磁速度积分。从这一个多项式即可看出，对较短但仍长于活动的弧 $d_b(i,j)\le B a^{1-\kappa/4}$，有
$$
 \boxed{\quad
    P_{\rm m}^\circ(X_j)
        =\tfrac1{12}\big(\mathcal T_i(Y_j,Y_j,Y_j)
                              -\mathcal T_i(Y_i,Y_i,Y_i)\big)
                              +O_B(a^{3+\kappa/4}).
          \quad}                                                    \tag{2}
$$
若磁漂移恒零，$P_{\rm m}^\circ$ 恒零，于是该段上活动的三点立方值恒定至严格高于三次的余量。

## 磁净位移及端点残差

首先，由 [C202 (2)](envelope.md#在实际长弧上的读法) 及 $A_{\rm x}(\Pi Z)=0$，在整条弧上有 $\|A_{\rm x}\|\le C a$。按[实际表微分](../extended/flow.md#结论)，
$$
       \Lambda(t)(x^\sharp)'(t)= V_{\rm m}+O(a w)+\mathrm{tail}.
$$
这里 $\Lambda(t)$ 在共用的小球内有界可逆，因为在基点可逆。$\Lambda'=O(w)$。整弧积分，另计有修正的端点与原坐标差 $O(a^2)$，得 (1) 首项。换回 $X_j$ 后，$\nabla_Y P$ 的上盖已由 [C203 (2)](frozen.md#结论) 给出，费用 $O_B(a\mathscr R^2)$。

在保留位置，由 C197 (1) 和步长配对，
$$
     p(X_j)=-\tfrac12 P_{\rm m}\mathcal T_i(Y_j,Y_j)
                                  +O_B(a^{2+\kappa/2}).
                                                                    \tag{3}
$$
这里右侧 $P_{\rm m}$ 是通常的磁投影。实际先用自己的 $\Lambda_j$，再将外端换至 $\Lambda_i$，差为 $O_B(\mathscr R)$ 乘 $O(a^2)$。在此位置 $Y_j-h_j=O(a^{2-\kappa})$。由 C201 速度上盖、上游配对幂和实际张量变化得到 (3)。

其余位置 $Y_j=0$。若为第二种内点，用 [C136 (7)](joint.md#按实际幅度归一) 得 $|f(x^\sharp_j)|\le C(w_j+a_j^2)\le C a^{2+\kappa/2}$。若为第一种内点，$r_j^\beta=o(a^{2+\kappa})$，故 [C136 (6)](joint.md#先用上盖) 直接足够。非内点若没有 $\bar e$，仍有 $w_j\le r_j^{\gamma+\eta}$，$r_j\le C m_j^{-1/\delta_0}$，可取 $d=\max(r_j,m_j^{-1/\delta_0})$ 在 [Ca7](../calibration/common.md#固定坐标) 和 [C136 的粗计算](joint.md#先用上盖) 中直接使用。此时 $f(x_j^\sharp)$ 甚至小于 $a$ 的任一预定大幂，$\delta_0$ 预先足够小。由 $|\widetilde F|\le C |f|$ 得 (3)。对 $O\ne O'$，$\mathcal T_i(u,e_O,e_{O'})=O(a)|u|$，因为是非中性点词。故将 (3) 中的双线性式只留磁输入所保荷的同轨道项，恰给 $\beta_{O,i}$。

## 只沿所走割线使用反对称上盖

令 $X=X_j$。用 $|X|\lesssim_B\mathscr R$ 及 $\widetilde F$ 的二阶有界，两端 (3) 给沿割线 $0\le t\le1$
$$
            |\widetilde F(\widetilde x_i+t\Lambda_i^{-1}X)|
                                           \lesssim_B \mathscr R^2 .
$$
由 [C189 的主化论证](metric.md#对主化的不同重数同时相除) 对 $\mathcal G_\ell$ 的版本，有 $\|\operatorname{skew}D p(tX)\|\lesssim_B\mathscr R^2$。注意使用 $|f|\lesssim|\widetilde F|$ 的反向。按 Taylor，同一式对 $D[p]_2$ 成立。直接求径向积分的导数得
$$
   \nabla P_{\rm m}^\circ(X)-[p]_2(X)
      =\int_0^1 t\,\big(D[p]_2(tX)^\mathsf T-D[p]_2(tX)\big)X\,dt .
$$
所以此差和 $[p]_2(X)-p(X)$ 均为 $O_B(\mathscr R^3)$。因为 $3-3\kappa>2+\kappa/2$，由 (3) 证得 $\nabla_X P$ 的上盖。这里没有在任意大小为 $\mathscr R$ 的方向上要求实际漂移已经达到二次。

## 从离散点到势值

相邻两样本的 $X$ 相差 $O(a^2)$，$Y$ 相差 $O(a^{1+\kappa/4})$，后者由 C203、$h'=O(w)+\mathrm{tail}$ 得出。$\nabla P$ 为二次式，二次系数有共同上界。每条弦上它与两端值的线性插值相差至多常数倍弦长平方，故全线段保有 (1) 中的上盖。并未对很多次小量取时间和。

在直径 $C_B a^{1-\kappa/4}$ 的闭球内，考虑 $|\nabla P|\le C'_B a^{2+\kappa/2}$。这批紧集是统一有限维的半代数族，次数有界。两个给定位置若在同一连通分量，存在长度至多 $C_B a^{1-\kappa/4}$ 的路连起它们，按 [C185 的统一路径](radial.md#排除指向中心的梯度) 在参数中标出两个端点，取可定义路径的有限族，以各坐标的单调段数支付。这里可把不同的 $\mathcal O$ 分开，只有有限种。所问采样在该球内由上面的弦连通。用梯度上盖沿短路积分，得
$$
              |P(X_j,Y_j)-P(0,Y_i)|\le C_B a^{3+\kappa/4}.
$$
由 $\nabla_Y P$ 与 $Y_j$ 配对，
$$
              P(X_j,Y_j)=P_{\rm m}^\circ(X_j)
                        -\tfrac1{12}\mathcal T_i(Y_j,Y_j,Y_j)
                                  +O_B(a^{3+\kappa/2}).
$$
中心相同，得到 (2)。
