# 正场边界斜率可以直接用有限环面的单个能量层检验

研究推导，待复核。用[正场边界](gate.md)的两强度模型，三、四分量，$u=0$，被动场 $0<h\le1$，活动场为零。$J=[a,b]$ 为任意正紧逆温段。所有测试都在未加活动场的偶立方周期上。取
$$
             B_L(\gamma,\kappa,h)
                      =E\left|V^{-1}\sum_x P_x\right|^2 .
$$
为免混淆，以下先固定充分小的 $h>0$，记 $A=A_h,Q=Q_h$。此页直至最后应用均不假设 (A)。

## 有限盒的位移

取足够大的固定 $\Gamma>b$。当 $\alpha>0$ 足够小且 $L$ 足够大时，从 $\kappa$ 到 $\Gamma$ 有唯一 $A_L(y,\kappa)$ 满足
$$
                     B_L(A_L,\kappa,h)=y,\qquad
                             \alpha\le y\le2\alpha .
$$
在 $\gamma=\kappa$ 有 $B_L\le 2/(h V)$，由真实横向 Ward 式。上端先取充分大低温点 $\Gamma_0>b$，在 $\kappa\le b$ 时 $\mathcal M(\Gamma_0,\kappa,0,h)$ 一致有正底，对小 $h$ 用[有序点附近的剖面](profile.md)或[右邻撤场](../stream/front.md#已有活动磁化时的定量撤场)再加被动单调性。故由[固定区间的平均下界](../stream/front.md#已有活动磁化时的定量撤场)，在 $\Gamma>\Gamma_0$ 的 $B_L$ 也有一致正底。具体是先在 $\kappa=b$ 的活动键中间段用该文 (2)，将有限盒局部平方的非零频率余量用任意大的固定盒消除，再用两种单调性。$\partial_\gamma B_L>0$，因活动协方差逐项非负且有真边自身的正方差。故逆函数光滑，且
$$
      \partial_\kappa A_L
                 =-\frac{\partial_\kappa B_L}{\partial_\gamma B_L},
            \qquad 0\le\partial_\kappa A_L\le C_h                   \tag{1}
$$
由[两侧真响应](../stream/cone.md#真响应)和[有场反向](../stream/response.md#被动场固定为正时四分量的反向比较只损截断次数)，常数可取 $C D(h)$，$D(h)$ 见[上界 (2)](gate.md#左侧与右侧)。

对这一顺序的极限，有
$$
  \lim_{\alpha\downarrow0}\limsup_{L\to\infty}
        \sup_{\kappa\in J,\ y\in[\alpha,2\alpha]}
                                 |A_L(y,\kappa)-A(\kappa)|=0 .      \tag{2}
$$
先在固定 $\kappa$，任一 $\gamma<A(\kappa)$ 的 $B_L\to0$，由[零模压强上界](../stream/transfer.md#先在零场积分)。任一 $\gamma>A(\kappa)$ 则先选两者之间一个有序活动点，按上端同一证明有 $\liminf B_L>0$。因而固定 $\kappa$ 的逆函数在给定两次极限中收敛，对 $y$ 一致。有限网格与 (1) 即得 (2)。这里不要求 $A$ 对应的相变连续。也不允许在固定 $L$ 时先将 $\alpha$ 送到零。

## 一侧能量的积分

对 $\psi\in C(J)$，有精确的有号极限
$$
 \begin{split}
   \int_J\psi(\kappa)(\partial_\kappa A-1)\,d\kappa
       =\lim_{\alpha\downarrow0}\lim_{L\to\infty}
       \frac1\alpha\int_J\int_{\kappa}^{\Gamma}
             \psi(\kappa)\mathbf1_{\{\alpha<B_L<2\alpha\}}
                     [-(\partial_\kappa+\partial_\gamma)B_L]\,
                                    d\gamma d\kappa .               \tag{3}
 \end{split}
$$
这里内极限可分别取上极限和下极限，外极限后相同。将 $\gamma$ 换为 $y$，再用 (1) 和 (2) 的弱导数收敛即得。$\psi$ 也可换为连续的 $\psi(\kappa,\gamma)$，左侧代入 $\gamma=A(\kappa)$。有限范围足够，因 $Q\ge h/6$，在末端的位移上可取任何关于 $(\gamma-\kappa)^{-1}$ 的连续权。

于是
$$
 \boxed{\quad
 \mathcal P_h[J]\le
   \liminf_{\alpha\downarrow0}\liminf_{L\to\infty}
       \frac1\alpha\int_J\int_\kappa^\Gamma
        \mathbf1_{\{\alpha<B_L<2\alpha\}}
        \frac{[-(\partial_\kappa+\partial_\gamma)B_L]_+}{\gamma-\kappa}
                                       \,d\gamma d\kappa .
        \quad}                                                      \tag{4}
$$
确实在 (3) 中取任意 $0\le\psi_0(\kappa)\le1$ 的连续函数乘 $1/(\gamma-\kappa)$，先在左端取上确界得到正部，右端则由 (4) 右侧支付。该层内
$$
      (\partial_\kappa+\partial_\gamma)B_L
          =\operatorname{Cov}\left(\left|V^{-1}\sum P_x\right|^2,
                                   \sum_{ij}s_i\cdot s_j\right)
$$
是两块实际普通键同时增加的响应，仍保留外加的弱轴实场。由[退序和可和点的必要条件](gate.md#两段不同的检验)，一个统一有界的右端就能在 (A) 下同时排除两类问题。

## 对单向检验的充分形式

给定 $h$，若[检验 (5)](gate.md#一个同时覆盖全部情形的充分条件)中的 $w_h,c,C,\eta$ 满足，对任意非负连续 $\varphi$ 紧支于 $J^\circ\times(Ch,1)$，有
$$
 \begin{split}
 \limsup_{\alpha\downarrow0}\limsup_{L\to\infty}
   \frac1\alpha\int_J\int_\kappa^\Gamma
   &\mathbf1_{\{\alpha<B_L<2\alpha\}}\,
           \varphi(\kappa,\gamma-\kappa)\\
   {}\cdot\big\{&-(\partial_\kappa+\partial_\gamma)B_L+
        [c(\gamma-\kappa)^{1-\eta}
                    -w_h(\kappa)(\gamma-\kappa)]\partial_\gamma B_L\big\}
                                      \,d\gamma d\kappa\le0 ,
 \end{split}                                                       \tag{5}
$$
则该页 (5) 成立。第一项用 (3)，其余直接换元及支配收敛，$w_h\in L^1$ 足够。因而只须在真实环面响应的一层、在这一顺序的极限上检验。这里没有证明 (4) 右侧有界或本页 (5) 的符号。
