# 原点耗时超过给定比例时的真实得分方向

研究推导，待复核。沿用[原点访问部分](arrival.md)的三维单条路，$x=-y=R\mathbf e_1$，$u,w$ 分别是原点、$y$ 耗时比例。$g(w)$ 取任意首达门槛或 $w$ 本身。$\mathfrak d_g$ 是按 $g$ 乘权归一后减去原均值。$P=P_0(Q)$ 取整条路结束时的真实得分，$P_*=P_0(q\mathbf1)$，$q=\beta/2,\ \alpha=N/2$。以下阈值 $t$ 施加于原点，独立于 $y$ 处门槛。

## 结论

在普通实配对图上写 $e=\mathbb E V$，$p_l=\Pr(L=l)$，$e_l=\mathbb E(V\mid L=l)$。则对任意有序紧区间，全部 $0\le t<1$ 一致有
$$
  \boxed{\begin{aligned}
   q\,\mathfrak d_g[\mathbf1_{\{u>t\}}(P-P_*)]
       &=\frac{\mathcal F(t)}{\pi\rho R}
                            +O(R^{-1-\epsilon}(1-t)^{\alpha-1}),\\
   \mathcal F(t)
       &=\sum_{l\ge1} l p_l (1-t)^{\alpha+l-2}
           \left[(1-t)(e_l-e)+(\alpha+l-1)t\right] .
  \end{aligned}}                                                      \tag{1}
$$
在任意正紧温区中，靠近零磁化集合的有序点上有下表所列的严格正号，取 $\kappa$ 为预先指定的固定数。
$$
 \begin{array}{c|c}
       N & \mathcal F(t)\ge c_\kappa\,\eta(1-t)^{\alpha-1}
                                \quad(\kappa\le t<1)\\ \hline
       3 & \kappa=0\\
       4 & \kappa>1/5\\
       N\ge5 & \kappa>2/(N+2)
 \end{array}                                                         \tag{2}
$$
特别三分量允许用任意非负非降函数 $f(u)$，$f(0)=0$，作为真实得分差的附加权。可先对有界函数使用层析积分，或要求 $\int (1-t)^{\alpha-1}df(t)<\infty$。任意 $N$ 均可统一取 $\kappa>2/7$，温区的允许邻域可依赖 $N,\kappa$。大 $R$ 时的符号先固定有序温度，未给全邻域统一的距离下界。

## 门槛的边界项

固定有限图，$V^\circ$ 为含指定路径的普通半度并计原点场端。原点时间的绝对门槛固定为 $t q$ 而作热导数，改为比例时间积分后会改变门槛，因此[原点半度 (4)](arrival.md#访问的原点标记)应改为
$$
 \begin{aligned}
      q\mathbb E_x\big[\mathbf1_{\{u>t\}}g(w)P\big]
          &=\mathbb E_x\big[(\alpha-1+V^\circ)
                                    \mathbf1_{\{u>t\}}g(w)\big]
                    + t\,D_g(t),\\
             D_g(t)\,dt&=\mathbb E_x[\mathbf1_{\{u\in dt\}}g(w)]
                                          \qquad (0<t<1).
 \end{aligned}                                                       \tag{3}
$$
具体地，将所有原点时间改成比例后，原点初始预算为 $r$ 时的门槛为 $tq/r$，对 $r$ 在 $q$ 处微分并乘 $q$，得到正的 $tD_g(t)$。对绝对时间直接微分时，导数只打到 $H(Q)$。给定步列为 Beta 密度的有限混合或绝对收敛和，固定内部门槛可直接微分。$t=0$ 时用无边界项版本。

对 (3) 分别取 $g$ 和常数一，再除相应总质量。用[原点保留星标记的密度 (5)](arrival.md#访问的原点标记)，乘权前后之差在原点正比例上的密度主项是 $d\lambda/(\pi\rho R)$，带 $V^\circ$ 时将 $p_l$ 换成 $p_l e_l$。故 (1) 成立，误差的门槛因子来自密度项，尾积分误差还多一幂 $1-t$。

对 (1) 从零至一积分，得到[按耗时分开的正系数 (2)](arrival.md#结论)，且 $g$ 不再限于 $w$。确实
$$
       \int_0^1\mathcal F(t)\,dt
              =\sum_{l\ge1}\frac{l p_l}{\alpha+l}(1+e_l-e)
              =d-(\alpha-1+e)a .
                                                                    \tag{4}
$$
最后等号也可直接用普通图给定 $V,L$ 时的全部通场路时间均值 $L/(\alpha+L)$。理由是[返回段依次插回](score.md#不用环境比较的耗时)时只需给定返回段数，尚未指定原点内部配对。给定完整图时，同一时间均值是通场路的总访问数除以 $\alpha+V$。因此 $\sum_l (\alpha+e_l) l p_l/(\alpha+l)=d$。

## 只留下可能的小比例

在正紧温区中趋于零磁化，$\Pr(L\ge2)\lesssim p_1 m^2$，$\eta\sim p_1\asymp a$，见[扩散速度的比较](speed.md#任意尺度的上界)及[同号荷上尾](../rigidity/visit.md#每个次数的下界与相对误差)。另有 $a\ge m^4$，用[两次谐波下界](../thermal/edge.md#先在有限周期图作幂变换)。$V$ 有一致任意指数矩。故
$$
        \mathbb E[V\mathbf1_{\{L\ge2\}}]=o(a).
$$
例如用 Hölder 的 $p>3$ 阶矩即可，因为 $(a m^2)^{1-1/p}/a\le C m^{2-6/p}$。由 (4) 和该文的正系数下界得
$$
       e_1-e\ge
           \begin{cases}
                   -1/2-o(1),&N=3,4,\\
                   -1-o(1),&N\ge5 .
           \end{cases}
$$
此处用了 $a=p_1/(\alpha+1)+o(a)$。在 (1) 中 $l\ge2$ 各项的负部至多 $C\sum_{l\ge2} l p_l(1-t)^{\alpha-1}=o(a)(1-t)^{\alpha-1}$。因此若 $e_1-e\ge-b-o(1)$，主项在 $t>b/(\alpha+b)$ 有严格余量。三分量另有 $e_l-e\ge1-e\ge0.003$，见[红外读出的半度上界 (3)](arrival.md#普通图原点半度的上界)。即证 (2)。

所以有限退序右端仍要求，在这些温度上分开的 $\{u\le\kappa\}$ 部分承担全部反向贡献。它包含 $u=0$ 的原子。对 $u>0$ 的密度和积分符号不能直接延伸到这个原子。
