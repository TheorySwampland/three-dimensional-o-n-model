# 允许换场中有一小份减场

**研究推导，待复核。** 用[真实增场](analytic.md)的全部条件，$t=t_A$，$t_B\ge t^\beta$，$0<\beta\le1$。允许一份混号变化
$$
    g=g_+-\lambda f,\qquad 0\le g_+\le C f,\qquad
                        0\le\lambda<\beta/8 .
$$
$g_+$ 光滑，$F=f+g$。记 $W_+=L(g_+/p)/\alpha$，$X=L(f/p)/\alpha$，$W=W_+-\lambda X$，$J_+=g_+(z)/f(z)$ 读桥的真末端，$B=1+J_+-\lambda$。用 $R$ 表给定 $r^+$ 后，第一块的纵场从 $t f$ 改到 $t F$ 时，同一条真实普通桥的相对密度。以下所有结果仍在原 $t_A,t_B$ 的整图桥 $\mathbb M$ 上读。

## 结论

有
$$
                    \log R+W\longrightarrow0
                             \quad\text{依 }\mathbb M\text{ 测度}.     \tag{1}
$$
还有一组显式的非负有界路径读数 $D_m$，每一项都是[一次联动换端](speed.md)的有限线性组合，满足
$$
 \boxed{\begin{aligned}
         &0\le D_m\le B e^{-W},\qquad
                    D_m\longrightarrow B e^{-W}
                       \quad\text{逐点于有限的 }W_+,X,J_+,\\
         &\lim_{m\to\infty}\limsup_{\text{大场}}\limsup_R
                       \int |B R-D_m|\,d\mathbb M=0 .
 \end{aligned}}                                                       \tag{2}
$$
因 $B\ge1-\lambda$，可除去末端因子。在任一固定有界的整桥筛选上可先用 $D_m/B$ 逼近真实换场。没有直接把可能不具格距一致可积性的 $e^{-W}$ 放入总变差比较。

## 负方向上的解析费用

写 $K_r[g]=\log\widehat{e^{S_g}}$。对任何 $\epsilon>0$，在 $r^+$ 边缘有
$$
               \mathbb P\{K_{r^+}[g]>t^{2\lambda+\epsilon}\}
                                  \longrightarrow0 .                \tag{3}
$$
事实上对 $g=-\lambda f$，使用[虚径的特征函数](analytic.md#中心配分对数小于任意正幂)的同一确定表抽取。这次对 $K_r'(z)$ 用 $g=f$，目标线段为 $[-\lambda,0]$。在 $-1+\eta\le\Re z\le0,\ |\Im z|\le M$ 的矩形上仍有 $C_{M,\eta}t^2$ 上界，$\eta>0$ 取小。右侧边除有限个任意短的区间以外有固定界。其余三边的调和测度上界为 $\lambda/(1-\eta)+O(1/M)$：左侧由无穷条带控制，上下侧先在左半平面用半径 $M$ 的半圆弧控制。右侧小区间仍避开原点。按两常数定理，再令 $\eta$ 小、$M$ 大、区间短，得到所需次幂。$\lambda=0$ 时不需此项。

有正部分时，用 Hölder
$$
 K_r[g]\le (1-1/q)K_r[g_+/(1-1/q)]
                      +q^{-1}K_r[-q\lambda f] ,
$$
其中 $q>1$ 充分接近一。正方向用[次幂界 (3)](analytic.md#中心配分对数小于任意正幂)，负方向用上段，即得 (3)。由于 $2\lambda<\beta/4$，可取 $\gamma<1/4$ 使
$$
             E=\{K_{r^+}[g]\le \min(t_A,t_B)^\gamma\}
$$
有趋于一的质量。$K_{r}[g]$ 在实轴上仍因中心化而非负。

## 有界联动窗逼近

对整数 $m\ge1$ 和 $x\ge0$，设
$$
     P_m(x)=e^{-C_\lambda/m}
                     [1+\lambda(1-e^{-x/m})]^m,\qquad
     D_m=e^{-W_+}\big[(1+J_+)P_m(X)-P_m'(X)\big] .
$$
若 $\lambda=0$ 取 $C_\lambda=0$。一般 $P_m'/P_m=\lambda e^{-x/m}/[1+\lambda(1-e^{-x/m})]\in[0,\lambda]$，故 $D_m\ge0$。而
$$
 \begin{aligned}
     \log P_m(x)-\lambda x
          &\le -C_\lambda/m-c\lambda\min(x^2/m,x),\\
     \log\frac{1+J_+-P_m'(x)/P_m(x)}{1+J_+-\lambda}
          &\le C'_\lambda\min(x/m,1).
 \end{aligned}
$$
第一式用 $\log(1+y)\le y$ 及 $z-1+e^{-z}\gtrsim\min(z^2,z)$。在 $x\le m$ 完成平方；在 $x\ge m$ 用 $C'_\lambda-c\lambda m\le C''_\lambda/m$。取 $C_\lambda$ 充分大即有 (2) 的首行，并且在紧集上一致趋近。

写 $P_m(x)=\sum_{j=0}^m c_j e^{-jx/m}$。则
$$
   D_m=\sum_{j=0}^m c_j(1+J_++j/m)
                     e^{-L((g_++(j/m)f)/p)/\alpha}.
$$
每项都能用有速率的正势读数，参考积分之和为 $P_m(0)$。系数可带号，先固定 $m$ 后送场强即可。

## 用有界逼近作单侧比较

设 $\Delta=\log R+W$，则 $D_m e^\Delta\le B R$。按[截断两个边缘](clip.md#截断两个边缘)的同一证明，使用正的 $D_m$ 和 (3)，得到
$$
            \liminf\int_E D_m\Delta\,d\mathbb M\ge0 .
$$
该步所用磁化下降对 $g_+-\lambda f$ 由线性成立，其他出现的端窗全在上一段的非负表内。另一方面 $B R$ 在给定 $r^+$ 后的未归一积分为新场下 $m_{r^+}(f;tF)/t$，在原振幅律下趋于一。使用[换场归一](clip.md#截断两个边缘)时，纵窗沿线保持至少 $(1-\lambda)f$，解析论证不变。故
$$
   \limsup\int_E D_m(e^\Delta-1-\Delta)\,d\mathbb M
                                                \le1-P_m(0).
$$
用 $(e^{\Delta/2}-1)^2\le e^\Delta-1-\Delta$ 和 Cauchy，知在 $E$ 上 $D_m e^\Delta$ 与 $D_m$ 的一次绝对差的上极限至多 $2\sqrt{1-P_m(0)}$。$E^c$ 上 $B R$ 的质量由上述条件归一趋零，$D_m$ 有界。最后 $B R-D_m e^\Delta$ 非负，可由其总质量直接估计。令 $m\to\infty$，得 (2)。由 $W_+,X$ 的紧性及 $B$ 的正下界，(2) 首行还给 (1)。

条带左侧的调和测度导致 (3) 的 $2\lambda$。单凭本页不能把 $\lambda$ 增至任意小于一的常数。
