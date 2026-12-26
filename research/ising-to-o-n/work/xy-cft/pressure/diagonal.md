# 以带对角的高斯计算重叠并扣至四阶

这是[后验双抽样](../charge/posterior.md)的变式。考虑有限维有界实信号 $U$，高斯观测 $Y_t=\sqrt t\,U+N$，$N$ 为独立标准正态。记 $\Gamma_H=\mathcal N(0,H)$。固定
$$
                 A=\lambda I+W\succeq0,\qquad
        0\le\lambda\le c,\qquad W=W^{\mathsf T},\quad \|W\|\le c ,
$$
其中 $c$ 充分小。设
$$
 D(t)=D(\mathcal L(Y_t)\Vert\Gamma_{I+tA}),\qquad
 B(t)=\log\int
          \left(\frac{d\mathcal L(Y_t)}
               {d\Gamma_{(1+t\lambda)I}}\right)^2d\Gamma_{(1+t\lambda)I}.
$$
$B$ 已把每个位置的独立方差留在参考中。记 $E=\mathbb E UU^{\mathsf T}-A$。以下为研究推导，待复核。

## 结论

设对 $3\le t\le4$ 有
$$
       B(t)\le \frac{t^2}{2(1+t\lambda)^2}\operatorname{Tr}W^2+H .
$$
置 $a=t\lambda$，$X=tA$，$C_x=x/(1+2x)$，$K_x=x/(1+x)$，且
$$
       H_E=\sup_{3\le t\le4}
        \left|\operatorname{Tr}[(C_X-C_a I)(I+2K_X-K_X^2)E]\right|.
$$
则
$$
 \boxed{\quad
   D(3)\le C\left(H+H_E+
              \operatorname{Tr}W^4+\lambda^2\operatorname{Tr}W^2\right)
                                   +e^{-c'/\lambda}D(4).
       \quad}                                                       \tag{1}
$$
$\lambda=0$ 时最后一项取零。这里没有单独的维数乘 $\lambda^4$ 的费用。$D(4)\le B(4)+C\operatorname{Tr}W^2+C|\operatorname{Tr}[(I+4A)^{-1}W E]|$，也可只用信号的绝对二阶矩界。旋转信息可接[匹配高斯估计](rotation.md)。

## 双抽样的参考变换

先固定 $t$。记 $M=\mathbb E[(\sqrt tU)(\sqrt tU)^{\mathsf T}]$，$P=\mathbb E mm^{\mathsf T}$，$m=\mathbb E[\sqrt t U\mid Y_t]$。写 $f(x)=\log(1+x)-\tfrac12\log(1+2x)$。有
$$
        D(t)\le B(t)-\operatorname{Tr}[(C_X-C_aI)(M+P)]
                                 +\operatorname{Tr}[f(X)-f(a)I].
                                                                    \tag{2}
$$
确实 $B(t)$ 是两份独立输入 $v,w$（均按 $\sqrt t U$ 的律）上以下核的积分对数，
$$
   \int\frac{\gamma(y-v)\gamma(y-w)}{\gamma_{1+a}(y)}\,dy
    =\exp\!\left(\operatorname{Tr}(f(a)I)+v\cdot w-
                          \tfrac12 C_a |v+w|^2\right)
$$
其中 $\gamma_s$ 为 $\Gamma_{sI}$ 的密度，$\gamma=\gamma_1$。对给定同一份 $Y_t$ 的两次独立后验抽样用熵变分，代替[双抽样证明 (3)](../charge/posterior.md#证明)的右端只多
$\operatorname{Tr}(f(a)I)-C_a\operatorname{Tr}(M+P)$。
其余高斯试探律仍使用整个 $X$，得 (2)。

令
$$
      R=\mathbb E[(m-K_XY_t)(m-K_XY_t)^{\mathsf T}]\succeq0.
$$
则
$$
   P=MK_X+K_XM-K_X(I+M)K_X+R,\qquad
                   \operatorname{Tr}R=2t D'(t)
$$
由[精度导数](rotation.md#二精度导数)。因 $X\succeq0$，
$-\operatorname{Tr}[(C_X-C_a I)R]\le C_a\operatorname{Tr}R$。
将 $M=X+tE$ 代入后，$E$ 所付至多 $4H_E$，得到
$$
         D(t)\le B(t)-\operatorname{Tr}g_a(X)
                         +4H_E+C\lambda D'(t),
         \quad
         g_a(x)=(C_x-C_a)\left(x+\frac{x^2}{1+x}\right)
                                     - f(x)+ f(a).
$$
导数精确等于
$$
      g_a'(x)=(C_x-C_a)\left(2-\frac1{(1+x)^2}\right),
   \quad
      g_a''(a)=\frac1{(1+a)^2}
                         \left(1-\frac{2a^2}{(1+2a)^2}\right).
$$
又 $g_a'''(a)=O(a)$，四阶导数在有界非负区间一致有界。故
$$
      g_a(x)\ge\frac{(x-a)^2}{2(1+a)^2}
                     -C[a^2(x-a)^2+(x-a)^4].
$$
因而 $D(t)\le H_*+C\lambda D'(t)$，$H_*$ 为 (1) 第一项。对
$e^{-t/(C\lambda)}(D(t)-H_*)$ 从三积到四即得 (1)。$D(4)$ 的比较先用 $D(\mathcal L(Y_4)\Vert\Gamma_{(1+4\lambda)I})\le B(4)$，再相减两个高斯对数密度，代入真实非中心二阶矩即得。
