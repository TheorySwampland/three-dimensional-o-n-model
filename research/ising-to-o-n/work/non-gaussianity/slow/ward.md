# 一座平面给定无向自旋以后的弱端代价

**研究推导，待复核。** 在[全变差小斜率恢复](extension.md)的两轴版本中，让一根磁轴从所读平面转向一根不读的轴。一次 Ward 恒等式迫使给定平面内无向自旋的某个绝对值比有任意大的超调。其分母是一访的真实单位。此处的条件符号图有可能含负边，还没有控制这份超调。

## 固定图

有限零场铁磁单位球面图，$N\ge3$，取三根正交实轴 $X,Z,Y$，都乘 $\sqrt2$。记
$$
             r_i=(\tfrac12(X_i^2-Z_i^2),X_iZ_i),\qquad
             U_i=X_i+\mathrm i Z_i .
$$
给定 $m>0$，$W=W(r)$ 为光滑实函数，记 $(c_i,d_i)=m\nabla_{r_i} W$。任取实磁窗 $f,g$，有
$$
 \begin{aligned}
   \mathbb E W(X_f X_g-Y_fY_g)
          &=m^{-1}\sum_i\mathbb E Y_iY_g X_f (c_i X_i+d_i Z_i),\\
   \mathbb E W(Z_f Z_g-Y_fY_g)
          &=m^{-1}\sum_i\mathbb E Y_iY_g Z_f (d_i X_i-c_i Z_i).
 \end{aligned}                                                       \tag{1}
$$
第一式在全图同时作 $\mathcal R X_i=Y_i,\ \mathcal R Y_i=-X_i$，用 $\mathbb E\mathcal R(W X_fY_g)=0$，第二式改用 $Z,Y$。故两式的右边相加为
$$
          m^{-1}\sum_i \operatorname{Re}\mathbb E
                  (c_i-\mathrm i d_i) Y_i Y_g\,U_i U_f .              \tag{2}
$$
这里 $U_f$ 不取共轭。

记 $\mathcal A$ 为平面外全部真实坐标，并把 $Y$ 轴改读为各处的绝对值。各处平面半径 $l_i=|U_i|$ 已经确定。给定 $\mathcal A$，平面是一张圆周图，与 $Y$ 的符号条件独立。令
$$
         b_i=\mathbb E[Y_i Y_g\mid\mathcal A],\qquad
         a_i=\mathbb E[X_i X_f\mid\mathcal A],\qquad
         \mathcal B=\mathcal A\vee\sigma((r_j)_j).
$$
以下取 $f,g\ge0$，于是 $a_i,b_i\ge0$。给定 $\mathcal B$ 后每个平面自旋只余一个正负号。写 $U_i=l_i n_i\sigma_i$，$n_i$ 是任选的可测单位复数，$n_i^2=2(r_{i,1}+\mathrm i r_{i,2})/l_i^2$，零半径处任取。原边强为 $J_{ij}$ 时，$\sigma$ 是条件零场 Ising 图，耦合为
$$
             \tfrac12 J_{ij} l_i l_j\operatorname{Re}(n_i\bar n_j).
$$
以 $C_{ij}$ 记这张图的条件符号二点，置
$$
            A_i=l_i\sum_j f_j l_j n_j C_{ij}.
$$
则 $\mathbb E[U_i U_f\mid\mathcal B]=n_i A_i$，$\mathbb E[\bar U_i U_f\mid\mathcal B]=\bar n_i A_i$。因而
$$
    \boxed{\quad
       (2)=m^{-1}\sum_i\operatorname{Re}
                   \mathbb E[(c_i-\mathrm i d_i)b_i n_i A_i],
       \qquad
       \mathbb E[\bar n_i A_i\mid\mathcal A]=2a_i .
           \quad}                                                   \tag{3}
$$
这两式不依赖各处的符号选择。末式是先给定整座平面的半径后，沿平面两根轴各读一次二点。

## 三维必要条件

取三维最近邻、固定有限 $N\ge3$、[周期磁化率端点](../../continuity/endpoint.md)、W 及[可积二荷牛顿纪录](../plateau/selector.md)，$m=m_R=R^3b_R$，普通磁窗按 $1/(R^3\sqrt{g_R})$ 缩放。$f,g$ 的母窗仍记作 $f,g$，取任意固定非负光滑紧支非零窗。在任一固定非空有界开盒 $K$ 上，
$$
   \boxed{\qquad
      \lim_R\liminf_{\text{偶周期盒增大}}
             \frac1{m_R}\sum_{i/R\in K}\mathbb E b_i |A_i|
                            =+\infty ,
      \qquad
      \limsup_R\limsup_{\text{偶周期盒增大}}
             \frac1{m_R}\sum_{i/R\in K}\mathbb E b_i a_i<\infty .
         \qquad}                                                    \tag{4}
$$
即使所读平面与 $Y$ 轴恰好用完全部三色，仍有这两条结论。第一条里还可把 $b_i |A_i|$ 改为
$$
           \left|\mathbb E[Y_iY_g U_i U_f
                                    \mid (r_j)_{j/R\in K}]\right| .
                                                                    \tag{5}
$$
该式只需给定盒内的平面二荷，先作条件平均再取模。

取支撑在 $K$ 内的非负非零光滑窗 $v$，令 $p_f=G*f,\ p_g=G*g$。由[两轴恢复 (2)](extension.md#结论)，对每个固定 $\epsilon>0$，有只用 $K$ 内 $r_j$ 的光滑 $W_R$，处处满足 $|(c_i,d_i)|\le\epsilon$。它在格距极限以后的读数可以在二阶均方上任意逼近 $P_X(v)+P_Z(v)$。此处极限里的 $X,Z,Y$ 记独立牛顿高斯场。两份 (1) 的左端相加，在准确恢复时的极限为
$$
   \mathbb E[(P_X(v)+P_Z(v))(X(f)X(g)+Z(f)Z(g)-2Y(f)Y(g))]
                      =2\int v\,p_f p_g>0 .
$$
只要把二阶误差取到充分小，仍有至少 $\int v p_f p_g$ 的下界，由磁四阶矩及 Cauchy 即得。用 (2) 先对盒内观测条件化，得到含 (5) 的和除以 $m_R$ 至少有 $\epsilon^{-1}\int v p_f p_g$ 的下极限。再由 (3) 得第一条 (4)，最后送 $\epsilon\downarrow0$。另一条由
$$
                  \mathbb E b_i a_i=\mathbb E Y_iY_g X_iX_f
$$
直接得出。取非负光滑窗覆盖 $K$，因各项非负，只须估一枚张量窗与两枚磁窗之积，用[联合矩界](../frequency/residual.md#等式)即可。

最后有一个只用两份条件二点的版本。由 (3) 及三角不等式，
$$
 |A_i|\le\operatorname{Re}(\bar n_i A_i)
            +2(\operatorname{Re}(\bar n_i A_i))_-
            +|\operatorname{Im}(\bar n_i A_i)| .
$$
所以 (4) 的第一式中改用后两项之和仍然发散。它们分别是平行投影的负部和垂直投影的模，已经扣掉平面二点的一阶平均。给定平面半径时的 Ginibre 正性并不控制这里给定无向自旋后的两个量。若改成逐点只给定各轴绝对值，则条件符号分别铁磁，但 (2) 中的导数一般还读 $X_j Z_j$ 的符号，不能直接按两张独立铁磁图作这一平均。
