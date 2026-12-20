# 局部折叠交比接近磁化平方时的多点限制

在[冻结外部振幅的设定](fold.md)下，对每点取
$$
         f_i=r_iP_X(\sigma_i),\qquad g_i=u_iP_Y(\tau_i),
                    \qquad q_i=f_i g_i .
$$
这三个非负函数只读全格振幅。$P_X,P_Y$ 指冻结后的正边界极限。$K_{ij}=\pi(X_iX_j)$ 是普通 XY 参考态的单分量二点。记 $m_n^+$ 为普通 XY 盒 $Q_n$ 的全对齐边界中心磁化。

对一个奇数长度的带编号点表 $I=(x_1,\ldots,x_{2k+1})$，定义
$$
   \mathcal W_K(I)=
     \sum_{a=1}^{2k+1}\ \sum_{\substack{\mathcal P\ \text{配对}\\
                           \text{去掉编号 }a}}
           \prod_{\{b,c\}\in\mathcal P} K_{x_bx_c},\qquad
   c_k=\binom{2k+2}{k+1}4^{-k-1}.
$$
空配对给一，允许点位重复。

## 定理

令
$$
                 B=\limsup_n \frac{R(Q_n)}{(m_{\lfloor n/2\rfloor}^+)^2}
$$
为同一份外部振幅与符号尾样本上的量。则几乎处处，对任意两张奇数点表 $I,J$，长度分别为 $2k+1,2l+1$，都有
$$
   \boxed{\qquad
      B\,\eta\!\left(\prod_{x\in I} f_x\prod_{y\in J}g_y\right)
       \le \frac{\mathcal W_K(I)\mathcal W_K(J)}{4c_k c_l}.
   \qquad}                                                         \tag{1}
$$
两表可以重合，也可以完全分离。$B$ 实际为确定常数，因为每个 $R(Q_n)$ 只读 $\mathcal G_{Q_n}$，而这些域的交平凡。

**证明。** 用 $F=\prod_I f_x$、$H=\prod_J g_y$ 代替[局部交比](fold.md#局部交比)中的两个单点函数。它们分别递增和递减，故
$$
 R(Q_n)\eta(FH\mid\mathcal G_{Q_n})
        \le\lambda_{+0}^{Q_n}(F)\lambda_{0+}^{Q_n}(H).
$$
给定振幅，在第一项中第一色取正边界 Ising 核。由 Griffiths 逐次拆出单个符号，符号乘积的期望至少为各单点期望的积。故第一项至多为重建律中 $\prod_I X_x$ 的期望。给定盒外自旋，用 $X=(e^{\mathrm i\theta}+e^{-\mathrm i\theta})/2$ 展开，由[任意电荷与全对齐比较](../../continuity/order.md#正边界的极端性与四单位电荷)，进一步至多为普通 XY 全对齐盒中同一个乘积的期望。第二项对 $Y$ 同理。

把全对齐外角收缩为一个自由旋转的鬼点 $o$，记新图的零场律为 $\rho_n$。这个图的共同转角取均匀分布，减去鬼点角后就是全对齐律。将 $X_o\prod_I X_x$ 在共同转角下展开。奇数个横向坐标的项平均为零。偶数个横向坐标时，系数非负，且其余固定全对齐律的混色矩非负，因为给定振幅后是两组场非负的独立 Ising 系统。只取全纵向那一项便得
$$
         c_k\left\langle\prod_I X_x\right\rangle_+
                \le\rho_n\!\left(X_o\prod_I X_x\right).
$$
下标 $+$ 表示全对齐盒，系数 $c_k$ 为共同转角余弦的 $2k+2$ 次矩。

零场图上单轴 Wick 上界可由全局旋转直接得到。按 $Y'=X,X'=-Y$ 对 $Y_o\prod_I X_x$ 分部积分，
$$
 \rho_n\!\left(X_o\prod_I X_x\right)
    =\sum_{a=1}^{2k+1}
       \rho_n\!\left(Y_oY_{x_a}\prod_{b\ne a} X_{x_b}\right).
$$
每项至多为 $\rho_n(Y_oY_{x_a})$ 与余下单轴矩之积。这是因为给定所有点的 $X$ 幅度后两组符号独立，两组偶乘积的条件均值由 Griffiths 分别递增和递减，振幅满足 FKG 格条件。对余下的单轴矩重复，得到上界
$$
 \rho_n\!\left(X_o\prod_I X_x\right)
   \le \max_{a}\rho_n(Y_oY_{x_a})\ \mathcal W_{K^{(n)}}(I),
 \qquad K^{(n)}_{xy}=\rho_n(X_x X_y).
$$
当 $I$ 支在 $Q_{\lfloor n/2\rfloor}$ 时，最大项至多为 $m_{\lfloor n/2\rfloor}^+/2$。实际上它是对应点的全对齐磁化的一半，再用以该点为中心的子盒作比较。对固定位置，$K^{(n)}_{xy}\to K_{xy}$。第二色重复同一估计，左侧条件期望按逆鞅收敛到 $\eta(FH)>0$，即得 (1)。

## 同一位置上的两个响应

若 $B>0$，则振幅环境中的两色响应同时受到空间矩限制。对任意非负有限支撑权 $w$，记
$$
         U(w)=\sum_x w_x q_x,\qquad
         V(w)=\sum_{x,y}w_xw_y K_{xy}^2 .
$$
取 $I=J$ 并对所有 $2k+1$ 个编号独立按 $w$ 求和，有
$$
       B\,\eta\big(U(w)^{2k+1}\big)
         \le \frac{[(2k+1)!!]^2}{4c_k^2}\,\|w\|_1\, V(w)^k .
$$
确实和式中的平方至多为项数乘各项平方和，而每个配对的平方正按 $V$ 分解。若多留一个固定点 $a$ 不求和，改在其余 $2k$ 个编号上求和，则
$$
   B\,\eta\big(q_a U(w)^{2k}\big)
     \le \frac{[(2k+1)!!]^2}{4c_k^2}
        \max\!\left(V(w)^k,\quad
             \|w\|_1\sum_x w_xK_{ax}^2\, V(w)^{k-1}\right)
                    \qquad(k\ge1).                                 \tag{2}
$$
此处只需区分固定标签是否单独留下。

特别令 $w=\mathbf1_{Q_b}$，$a=0$。由[参考态的点态上界](../../continuity/maximal.md)，$K_{xy}\le C/(1+|x-y|)$。于是 $V(w)\le C b^4$，第二项的前因子亦至多为 $C b^4$。因 $c_k^{-2}\le C(k+1)$，$[(2k+1)!!]^2/(2k)!\le C(k+1)^2$，对某个 $\lambda>0$ 有
$$
       \sup_{b\ge1}\eta\left[
             q_0\exp\left(\lambda b^{-2}\sum_{x\in Q_b}q_x\right)
                             \right]<\infty .                       \tag{3}
$$
只要用 $e^u\le2\cosh u$ 于 $u\ge0$ 再逐项求和。

由于 $q_0>0$ 几乎处处，$q_0\,d\eta$ 与 $d\eta$ 等价。因此 $b^{-2}\sum_{Q_b}q_x$ 在原态下依概率一致紧。在二进尺度上再用 (3) 和 Borel–Cantelli，靠非负性填入中间尺度，得到
$$
                   \sum_{x\in Q_b}q_x
                    =O\big(b^2\log\log(3+b)\big)
                  \qquad\eta\text{ 几乎处处}.
$$
这里未把 (3) 的指数矩直接从加权律移到原律。若上述紧性或几乎处处结论失败，便迫使 $R(Q_n)=o((m_{\lfloor n/2\rfloor}^+)^2)$。即使交比衰减更快，本页也没有排除异态。
