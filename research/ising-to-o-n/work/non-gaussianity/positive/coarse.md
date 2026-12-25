# 薄层粗格的条件交叠尾界

**研究推导，待复核。** 把[逐点揭示](../arrival/bracket.md#共同的二次变差上界)用于薄层的粗格。在同一条真实报告路径上，所有时刻都可在各自后验内删去指数小的质量，然后对两份保留样本的内积使用任意阶次高斯矩。删去的部分可由原样本较低阶的矩控制。

## 结论

取[薄层界](bulk.md#结论)中的三维模型，$N=3,4$，$1<\rho\le1.0001$，$e=3-2\rho$。置 $v=1/n$，$1\le vR$，用直径 $O(R)$ 及第一坐标厚度 $O(vR)$ 的薄层内预定的点集 $I$。以 $\nu$ 为[带开关先验](../cascade/switch.md#两个相反方向的开关)，$\mathcal F_s$ 为任一实际逐点报告的历史，包括或不包括给定开关，在任一时刻及其后追加逐点正权时，振幅均保持正关联。这里不要求与薄层之间有空带。

把 $I$ 与边长 $d$ 的格胞取交，$1\le d\le vR$。对非空的交集 $C$ 定义
$$
      U_C=|C|^{-1/2}\sum_{i\in C}q_i/\sqrt Y,\qquad
                      S=\sum_C U_C,\qquad D=\#\{C\}.
$$
空集 $I$ 无须估计。令 $\mu_s$ 是 $X=U-E_s U$ 给定 $\mathcal F_s$ 后的律。取固定的 $A\ge1$，$R/d\le n^A$，以及任意固定 $0<\alpha<1/10$。除去 $\nu$ 概率 $O(\exp(-n^\alpha))$ 的例外，在各个时刻 $s$ 都有
$$
 \begin{aligned}
       &\||X|\|_{p,\mu_s}
             \lesssim \sqrt D (d/R)^{e/2}(p+n^\alpha)
                                                 \quad(p\ge2),\\
       &0\le\mu_{g,s}\le\mu_s,\qquad
                           1-\mu_{g,s}(1)\le \exp(-n^\alpha),\\
       &\boxed{\quad
          \|X\cdot X'\|_{p,\mu_{g,s}^{\otimes2}}
             \lesssim n^{5\alpha/2}
                     \sqrt D (d/R)^{e/2} v^{e/2}\sqrt p
                           \quad(p\ge2).
           \quad}
 \end{aligned}                                                      \tag{1}
$$
这里在每个后验内分别选择 $\mu_{g,s}$，不要求它们来自一次共同的删样本。在预先给出多项式个点集或格胞表时，按每份先用 $2n^\alpha$ 代替 $n^\alpha$，可保留同样的例外概率。

## 先验指数矩与逐点揭示

令 $a=(d/R)^{e/2}$，$b=\sqrt{D}v^{e/2}$，$u=n^\alpha$。由[非负权的指数矩](distant.md#未投影的加权和)，在 $\nu$ 下有
$$
        \mathbb E_\nu e^{c |S|/b}
                   +\max_C \mathbb E_\nu e^{c |U_C|/a}\le C_0.
$$
确实在直径 $d$ 的盒内，未归一振幅协方差核的行和至多为 $C Y(d/R)^e$，在薄层内至多为 $C Y v^e$，见[薄层行和](degreebound.md#所有槽同时在粗格)。$S$ 的系数在 $Q=q_I/\sqrt Y$ 上的二阶范数是 $\sqrt D$。带开关先验用相对零场的有界二阶密度即可。对这些指数的条件期望用 Doob 极大不等式，除 $O(e^{-2u})$ 概率外，全部时刻每个条件指数矩都至多 $e^{4u}$，因为 $D$ 只按多项式增加。以下固定这种历史及时刻。

立即得到 $\||X|\|_{p,\mu_s}$ 的结论，以及
$$
         \mu_s(\max_C|X_C|>C_1 a u)\le e^{-3u}
$$
于 $C_1$ 足够大时成立。在该时刻以后另加独立的逐点高斯报告，将全部振幅读到无限精度。以 $\widehat S_t$ 记在该试验中对 $S$ 的预测，$M_t=\widehat S_t-E_s S$。Doob 给
$$
        \Pr_s(\sup_t|M_t|>C_2 b u)\le e^{-3u}.
$$
其二次变差满足 $\Pr_s([M]_\infty>C_3 b^2 u^3)\le 2e^{-3u}$。为证，置 $r=C_2bu$，在 $|M_t|=r$ 时停止。对
$$
        \exp([M]_t/(2r^2))\cos(M_t/r)
$$
用非负局部鞅不等式，在二次变差先达到 $C_3 b^2u^3$ 的事件上，余弦至少为 $\cos 1$，取 $C_3$ 充分大即可。

按[共同的变差上界](../arrival/bracket.md#共同的二次变差上界)，同一试验中任意确定方向 $w\cdot U$ 的预测二次变差至多 $\|w\|_\infty^2[M]_\infty$。这用到各格胞读数的系数非负，以及所有逐点正权后的正关联。取 $[M]_\infty\le C_3 b^2u^3$ 且 $\max_C|X_C|\le C_1 a u$ 的子测度，边缘即为 $\mu_{g,s}$。指数鞅给
$$
              \|w\cdot X\|_{p,\mu_{g,s}}
                     \lesssim b u^{3/2}\sqrt p \|w\|_\infty .
$$
取第二份独立保留样本为 $w$，其最大值至多 $C_1au$，即得 (1)。

## 与对称重排配合

给定[对称幂估计 (5)](shuffle.md#平分算子很小的-appell-方向)的 $\epsilon>0$，取
$$
        \alpha=\epsilon/20,\qquad
     \rho-1\le\epsilon/100,\qquad
        1\vee (vR n^{-\epsilon/10})\le d\le vR .
$$
由格胞计数 $D\lesssim v(R/d)^3$，
$$
        \sqrt D (d/R)^{e/2} v^{e/2}
            \lesssim v^{(1+e)/2}(R/d)^\rho
            \le n^{2(\rho-1)+\rho\epsilon/10}.
$$
故 (1) 给出该页 (5) 中关于交叠和全样本的两行，$\epsilon_1=\alpha$，$\kappa<\alpha/10$，维数和欧氏矩所用的指数 $A$ 可一同改成四。若在某时刻还已知[粗格上的低次条件](../slow/greedy.md)，便可在该时刻使用相应的 Appell 二阶矩结论。这里单独用同一计算到远小于 $vR$ 的格胞时，$(R/d)^\rho$ 的增长仍然存在。

## 每个格胞保留固定多个方向

也可在每个与 $I$ 的非空交集内保留至多 $K$ 个正交单位向量 $u_l$，允许有号。取 $U_l=u_l\cdot Q$，将总量改成 $S=\sum_l |u_l|\cdot Q$，$D$ 为向量总数。每个 $|u_l|$ 的二阶范数仍是一，且 $\|\sum_l|u_l|\|_2\le\sqrt{K D}$，故先验指数矩只多付依赖于 $K$ 的常数。再用逐点绝对权控制创新，(1) 及其应用原样成立。特别可以在每种坐标奇偶类上取固定次数以下多项式的限制，随后在交集内正交化并去掉零向量。
