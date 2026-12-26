# 对数转移的磁单项式乘子与角动量平移

**格点推导，待复核。** 在[两个半层](feedback.md#两个半层)的有限横图中取真实圆自旋，不改竖向系数的尾。此页仅要求度数和横边强度有固定上界，$0<\beta<\infty$ 固定。下文常数均与层体积及位置无关。不要求临界性或压强上界。结论用于[极分解的角带](polar.md)和[逐横键的无界项](kinetic.md)。

## 记号与结论

写
$$
       T=U V U,\quad U=e^A,\quad A=\tfrac12\sum_{i\sim j}J_{ij}
                \cos(\theta_i-\theta_j),\quad V=\bigotimes_i v(N_i),
                \qquad v(n)=I_{|n|}(\beta)/I_0(\beta).
$$
令 $V^{1/2}U=Q T^{1/2}$，$Q$ 酉，$\widetilde T=Q T Q^*=V^{1/2}U^2V^{1/2}$。$N_i=-i\partial_{\theta_i}$，$X_i=Q^*N_i Q$。对有限整数表 $l$ 置
$$
    Z=Z_l=e^{i\sum l_j\theta_j},\qquad
    R(n)=\prod_j\frac{v(n_j)}{v(n_j+l_j)},\qquad
    R=R(N),\qquad R_X=R(X)=Q^* R Q .
$$
常数可依赖 $|l|_1$。谱乘子按 $T$ 的谱块定义，$r(x)=(x-1)/(x+1)$，$a,b$ 表示本征值。则
$$
       \boxed{\quad
      \big(r(pa/b) Z_{ab}\big)_{a,b}
        = Z\frac{p-R_X}{p+R_X}+E_p,\qquad
                   \sup_{p>0}\|E_p\|\le C_l.\quad}                  \tag{1}
$$
特别整个分式在这类输入上有一致的算子范数界。

对 $g\in L^\infty(\mathbb R)$ 令
$$
       f_g(x)=\tfrac12\int_{\mathbb R}g(s)
              \left(\tanh\frac{s+x}2-\tanh\frac{s}2\right)ds .
$$
则
$$
       \boxed{\quad
       \big(f_g(\log(a/b)) Z_{ab}\big)_{a,b}
               = Z f_g(-\log R_X)+E[g],\qquad
                       \|E[g]\|\le C_l\|g\|_\infty .\quad}            \tag{2}
$$
两式的余项在 $Q$ 一侧有如下更强的性质。对任一点 $i$，按 $N_i$ 作共轭 $e^{iu N_i}(\cdot)e^{-iuN_i}$ 时，$Q E_p Q^*$ 和 $Q E[g]Q^*$ 都有固定宽度条带上的有界全纯延拓，取小条带后仍有上述一致界。等式中的无界部分只须先在有限谱端点计算。

## 另一半层的全纯差

固定有限点表 $S$，其大小有上界。记 $\tau_w$ 为按这些点的角动量同时转动参数 $w$ 的共轭，实参数时为等距作用。对 $\max_{i\in S}|\Im w_i|\le\rho$，$\rho$ 充分小，另一半层满足
$$
  \left\|\tau_w(\log\widetilde T)-\tau_{\Re w}(\log\widetilde T)\right\|
                 \le C_S\rho .
                                                                    \tag{3}
$$
这里的差指由实转动差作全纯延拓。确实，先从任一实底点重新记作 $A,\widetilde T,Q$。因只有邻边发生变化，
$$
 \tau_w(\widetilde T)=\widetilde T^{1/2}(I+B_w)\widetilde T^{1/2},
      \qquad B_w=Q\left(e^{2(\tau_w A-A)}-1\right)Q^*,
                         \qquad \|B_w\|\le C_S |w|
$$
在该底点附近成立。对数的差在实参数下由两预解式的差沿正实轴积分。记
$L_v=\widetilde T^{1/2}(v+\widetilde T)^{-1}$，
$P_v=\widetilde T(v+\widetilde T)^{-1}$，展开为
$$
     \int_0^\infty L_v B_w(I+P_v B_w)^{-1}L_v\,dv .
$$
由于 $\int_0^\infty\|L_v\xi\|^2dv=\|\xi\|^2$，该式按双线性型给出范数收敛的全纯幂级数，范数至多 $\|B_w\|/(1-\|B_w\|)$。这证明 (3)，无需任何谱隙。

写 $W_t=\widetilde T^{it}$。由有界扰动的迭代积分，$\tau_w(W_t)$ 有全纯延拓，范数至多 $e^{C_S\rho|t|}$。按 $S$ 中整数角动量的变化量 $d$ 分块，记 $(W_t)_d$ 为只保留输出减输入等于 $d$ 的项。由转角 Fourier 积分移线，
$$
                \|(W_t)_d\|\le e^{-\rho|d|_1+C_S\rho|t|}.
                                                                    \tag{4}
$$
以下 $S$ 至少包含 $l$ 的支撑。必要时可再添任一点，仍在统一常数范围内。

## 单项移位的余项

对 $n,m\in\mathbb Z^S$ 有
$$
        \frac{R(n)}{R(m)}\le C_l(1+|n-m|_1)^{2|l|_1}.
                                                                    \tag{5}
$$
只须对相邻比 $v(k)/v(k+1)$ 证明。由 Bessel 递推，$k\ge0$ 时该比与 $1+k$ 可比，负侧由镜像取倒数。同侧和跨零分别比较即得。任意整数移位再按单位移位连乘。

定义
$$
             D(t)=R^{-1/2}[W_t^*,R]R^{-1/2}.
$$
这是按块的定义。在差 $d$ 上给 $(W_t^*)_d$ 右乘有界对角序列
$$
               \frac{R(n)-R(n+d)}{\sqrt{R(n)R(n+d)}} .
$$
由 (4)、(5) 及级数求和，$\|D(t)\|\le C_{l,\rho} e^{C_S\rho |t|}$，在角转动宽度 $\rho/2$ 的全纯延拓中仍如此，$W_t^*$ 在此处按 $W_{-t}$ 延拓。

写 $k(t)=1/\cosh(\pi t)$，$K_p L=\int p^{it}k(t)T^{it}LT^{-it}dt$。在 $T$ 本征基中这个乘子为 $2\sqrt{pa/b}/(1+pa/b)$。令 $m_p(R)=(p-R)/(p+R)$，$b_p(R)=\sqrt{p/R}+\sqrt{R/p}$。由
$$
         T^{-1/2} Z T^{1/2}=Q^* Z R^{1/2} Q,\qquad
         T^{1/2} Z T^{-1/2}=Q^* Z R^{-1/2} Q
$$
可见
$$
 \begin{aligned}
       Z&=\tfrac12 K_p\big(Q^* Z b_p(R) Q\big),\\
       \big(r(pa/b)Z_{ab}\big)_{a,b}
           &=\tfrac12 K_p\big(Q^* Z b_p(R)m_p(R) Q\big).
 \end{aligned}                                                       \tag{6}
$$
在第二行减第一行右乘 $m_p(R_X)$。搬到另一半层，积分中的差出现
$$
 b_p(R)[m_p(R),W_t^*]=D(t)\,k\!\left(\frac{\log p-\log R}{2\pi}\right).
$$
这是在每个角动量矩阵元上的恒等式。于是
$$
       Q E_p Q^*
        =\tfrac12\int_{\mathbb R} p^{it} k(t) W_t Z D(t)
                      k\!\left(\frac{\log p-\log R}{2\pi}\right) dt. \tag{7}
$$
取 $\rho$ 足够小使增长指数小于 $\pi$，即得 (1) 与角全纯界。

说明 (6) 的积分相减合法。$Q$ 侧的本征向量为 $V^{1/2}U$ 作用于一份向量再乘常数，在有限个角动量中有任意阶矩。$b_p(R)$ 至多多项式增长。由 (4)，在这些角动量的任意固定多项式加权范数上 $W_t$ 有 $C e^{C_S\rho |t|}$ 界，$m_p(R)$ 保持这些空间。故可先对有限谱端点计算 (6)，第一行也可右乘 $m_p(R_X)$。更明确地，右乘后对左端本征向量用 $b_p(R) Z^*$ 取得平方可积向量，右端即可连续延拓至任意向量。这样相减后，(7) 只含有界算子。

## 积分乘子

将 (1) 减去 $r(p)Z$ 后乘 $g(\log p)/2$，先限制 $|\log p|\le L$ 积分 $dp/p$。主项极限为 $Z f_g(-\log R_X)$。因为因子差在固定 $R$ 上同号，主项的逐点上界为 $\|g\|_\infty |\log R|$，足以在有限谱端点取极限。余项 (7) 的最后一个乘子连同 $p^{it}$ 换为
$$
      \tfrac12\int_{-L}^L e^{its}g(s)
                   k\!\left(\frac{s-\log R}{2\pi}\right)ds .
$$
其范数至多 $\pi\|g\|_\infty$，且在 $L\to\infty$ 时强收敛。其余因子有同一可积控制，角带内也成立。这证明 (2)。

两个特例为
$$
             f_1(x)=x,\qquad
         f_{-\tfrac12\tanh(\cdot/2)}(x)=\tfrac x2\coth(x/2)-1.
$$
第二式将两双曲正切之积写为一减去它们的差乘 $\coth(x/2)$，在零处取连续值。这两个特例分别读出对数的交换子与横键导数。
