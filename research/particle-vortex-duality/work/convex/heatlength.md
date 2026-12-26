# 热磁响应的全长度轮廓

**研究定理，推导待复核。** 接[热磁响应的空间密度](thermaldensity.md)，沿用 $r\downarrow0,\ t=s/r^2,\ 0<a\le s\le b$ 及 $\mathcal A_{r,s}$。对 $h\in L^2$ 取
$$
           h_L(x)=L^{-3/2}h(x/L),\qquad \lambda=L/r .
$$
以下按空间变量 $y$ 以 $r$ 为单位读测度。设 $\mathcal R_{s,\lambda}(dy;h)$ 为布朗回路给出的非负测度，
$$
    \int \phi(y)\mathcal R_{s,\lambda}(dy;h)
             =\frac12\int O_\phi\,\Phi_{\beta_\lambda}^2
                                                 \,d\Lambda_{\sqrt s},
            \qquad \operatorname{curl}\beta_\lambda=P_T h_\lambda .
                                                                    \tag{1}
$$
$h$ 为复窗时按双线性极化读取。可以先用紧支光滑联络，再按下文二阶界延拓。

## 结论

在全部 $0<L<\infty$ 一致，
$$
     \boxed{\quad
         \left\|\mathcal A_{r,s}(r\,dy;h_L,h_L)\,ds
                        -\mathcal R_{s,L/r}(dy;h)\,ds\right\|_{\rm TV}
                \longrightarrow0 .
          \quad}                                                   \tag{2}
$$
这里 $r\,dy$ 表示把物理点 $x$ 推到 $x/r$，总变差读在 $[a,b]\times\mathbb R^3$。对 $h$ 在 $L^2$ 紧集上一致。$L$ 可随 $r$ 变，在质量段内固定。

[复磁源密度 (1)](heatdensity.md)及其同页 (2) 也有相同扩张。具体把复窗 $k$ 换为 $k_L$，空间位置换为 $x/r$，两个右端分别改为
$$
                     \tfrac12\mathcal R_{s,L/r}(dy;k)\,ds,
             \qquad
                     \tfrac12\mathcal R_{s,L/r}(\mathbb R^3;k)\,ds .
$$
可取任意固定阶磁源导数。若 $L/r\to0$，这里的误差是加性 $o(1)$，不保证相对于趋零的轮廓有小量。

## 回路测度总量

由[有质量极化](../gauge/screening.md#极化与全窗极限)，
$$
 \begin{aligned}
   F_s(\lambda;h)&=\int\Phi_{\beta_\lambda}^2 d\Lambda_{\sqrt s}
            =\int \frac{\Pi_{\sqrt s}(|p|^2/\lambda^2)}
                             {|p|^2/\lambda^2}
                         |\widehat h_T(p)|^2\frac{d^3p}{(2\pi)^3},\\
   \mathcal R_{s,\lambda}(\mathbb R^3;h)
                     &=-\partial_s F_s(\lambda;h)
                         \le D(s)\|P_T h\|_2^2 .
 \end{aligned}                                                      \tag{3}
$$
这里先用实窗。第一式的右边关于 $\lambda$ 连续，商在零频取连续延拓。第二式中 $O_1$ 为时长，正质量指数衰减使微分合法。上界由
$$
     -\partial_s\frac{\Pi_{\sqrt s}(z)}z
        =\frac1{4\pi}\int_0^1
           \frac{s^{-1/2}-(s+u(1-u)z)^{-1/2}}z\,du\le D(s).
$$
故 (1) 在空间总变差意义下由旋度窗稠密延拓，(3) 保持。质量段积分的右端为 $F_a-F_b$。实际 $\mathcal A$ 在该段的总质量由[总量上界 (2)](thermaldensity.md#总质量上界)与[全动量磁通 (2)](residue.md#结论)上控于
$$
             F_a(\lambda;h)-F_b(\lambda;h)+o(1)\|P_T h\|_2^2
                                                                   \tag{4}
$$
且对全部 $L$ 一致。对两边的非负矩阵测度作 Cauchy，(2) 只须逐个固定的实 $h$ 证明。

## 有界的相对长度

若 $\lambda\to0$，(3) 与 (4) 均趋零。若 $\lambda\to\lambda_0\in(0,\infty)$，先用 $L^2$ 强连续性以 $h_{\lambda_0}$ 替代 $h_\lambda$，再以 $\operatorname{curl}\beta$ 逼近 $P_T h_{\lambda_0}$。故可令 $h_L(x)=r^{-3/2}(\operatorname{curl}\beta)(x/r)$，$\beta$ 光滑紧支。此时由[局部试探窗 (3)](thermaldensity.md#一枚局部试探窗)中的直接换元，对任一实光滑紧支 $\phi$，
$$
 \begin{aligned}
       \mathcal A_{r,s}(\phi(\cdot/r);h_L,h_L)
        &=\tfrac12\operatorname{Cov}_t
                         (U_{r,0}(\phi),K_{r,0}(\beta)^2)\\
        &\longrightarrow\tfrac12\int O_\phi\Phi_\beta^2\,d\Lambda_{\sqrt s}
 \end{aligned}
$$
在 $s$ 段一致。这里用的是[两场共同短距极限](../gauge/crossover.md#结论)。

由非负性及 (3)–(4)，极限没有逃到空间无穷远的质量。并且把 $y$ 平移 $z$，积分测度总变差的变化有如下统一上界，
$$
                C\|\operatorname{curl}\beta\|_2
                          \|\tau_z\operatorname{curl}\beta-
                                       \operatorname{curl}\beta\|_2.
$$
确实由平移不变性，将热槽的平移改放到两磁槽，随后用同一 Cauchy 界。回路侧相同。先以平滑单位核在空间卷积，两个误差在核宽趋零时一致消失。固定核宽，在任意空间紧盒上由前式的测试收敛得到密度在 $dy\,ds$ 下的 $L^1$ 收敛，所用平滑测试可取有限网，误差乘以积分总质量即可。再用尾部紧性即得总变差收敛。

## 增大的相对长度

若 $\lambda\to\infty$，[两磁槽密度](thermaldensity.md)的证明直接给
$$
         \left\|\mathcal A_{r,s}(dx;h_L,h_L)\,ds-
                       D(s)|(P_T h)_L(x)|^2\,dx\,ds\right\|_{\rm TV}
                     \to0 .
                                                                    \tag{5}
$$
核对有长度依赖的地方。其总质量上界改为 (4)，当 $\lambda\to\infty$ 仍趋向同一上界。另一个输入为[混合低频乘子 (3)–(4)](crossrate.md#过到低频)，它作用在 $h_L$ 时按 $p=L p_{\rm phys}$ 读取 $m_r(|p|/\lambda)$，在该次序下仍趋向 $c_s(\chi)$，因最终所需的是
$$
         \|B_{r,s}(h_L)-c_s(\chi)(P_T h)_L\|_2\to0.
$$
最后的卷积误差只要求把 $(P_T h)_L$ 在 $|x|\le C r$ 上平移，改用 $h$ 的单位尺度后平移量至多 $C/\lambda$。故 (5) 成立，不需 $h_L$ 的族在 $L^2$ 紧。

它也同时识别回路轮廓的大长度极限。在 (5) 把 $x$ 推到 $y=x/r$，右侧相应写成 $D(s)|(P_T h)_\lambda(y)|^2\,dy\,ds$。给定任意 $\lambda_n\to\infty$，对每个 $n$ 用已经证明的固定相对长度版本，选 $r_n\le1/n$ 足够小及 $L_n=r_n\lambda_n$ 使 (2) 的差小于 $1/n$。沿此列应用 (5)，得到
$$
   \left\|\mathcal R_{s,\lambda_n}(dy;h)\,ds
                    -D(s)|(P_T h)_{\lambda_n}(y)|^2\,dy\,ds\right\|_{\rm TV}
                 \longrightarrow0 .
$$
故 (5) 用于原来任一列即可得到 (2) 的全部情形。

## 复源

按[平方可积窗的全长度首项 (2)](../gauge/square.md#结论)，[复源证明](heatdensity.md#整条质量区间的总量)中的 (3) 改为
$$
       M_{s/r^2}(k_L)=
             \exp\!\left(\frac12 Q(k)-\frac{e^2r}2 F_s(\lambda;k)\right)
                          +o(r)
$$
且对全长度一致。于是其实源和虚源的全热槽上界 (5) 改为 $(F_a-F_b)/2$ 加 $o(1)$。由 (2) 一次向量仍用尽这个上界。该证明的圆周正交、两行极化及两质量夹逼逐式适用，得到所述两份复源扩张。
