# 行响应中的局部项消去

**研究推导，待复核。** 沿用[两份点窗响应](response.md)的范围、许可窗与对数幂约定。$K$ 是对角归一的无质量格林核，$\widehat P=1/(\widehat K*\widehat K)$。设
$$
                  d_0=2\sum_z P(z)K(z)-1.
$$
对于一份点窗及平滑窗测试 $F$，有
$$
 \boxed{\quad
 \left|\mathbb E[Z_x D(x,u)F^\circ]
                    -\epsilon d_0 A^F(x,u)\right|
                  \lesssim_* N^{-19/20} .
        \quad}                                                       \tag{1}
$$
该首项在[行方程 (4)](contraction.md#两层估计)里乘 $-\epsilon$。由[大分量能量首项 (2)](../../phase-diagram/mass.md#一结论)，
$$
                1-\delta=d_0+O_*(N^{-1/2}).                         \tag{2}
$$
事实上 $\widehat K=h/b_0$，故 $\sum P K=b_0\int h/(h*h)$，所引式的 $b$ 换为 $b_0$ 只付 $O_*(N^{-3/4})$。这样，(1) 恰好消去同一行中的 $(1-\delta)A^F(x,u)/N$ 的主项。

## 计算一点源的系数

置 $A=N^{19/40}$，仍以 $p_t^y(i)$ 记从 $y$ 出发的 $L=b_0\mathcal L$ 热核。用[有限时间逆核](diagonal.md#有限时间的逆卷积)定义
$$
    \mathcal D_A(E)=P_A*
      \left(2\int_0^{A^2}\sum_{ij}p_t^\cdot(i)p_t^\cdot(j)E_{ij}\,dt\right).
$$
于是 $L_i U_{ij}=-a_i K_{ij}+E_{ij}$ 的对角零对称解，若在两份 $\sigma$ 范数上有双线性界 $B$，则
$$
                 \|a-\mathcal D_A(E)\|_\infty\lesssim B A^{-2}.
$$
$\mathcal D_A$ 对一般行误差的估计正是[局部测试 (1)](local.md)的求和部分，不要求单独每项有对称解。

令 $S_{ij}=\mathbf1_{i=x}(1-K_{ij})$。有
$$
           \mathcal D_A(S)(x)
              =2\sum_z P_A(z)\int_0^{A^2} p_t(z)dt-1
              =d_0+O(A^{-2}).                                      \tag{3}
$$
第二个源 $\mathbf1_{i=x}K_{ij}$ 在积分后给 $W_A(\cdot-x)$，故精确付一。为证余下的误差，写 $\ell$ 为 $L$ 的符号，$k$ 取环面上的最短代表。按[有限时间核 (3)](diagonal.md#有限时间的逆卷积)的证明，$\widehat P_A(k)\lesssim |k|+A^{-1}$。由 $W_A=K^2-(p_{A^2}*K)^2$，
$$
   0\le\widehat W_\infty-\widehat W_A
       \le e^{-cA^2|k|^2}\widehat W_\infty,\qquad k\ne0,
$$
因为卷积中的 $\ell(q)+\ell(k-q)\gtrsim |k|^2$。乘两份逆即得
$|\widehat P_A-\widehat P|\lesssim (|k|+A^{-1}) e^{-c A^2|k|^2}$。
有限时间的热核积分则是 $(1-e^{-A^2\ell})\widehat K$。两处误差均可积分控制在 $O(A^{-2})$。

稍后还用以下局部平均。记 $M_l$ 如[局部测试](local.md)，对任意许可窗，有
$$
                      M_l(|z^{xu}|)\lesssim l^{-3/2}.               \tag{4}
$$
按 $z=2P*((K\mathbf1_x)(K u))-c$，$c$ 两部分已由 $\omega$ 的平均控制。$P$ 绝对可和。对任一个半径 $l$ 的盒，$K\mathbf1_x$ 的均方根至多 $C/l$。$K|u|$ 的均方根至多 $C/\sqrt l$，因为盒的二倍内 $|u|$ 的质量至多 $C\sqrt l$，再向外按二进环带求 $\sum_{s\ge l} C\sqrt s/s$ 即可。Cauchy 给 (4)。

## 留下一点源

取 $T=D(x,u)F^\circ$，以下简记 $V=A^F$。对 $U=A^T-(b_0/b)L^T$，行误差记为 $(b_0/b)E$，相应的 $a=(b_0/b)(\theta^T-z^T)$。因此
$$
                 \theta_x^T=\mathcal D_A(E)(x)+O_*(N^{-19/20}),
$$
其中 $U$ 的双线性界为 $O_*(1)$，$z^T=O(R^{-2})$。逐项展开[行方程 (4)](contraction.md#两层估计)。先计算非线性项，按[两份点窗 (2)](response.md)，对任意许可窗 $w$ 有
$$
   \mathbb E[Z_i D(i,w)(T-\mathbb ET)]
           =z_i^{xu}V(i,w)+O_*(N^{-11/16}).
$$
点窗微分里 $C=g+\epsilon D$ 的常数项消失，二次项的界为 $O(\epsilon^2)$。一次项见[局部收缩 (6) 的证明](contraction.md#一份点窗乘中心化磁窗)。于是
$$
 \begin{aligned}
   E_{ij}&=\epsilon S_{ij} V(x,u)+\epsilon B_{ij}+J_{ij},\\
   B_{ij}&=\mathbf1_{i=x}\{V(j,u)-V(x,u)+(K_{ij}-g_{ij})V(x,u)
                                      -g(i,u)V(i,j)\}\\
         &\quad+u_i\{V(j,x)-g_{ij}V(i,x)-g_{ix}V(i,j)\}
                                               -z_i^{xu}V(i,j),\\
   |J(i,w)|&\lesssim_* N^{-19/16}+N^{-3/2}\|w\|_1+N^{-1}\omega_i .
 \end{aligned}                                                       \tag{5}
$$
这里 $\epsilon N^{-11/16}=N^{-19/16}$。$(1-\delta)A^T/N$ 用 $M_2$ 有同一界。点窗微分二次项带有 $\omega_i=\mathbf1_{i=x}+|u_i|$，其费用应计为 $C\epsilon^2\omega_i$。平滑窗微分用[梯度误差 (6)](second.md#梯度误差)证明中对平滑窗的估计。最后 $-\theta_i^T(g-K)$ 用 $\|\theta^T\|_\infty\lesssim_* N^{-3/4}$。故
$$
       \|\mathcal D_A(J)\|_\infty\lesssim_*
       N^{-19/16}\sqrt A+N^{-3/2}A+N^{-1}
                                     \lesssim N^{-19/20}.
$$

## 控制一点源外的项

先估 (5) 中含 $\mathbf1_{i=x}$ 和 $u_i$ 的项。由[行差分及 (6)](response.md#一行及其一阶差分)，其和绝对值至多
$$
     C\Lambda^{C'}N^{-3/4}\omega_i
        \big[1+\min(\sqrt N, |i-x|+|j-x|)\big].
$$
确实 $V(j,u)-V(x,u)$ 可用行差分或 $2M$，涉及 $V(i,j)$ 的项可用对角零，$|g(i,u)|\lesssim1$。两根热核在中心 $y$ 作平均，在 $l\le\sqrt{1+t}<2l$ 的二进段，上界成为
$$
     C\Lambda^{C'} N^{-3/4} l^{-5/2}
                [l+\min(\sqrt N,|y-x|)] .
$$
这用到 $M_l(\omega)\lesssim l^{-5/2}$，热核上的一个距离因子以 $Cl$ 计。此处直接对 $|P_A(x-y)|$ 求和，其截到 $\sqrt N$ 的距离矩为 $O(\Lambda)$。再乘每段的时间长度 $O(l^2)$，求和至多 $O_*(N^{-3/4}\sqrt A)$。

对最后一项 $z_i^{xu}V(i,j)$，热核平均及其关于中心的 $k$ 阶差分，$0\le k\le2$，上界为
$$
         C\Lambda^{C'} l^{-k} N^{-3/4} l\, l^{-3/2}.
$$
这是把差分分给两根热核，再用 $|V(i,j)|\lesssim_* N^{-3/4}|i-j|$ 及 (4)。两根热核中心即使因乘法公式错开两格也无妨。由[逆卷积 (4)](diagonal.md#有限时间的逆卷积)再得 $1/l$，求和仍为 $O_*(N^{-3/4}\sqrt A)$。所以
$$
      \epsilon|\mathcal D_A(B)(x)|
           \lesssim_* N^{-5/4}\sqrt A
                              \lesssim N^{-19/20}.
$$
合并 (3)、(5) 即得 (1)。

## 结果

对[平方根窗口](window.md)中的全部结论，半径范围可以改成
$$
          \boxed{\qquad 1\le R\le N^\alpha,\qquad
                                     \alpha<29/50\text{ 固定}.\qquad}   \tag{6}
$$
对任意子列再取子列，或有 $R/\sqrt N\to0$ 而可用原文，或有 $R\ge c_0\sqrt N$。以下处理后一情形。对 $F$，由 (1)、(2)，
$$
     \left|\frac{1-\delta}{N}V(x,u)
            -\epsilon\,\mathbb E[Z_x D(x,u)F^\circ]\right|
                   \lesssim_* N^{-29/20}.
$$
平滑窗微分的随机误差为 $O(\epsilon R^{-5/2})$，故[原文 (2)](window.md#只加热一行)可改用
$$
           e\lesssim_* N^{-29/20},\qquad
           h_*=C\rho(\|a\|_\infty+R^{-2}).
$$
原文 (3) 把 $N^{1/4}$ 改为 $N^{3/10}$。此时 $R^{5/2} e=o(1)$ 且
$\rho N^{3/10}\sqrt R=o(1)$，仍可取 $A/R$ 充分慢地趋于无穷且 $A\le N^{3/5}$。故原文末段的证明原样适用。

这样越过了分别估计两项时出现的 $\sqrt N$ 限制。新的主要费用来自两份点窗响应的余项，特别是对 $M_2$ 所用的单行界。仍未控制固定有限 $N$ 的标度极限。
