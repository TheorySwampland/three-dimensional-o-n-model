# 看不到相对一访时的两枚真实终点

**研究推导，待复核。** 沿用[相对一访](bulk.md#不需统一可积的前提)的条件。三维最近邻零场，$N=3,4$，偶周期磁化率端点的原温度周期热力学极限，W，宽二荷纪录、严格向外幂和测量区完整的有效图。取同一格盒 $D$，记 $F=\mathbf1_D$，$S_i=z_i/\sqrt{g_s}$，$d\ell=s^{-3}d\#$。下文以集合表示相应槽的指标，省略下标 $s$ 时各个密度仍为当前表上的实际数值。

## 两臂中的一枚

两根非负窗 $U,P$ 都调到 $V_q(U,S_F)=V_q(P,S_F)=1$。记
$$
  h_U(i)=V_q(U,S_i),\quad h_P(i)=V_q(P,S_i),\qquad
  M=\tfrac12\langle z_U z_P\bar S_F^2\rangle_q>0,\qquad
  Q(i,j)=\frac{\langle z_U z_P\bar S_i\bar S_j\rangle_q}{2M},
       \quad m(i)=Q(i,D).
$$
保留两臂质量本身作单位。设
$$
     \lambda_s(i)=\frac{\langle z_U z_P\bar z_i^2\rangle_q}
                              {\alpha b_s M}\longrightarrow0
                    \quad\text{依格胞测度},\qquad \alpha=1/\sqrt2 .
$$
则有一列 $S\subset D$，$\ell(S)\to0$，以及支在 $S$ 上的概率密度 $\eta$，使
$$
 \boxed{\quad
    \|h_U-h_P\|_1\to0,\qquad
    \left\|Q-\tfrac12(h_U\otimes\eta+\eta\otimes h_U)\right\|_1\to0 ,
             \qquad M\to0 .
       \quad}                                                       \tag{1}
$$
因此在实际的共同双桥中，以趋一概率**恰好一条**的真实终点在 $S$。此处不预先指定哪一条。第二项的范数取两处空间均在格点层级的总变差，允许给定其中一个位置再选另一个位置的检验。

### 四标签

令 $h$ 为两根行中的任一根。保留它的正腿，用另一根正腿及三枚负标签 $i,j,k$ 作[三角交换](../../large-charge/labelexchange.md#三角不等式)，非负窗版本用[标签多项式](../../xy-cft/endpoint/groups.md#标签多项式)。得到
$$
    \left|\sqrt{Q(i,j)h(k)}-\sqrt{Q(k,j)h(i)}\right|
                    \le\sqrt{Q(i,k)h(j)} .                          \tag{2}
$$
每一槽也可取非负密度。特别是
$$
           h(i)\le 4m(i),\qquad Q(S,S)\le4m(S)h(S).
$$
第二式取 $i=j=S,\ k=F$。两根行都[一致可积](../frame/adjacent.md#结论)，故任何小体积集合同时承载两个终点的概率都趋零。

按[有界部分的排除](bulk.md#不需统一可积的前提)，可取充分慢趋于无穷的 $L_s$，使
$$
   S=\{m>L_s\},\quad E=D\setminus S,\qquad
                     Q(E,E)\to0 .
$$
$\ell(S)\le1/L_s$，已证 $Q(S,S)\to0$。故 $\tau=Q(E,S)\to1/2$。将 (2) 的 $k$ 槽取为 $E$，平方后在 $i\in E,j\in S$ 上积分，得到
$$
       \int_{E\times S}
        \left|\sqrt{Q(i,j)h(E)}-\sqrt{Q(E,j)h(i)}\right|^2 d\ell^2
                    \le Q(E,E) h(S) .
$$
两根式的二次积分有界，故其平方之差的一次范数趋零。取 $\eta(j)=\mathbf1_S(j)Q(E,j)/\tau$，则 $h(E)\to1$ 给出 (1) 的第二项。分别用两根 $h$ 作此比较，在同一块 $E\times S$ 上去掉共同的 $\eta$，得第一项。最后按[普通指定配对](../larger/ordinary.md#背景与普通响应)，
$$
             2M m(S)\le h_U(S)+h_P(S)\to0 .
$$
由 $m(S)\to1/2$ 得最后一项。尤其若两根弱行在一次范数保持正距离，或双臂相对于两份单臂磁质量之积有正底，则 $\lambda_s$ 在正体积上有正底。

## 四分量的一次切口

加上[真实双臂定价](price.md#结论)的四分量共同纪录条件。记 $A=\int L_D\,d\mu^q_{U,P}$。若 $M\asymp A>0$，且
$$
                     \int L_D^1 L_D^2\,d\Pi=o(A),
$$
则由[集中判据](concentration.md#结论)，上述假设自动满足。此时 $S$ 还满足
$$
       \int L_S\,d\mu^q_{U,P}\gtrsim M,\qquad
        \int(L_S^1+L_S^2)\,d\Pi=o(M).
$$
后式由[带体积的高矩](price.md#终点边缘的一致可积性)和 Hölder。前式用后式、$m(S)\to1/2$ 以及[保留一枚共同负腿 (2)](price.md#一枚共同负腿)。即使在 $M\asymp A$ 下，普通终点与时间切口仍须分别处理。
