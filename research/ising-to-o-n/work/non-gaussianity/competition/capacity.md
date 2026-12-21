# 一条普通开迹造成的响应损失与容量

沿用[同窗单泡下界](bubble.md)的有限图、$f,m,V$ 及测度 $R$。取固定 $1/2<\theta<1$。设 $r$ 是一条普通 $f\to f$ 开迹的最终剩余半径，$m(r)=r G^r(r f)$，这里 $r$ 作为乘子逐坐标作用。对顶点集 $A$ 定义正容量
$$
 C_m(A)=\sup_{g\ge0,\ \operatorname{supp}g\subseteq A}
           \frac{(g^\mathsf T m)^2}{g^\mathsf T Gg}.
$$
零测试给零。由 $m=Gf$ 和 Cauchy–Schwarz，$C_m(A)\le V$。置
$$
 A_r=\{x:m_x(r)\le\theta m_x\},\qquad
 L_r=\sup_{g\ge0}\frac{[g^\mathsf T(m-m(r))]^2}{g^\mathsf T Gg}.
$$
给定首迹及时间，$H_\sigma$ 为[条件混合命中](stop.md#剩余响应与混合命中)的质量。

## 定量下界

任意确定性标记窗 $D$ 及支撑在 $D$ 的非负权 $w$ 满足
$$
 \boxed{\quad
 \frac{\theta}{8}\left(1-\frac1{2\theta}\right)^2
 \frac{\left(\sum_x w_xm_x^4\right)^2}
      {\sum_{x,z}w_xw_zm_x^2m_z^2G_{xz}^2}
 \le R[C_m(A_r\cap D)] .
 \quad}                                                            \tag{1}
$$
逐条轨道还有
$$
 (1-\theta)^2 C_m(A_r)\le L_r\le 32H_\sigma,\qquad L_r\le V.         \tag{2}
$$
特别地，(1) 不用重配第二条开迹。这里 $R$ 未归一化，$R[1]=V$。

证明 (1) 时仍取[极小权](bubble.md#先选权)，使分子为一、分母为 $E$。令 $g_x=w_xm_xX_x$，$X_x$ 为[停时标记](stop.md)，故 $g$ 支撑在 $A_r\cap D$。由一访和[较早停时的行和界](bubble.md#在较早停时用势的极大值原理)分别有
$$
 \begin{aligned}
 R[g^\mathsf Tm]&\ge1-1/(2\theta),\\
 R[g^\mathsf T Gg]
 &\le 2\sum_x w_x m_x^2\sum_z w_zm_z^2 G_{xz}B_{xz}
 \le 8E/\theta .
 \end{aligned}
$$
用 $g^\mathsf Tm\le\sqrt{C_m(A_r\cap D)}\sqrt{g^\mathsf T Gg}$ 及 Cauchy–Schwarz 即得。

(2) 左端按 $A_r$ 的定义成立，$L_r\le V$ 由 $0\le m-m(r)\le m$。上界用[共同披露](stop.md#剩余响应与混合命中)中的 $U,U'$，取 $Y=\sum_x (g_x/m_x)\mathbf1_{x\in\gamma}$。则
$$
 \begin{aligned}
 g^\mathsf T(m-m(r))
 &\le\sum_x \frac{g_x}{m_x}(m_x^2-m_x(r)^2)
 \le 2\int Y U|U-U'|\,d\lambda,\\
 \int Y^2U^2\,d\lambda
 &\le 4g^\mathsf T Gg .
 \end{aligned}
$$
再用 $\|U-U'\|^2\le2H_\sigma$ 即得。

## 高斯反设下的稀疏集合

仍在同一有限图，$M=\sum f_i z_i$。删去普通链后，第二条普通链在剩余图上的总质量给出
$$
 R[f^\mathsf T(m-m(r))]
     = V^2-\tfrac12\langle |M|^4\rangle
     =-\tfrac43\kappa_4(\Re M).                                    \tag{3}
$$
第一式从两正两负四个外腿中固定一条正腿所接的负腿，在同窗求和后两种选择等权，余图给 $f^\mathsf Tm(r)$。第二式用旋转不变性。于是
$$
 (1-\theta)R\left[\sum_{x\in A_r} f_xm_x\right]
       \le -\tfrac43\kappa_4(\Re M).
$$

例如取[三维自由盒](bubble.md#三维临界自由盒的后果)与 $f=\mathbf1_{Q_R}$，$D=Q_{\lfloor R/2\rfloor}$。假定沿一列半径 $B_R\lesssim X_R^2/R^3$ 且方差规范的该窗四阶累积量趋零。每个半径先取足够大的外盒，使所用的有限测试矩及二点比较趋近全空间读数。以下概率均按普通链测度除以总质量。则有常数 $c>0$ 使
$$
 \Pr(C_m(A_r\cap D)\ge cV)\ge c,\qquad
 |A_r\cap D|/R^3\longrightarrow0 \quad\text{依概率}.
$$
确实第一式由 (1) 和 $C_m\le V$，第二式由 (3) 及 $m_x\asymp X_R$ 于 $D$。因此有正概率在一个体积分数消失的集合上损失固定比例的响应，而这个集合的正容量仍与整个窗同阶。这里集合由所有点的终态响应定义，未要求它包含在首迹的访问集内。排除这个情形即可在有平方泡图上界的列上得到四阶缺口，尚无无条件排除。

[独立双抽样](independent.md)还给出同一个点同时属于两个终态损失集合的概率下界，并在标记区与磁窗分离时抽出一条普通桥。
