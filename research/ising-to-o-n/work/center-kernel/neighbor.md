# 先给出一侧完整的真实邻层

## 一　单侧代价控制的量

沿用[三角变换](triangular.md)，$U,X,Y$ 是距中心依次 $j-1,j,j+1$ 的真实三层。水平作用为 $B(x)$，层间转移
$$
       T(u,x)=\exp\{\tfrac12 B(u)+\beta u\cdot x+\tfrac12 B(x)\}.
$$
把整层先验的密度记号省略。设 $X$ 的边缘为 $q$，在欧氏空间上定义两份对数配分
$$
    A(x)=\log\int e^{\beta u\cdot x}d\alpha_-(u),\qquad
    C(x)=\log\int e^{\beta y\cdot x}d\alpha_+(y),
$$
$\alpha_\pm$ 分别是删去 $X$ 后两侧的自由端面测度。于是
$$
       q(x)\propto e^{B(x)+A(x)+C(x)},\qquad
       F(x)=\tfrac12[A(x)-C(x)]
$$
在实层上是[半柱对数比](../center-plane/contraction.md#只看半柱对数比)，差一个常数。下文 $\nabla_i F$ 指球面梯度。令
$$
    g_-=C_T(p,q)-\inf_m C_T(p,m)\le\Delta_j,\qquad p=\operatorname{Law}(U).
$$
同样有 $g_+$ 和 $\Delta_{j+1}$，相应的 $F$ 改成 $-F$。

现在给出**整个 $U$**，再自适应地逐个读取 $X_i$，令 $\mathcal H_{<i}$ 表示读 $i$ 之前的记录，包括 $U$。则
$$
 \boxed{\qquad
     \sum_i\mathbb E\left|
        \mathbb E[\nabla_i F(X)\mid\mathcal H_{<i}]
                      \right|^2 \le C_{\beta,N} g_- .
 \qquad}                                                             \tag{1}
$$
特别取所有条件为 $U$ 即可。还可以直接先给出 $U$ 及其更外侧的所有层，因为给定 $U$ 后它们与 $X$ 条件独立。改用 $Y$ 的一侧同理。此结论对**梯度**成立，不表示可在[反对称读数](screen.md)中直接先给出 $U$ 来预测 $U_i-Y_i$。

## 二　保留两项相对熵

逐步令 $v_i$ 是 $\mathcal H_{<i}$ 可测选择的球面切向量场。照[原三角变换](triangular.md#二两侧反向改变一个实层)由 $X$ 得到 $X_t$，即给定 $U$ 后使用依赖已读记录的逐点时间 $t$ 流。记
$$
            M=\mathbb E\sum_i\|v_i\|_{C^2}^2 .
$$
对 $D=A,C$ 写 $B_D(x',x)=D(x')-D(x)-\nabla_{\mathbb R^d} D(x)\cdot(x'-x)$，这里用欧氏梯度。$B_A$ 等于两份 $U$ 条件律的相对熵，第一份给定 $X=x$，第二份给定 $X=x'$。$B_C$ 对 $Y$ 也一样。则对所有实数 $t$，
$$
 \boxed{\begin{aligned}
       t\mathbb E\sum_i\nabla_i F(X)\cdot v_i(X_i)
       &+\tfrac12\mathbb E[B_A(X_t,X)+B_C(X_t,X)]\\
       &+\tfrac12D(\operatorname{Law}(X_t)\Vert q)
                  \ \le\ g_-+C_{\beta,N}t^2 M .
 \end{aligned}}                                                       \tag{2}
$$
变换依赖 $U$ 时，$X_t$ 未必独立于 $U$ 的其余随机性。式中的条件律相对熵是在给定的两个输入处比较固定核，而不是把它误读为变换后的后验。

证明时在 $C_T(p,\operatorname{Law}(X_t))$ 使用 $(U,X_t)$ 的试验联合律。给定 $U$ 后变换仍可逆，令 $J_t$ 为其相对球面乘积先验的 Jacobian。联合熵变化为 $-\mathbb E\log J_t$。在代价中联合熵还需减去边缘熵的一半，精确地有
$$
 D(\operatorname{Law}(X_t)\Vert\sigma)-D(q\Vert\sigma)
       =\mathbb E[\log q(X_t)-\log q(X)]
                 +D(\operatorname{Law}(X_t)\Vert q).
$$
因此
$$
 \begin{aligned}
 g_-\ge\ &
    \mathbb E\left[\log J_t+
      \tfrac12\log\frac{q(X_t)}{q(X)}
      +\beta U\cdot(X_t-X)+\tfrac12(B(X_t)-B(X))\right]\\
     &+\tfrac12D(\operatorname{Law}(X_t)\Vert q).
 \end{aligned}                                                       \tag{3}
$$
代入 $\log q$。$A,C$ 使用精确的一阶展开加相应的 $B_A,B_C$。由于 $\nabla_{\mathbb R^d} A,\nabla_{\mathbb R^d}C$ 的每个格点分量范数都至多 $\beta$，用 $t v_i(X_i)$ 换掉一阶项中的 $X_{t,i}-X_i$ 时，代价至多 $C_\beta t^2 M$。水平项、与 $U$ 的相互作用及 Jacobian 对数的二阶余项估计同[逐点流](triangular.md#二两侧反向改变一个实层)，均至多 $C_{\beta,N}t^2M$。

余下一阶项中各 $\operatorname{div}v_i$ 的期望可按 $X\mid U$ 分部积分。该律密度正比于
$\exp(B(x)+\beta U\cdot x+C(x))$。哪怕次序自适应，先固定已读记录及当步以外全部自旋再分部积分也成立，因为读取此点前的选择不依赖其值。因此一阶项中水平及 $U$ 作用的梯度全部消去，留下 $\tfrac12(\nabla_i A-\nabla_i C)=\nabla_i F$，即得 (2)。

丢去非负项，对 $t$ 优化，有
$$
      \left|\mathbb E\sum_i\nabla_i F(X)\cdot v_i(X_i)\right|^2
                   \le C_{\beta,N} g_-M .
$$
取 $v_i(s)=\Pi_s\mathbb E[\nabla_i F(X)\mid\mathcal H_{<i}]$，就得到 (1)。另一种使用方式是对同一组向量场将 (2) 的 $t,-t$ 两式相加。由此每个符号的两侧条件律相对熵之和的期望均不超过
$$
                        4g_-+C_{\beta,N}t^2 M .
$$
该估计没有用到 $A,C$ 的 Hessian 上界。它只处理用已读记录选择的实际扰动，且当 $t\to0$ 时仍有 $g_-$，故不能据此直接得出逐点的后验协方差上界。
