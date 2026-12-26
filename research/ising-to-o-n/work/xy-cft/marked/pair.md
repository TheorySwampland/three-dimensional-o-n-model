# 两个任意实背景的逐路磁化差

**有限图推导，待复核。** 取[实向量 Wick](../../continuity/real-wick.md)的有限图和任意整数 $N\ge1$，保持同一组矩阵边、二次项以及标量上界 $J$，只改变向量场。这里把[留一根轴的两端比较 (2)](../../continuity/probe-field.md#一只留一个方向的两端比较)做到没有空轴，并可把几何平均放到每一条路的内部。特别允许两套完整的 XY 边界实场和同一份二维线性报告场。

## 结论

写 $Z_h(p)$ 为把每处作用中的 $s_i$ 换成 $p_i s_i$ 后的配分，$0\le p_i\le1$，记 $R_h(p)=Z_h(p)/Z_h(1)$，$M_i(h)=\langle s_i\rangle_h$。取[标量裸步权](../../continuity/noisy-path.md#一条带削弱参数的路) $dw_{ij}(\gamma)$ 和走完路后剩下的半径表 $p(\gamma)$。对 $h^\pm$ 不作限制，有
$$
 \boxed{\quad
 |M_i(h^+)-M_i(h^-)|
   \le \sum_j |h_j^+-h_j^-|
        \int\sqrt{R_{h^+}(p(\gamma))\,R_{h^-}(p(\gamma))}
                                                   \,dw_{ij}(\gamma).
 \quad}                                                             \tag{1}
$$
于是每项还可放宽成 $|h_j^+-h_j^-|\sqrt{K^\circ_{h^+}(i,j) K^\circ_{h^-}(i,j)}$。普通边上走标记腿只用 $J$，其余矩阵边仍留在余图。裸步展开仍给 $K^\circ_h(i,j)=\int R_h(p)\,dw_{ij}$，因双腿二次项不许承接标记腿，未标记腿则随半径一起缩小。有限图的绝对收敛同[球面极限](../../continuity/real-wick.md#由实高斯回到球面)。

## 只替换一枚正向标记

先用[同篇 (2)](../../continuity/real-wick.md#一个相位)的实矩阵高斯槽记号，$F_\pm=F(b^\pm)>0$，$u$ 是一张实向量表。则
$$
 \frac12\left|\partial_u\log F(b^+)-\partial_u\log F(b^-)\right|
 \le \sum_{a,c}|u_a|\,|b_c^+-b_c^-|
       \sum_{\gamma:a\to c} C_\gamma
         \sqrt{\frac{F_{V(\gamma)}(b^+) F_{V(\gamma)}(b^-)}
                      {F_+ F_-}}.                                    \tag{2}
$$
内和在互异槽上行走，$a=c$ 时只取单槽。采用[相反平移的等范数构造](../separated/finite.md#有限平移的张量式)，允许[各潜在向量的实矩阵系数](../../dimer-hit/color-wick.md#每个潜在向量的不同方向)。令
$$
 P_S^\pm=\lambda(\mathcal W p_S(b^\pm)),\quad
 P^\pm=P_\varnothing^\pm/\sqrt{F_\pm},\qquad
 U^\pm=\lambda(\mathcal W\partial_u p_\varnothing(b^\pm))/\sqrt{F_\pm}.
$$
这里分母不在微分内。对两份归一多项式的和、差用保持实内积的 $\lambda$，即有 $\|P^+\|=\|P^-\|$。在各份实现上对 $P^++P^-$ 和 $P^+-P^-$ 取[逐槽交换不变的双线性型 (7)](../../dimer-hit/color-wick.md#逐槽交换不变的双线性型)，得
$$
 B(P^-,U^+)-B(P^+,U^-)
       =\langle P^+,U^+\rangle-\langle P^-,U^-\rangle .              \tag{3}
$$
右边实部取期望即为 (2) 左端绝对值内之量。用两份张量匹配展开左边。先固定微分在未配槽 $a$ 置入 $u_a$。从这里沿另一份的配对边开始，交替走到一个未配槽 $c$，允许没有边。将这条路上的两份槽交换，路外不动，正好给另一项的配对安排。边张量相同，末槽的另一向量相减后只留下 $\pm(b_c^+-b_c^-)$。两份里面由 $\lambda$ 产生的随机偏移相同，故在该槽消掉。路外的未配槽无须匹配正负号，固定路后它们所属的两份匹配各自完整求和。

因 $\|B\|\le1$，所得项的绝对值至多
$$
   |u_a|\,|b_c^+-b_c^-| C_\gamma
       \frac{\|P_{V(\gamma)}^+\|\,\|P_{V(\gamma)}^-\|}
            {\sqrt{F_+F_-}} .
$$
利用 Cauchy 和 $\lambda$ 保持平方范数的期望得到 (2)。不必对随机 $B$ 取期望。

## 还原路的剩余半径

按[高斯半径逼近 (3)](../../continuity/real-wick.md#由实高斯回到球面)，每点给 $m$ 个槽，$b_a^\pm=(Gh^\pm)_{\pi(a)}/2$。对 $h_i$ 的任意单位实方向用 (2)，包括高斯配分的显式指数，右边是同篇 (3) 中各项将 $F_V/F$ 换成在两场的几何平均，再按 $j$ 乘 $|h_j^+-h_j^-|$ 求和。以下说明其在每对 $i,j$ 上的极限。

把同篇 (3) 写成
$$
    K_{m,h}^\circ(i,j)
         =\sum_\ell a_{m,\ell} R_{m,h}(p_\ell),\qquad
    p_{\ell,x}=\sqrt{1-k_{\ell,x}/m} .                               \tag{4}
$$
这里 $\ell$ 遍历所有槽路，$k_{\ell,x}$ 是 $x$ 上被删的槽数，显式项 $C_{ij}/2$ 用空路计。$R_{m,h}$ 的分子为独立平方半径取形状 $mp_x^2+N/2$、率 $m$ 的 Gamma 律时的配分，分母取全部 $p_x=1$。这是因为删槽后实高斯积分中的幂恰从 $|x|^{2m}$ 改为 $|x|^{2(m-k)}$，配方移动之前与之后的显式高斯指数相同。剩余的系数 $a_{m,\ell}\ge0$ 依赖 $m,J,N$ 和槽路，与 $h$ 无关。两场的几何平均也就只需在 (4) 中替换 $R_{m,h}$。

取测度 $\nu_m=\sum_\ell a_{m,\ell}\delta_{p_\ell}$。任意固定 $h$ 下 $R_{m,h}(p)\to R_h(p)$ 在整立方体上一致。确实每个平方半径距 $p_x^2$ 的二阶误差一致为 $O(1/m)$，固定有限图作用指数的二阶矩由全形状 Gamma 律的固定指数矩一致控制。$R_h$ 有严格正下界。由 (4) 在 $h=0$ 的收敛，$\nu_m$ 总质量有界。

对任意弱聚值 $\nu$，同篇标记核的收敛给
$$
       \int Z_h(p)\,d\nu(p)=
                 \int Z_h(p(\gamma))\,dw_{ij}(\gamma)
                       \qquad\text{对所有实场 }h .
$$
对 $h_x$ 各作任意次 Laplace 算子后取零，得到两边关于 $\prod_x p_x^{2n_x} Z_0(p)$ 的积分相同。因 $Z_0>0$，紧集上的多项式逼近说明 $\nu$ 正是裸路的半径表推前。故在 (4) 用两场几何平均时仍收敛到同一测度上的积分。左端半径逼近传递两点均值，得到 (1)。

## 真实两份边界与共同观测

取零场铁磁图，在 $S$ 上给两套边界 $b^\pm$，其余点读取共同的真实等方差白噪声 $Y$，精度 $\lambda_x$。记 $P_\pm$ 为两个给定边界下的报告律，取共同标准高斯作密度参考。写 $m_i^\pm(Y)$ 为两个后验磁化，$p$ 只在 $S^c$ 中变化，$R_\pm(p)$ 此处表示**未读报告**时的两个边界配分比。给定 $p$ 后，再令 $P_{\pm,p}$ 表在已削弱的图中读取 $\sqrt{\lambda_x}p_x s_x$ 加标准噪声的报告律。对任何 $0\le L(Y)\le1$，
$$
 \begin{aligned}
 &\int L\, |m_i^+-m_i^-| \sqrt{dP_+\,dP_-}\\
 &\qquad\le \sum_{j\notin S}\left|\sum_{b\in S}J_{jb}(b_b^+-b_b^-)\right|
       \int dw_{ij}(\gamma)\,\sqrt{R_+(p)R_-(p)}
       e^{-\sum_x\lambda_x(1-p_x^2)/2}
                  \int L\sqrt{dP_{+,p}\,dP_{-,p}} .
 \end{aligned}                                                       \tag{5}
$$
内侧裸路只走 $S^c$。逐份用高斯似然乘上 (1) 中相应的配分比，分母消去后即得 (5)。因而可在指数费用以外保留**余图上两报告律的亲和度**。在 $L=1$ 并将亲和度放宽到一后，任意联合法给 $b^\pm$，只要两个边缘都为真边界律，即可用算术平均消去几何平均，去掉边界差的方向后上界只剩零场中不碰 $S$ 的路乘上 $2\sum_{b\in S}J_{jb}$ 及同一指数费用。这里无需指定两份边界独立，也无需对其中任一份加场插值。
