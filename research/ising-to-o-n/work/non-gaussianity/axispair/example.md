# 一枚球面端和一个窗的锥条件仍容许反向斜率

**研究推导，待复核。** [单根公式](../spur/single.md#证明)留下一个问题。若当前活动端 $Y$ 在终窗实场 $t F_1$ 中的磁化为 $m(t)$，能否排除 $t m'(t)/m(t)$ 逼近 $-1$？下面构造两枚向量的正联合律，保留一枚端点的准确球面先验，具有场锥稳定逼近和非负配对系数，仍有这种斜率。[反向角检验](test.md)说明两批场腿之间的若干角不等式也可保留。本例没有给这份联合律构造铁磁球面图，不能据此否定真实图上的结论。

## 两窗联合律

固定整数 $N\ge2$ 及 $0<a<2/N$。令 $Y$ 为单位球面向量，$X$ 为独立标准 $N$ 维高斯。取 $b>0$ 充分小，乘以下方密度，置
$$
      W=1+\frac a2(|X|^2-N)+b\,Y\cdot X,\qquad
                    F=X+\epsilon Y,\qquad \epsilon=C_a b^3 .
$$
这里 $C_a$ 为任意固定正常数，下文 $b\downarrow0$。$W\ge1-aN/2-b^2/(2a)>0$，且给定 $Y$ 后均值为一。$Y$ 保留均匀球面边缘。用 $\langle\cdot\rangle$ 记新律。两向量共同转动不变。写
$$
       A(V\cdot V/2)=\int e^{V\cdot y}d\sigma(y),\qquad
       A(s)=\sum_{k\ge0}\frac{(s/2)^k}{k!\,(N/2)_k}.
$$
真实向量配分为
$$
 \boxed{\quad
     \langle e^{U\cdot F+H\cdot Y}\rangle
      =e^{U\cdot U/2}
          \left[(1+a\, U\cdot U/2)A(V\cdot V/2)
                       +b\,U\cdot V\,A'(V\cdot V/2)\right],
                      \quad V=H+\epsilon U .
       \quad}                                                       \tag{1}
$$
由高斯平移即得，复化后一切点积双线性。式中关于 $U\cdot U,H\cdot H,U\cdot H$ 的展开系数非负，故任意固定次数及实色的矩有非负指定配对展开。特别当两组非负窗的正负荷源分别取在 $F,Y$ 时各项系数非负。

令 $s=t^2/2$，$r=\langle Y_1 F_1\rangle=(b+\epsilon)/N$。则
$$
 \boxed{\quad
         \langle e^{tF_1}\rangle\longrightarrow e^s(1+a s),\qquad
         \frac{\langle Y_1 e^{tF_1}\rangle}{r t}\longrightarrow e^s .
         \quad}                                                     \tag{2}
$$
收敛在复紧集上一致，零点用连续延拓。第二式由 (1) 在 $H=0$ 取导数，用 $A'(0)=1/N$，$\epsilon/b\to0$。因而实场中
$$
          \lim_{b\downarrow0}\frac{m(t)}r=\frac{t}{1+a t^2/2},
    \qquad
          \lim_{b\downarrow0}\frac{t m'(t)}{m(t)}
                            =\frac{1-a t^2/2}{1+a t^2/2}\quad(t>0).
$$
$m(t)=\langle Y_1 e^{tF_1}\rangle/\langle e^{tF_1}\rangle$。由共同转动，该比值也是纵向协方差与横向二点之比。先取 $b\downarrow0$ 再取 $t\to\infty$ 就得到 $-1$。

保留 $\epsilon$ 的理由是第二荷确实非零。记 $z_Y=(Y_1+\mathrm iY_2)/\sqrt2$，$z_F$ 同理。$j\ge1$ 时
$$
           \langle z_Y^j\bar z_F^j\rangle
              =(\epsilon^j+j b\epsilon^{j-1})\,
                        \frac{j!}{2^j (N/2)_j}.
$$
确实在高斯积分中 $\bar z_X$ 的两腿不能互接，至多一枚接入 $b\,Y\cdot X$。$j=2$ 时得到 $\asymp b^4$，仍是 $o(r^2)$。与[单点双臂 (2)](../spur/barrier.md#单点时的下界)的四次幂量级相容。

## 整个场锥上的稳定逼近

对充分小的 $b>0$，(1) 具有[实铁磁图场锥](../../continuity/cone-source.md#实铁磁图)的无零点和稳定多项式逼近，包括两枚独立场的任意横向分量。下面直接证明。写
$$
       [u,v]=u_0v_0-u'\cdot v',\quad Q(u)=[u,u],\qquad
                         \mathcal C=\{u_0>|u'|\}\subset\mathbb R^N .
$$
用 $U=(-\mathrm i u_0,u')$，$V=(-\mathrm i v_0,v')$。只须在 $\Im u,\Im v\in\mathcal C$ 上证明，因 $V=H+\epsilon U$ 保持此条件。

由[单点稳定逼近](../../continuity/cone-source.md#单点逼近)，$A$ 的根均在负实轴。写为 $-\rho_j$，按模递增计重数。由 $A(t)\le e^{\sqrt{2t}}$ 于 $t\ge0$、系数非负及 Hadamard 分解，
$$
             A(s)=\prod_j(1+s/\rho_j),\qquad \rho_j\ge c j^2.
$$
后一个界在 $s=\rho_j$ 用 $2^j\le A(\rho_j)$ 即可。取 $A_m$ 为前 $m$ 个因子的积，置
$$
      D(s)=A_m'(s)/A_m(s)=\sum_{j\le m}\frac1{s+\rho_j},
      \qquad S=\sum_{j\le m}\frac1{|s+\rho_j|^2},\quad
              T=\sum_{j\le m}\frac{\rho_j}{|s+\rho_j|^2}.
$$
对所有非极点有
$$
                      |D(s)|^4\le C S T .                           \tag{3}
$$
确实前 $k$ 项用 Cauchy 得 $\sqrt{kS}$，尾部至多 $\sqrt{T\sum_{j>k}\rho_j^{-1}}\lesssim\sqrt{T/k}$。取 $k=\lceil\sqrt{T/S}\rceil$，$T/S\ge\rho_1$。

对 $s=-Q(v)/2$，$A_m(s)\ne0$。若 $Q(v)$ 实，则 $\Re v$ 与 $\Im v$ 正交，只可能有 $Q(v)<0$。定义
$$
                   w=vD(s)=B+\mathrm i C_0.
$$
这里 $B,C_0$ 为实向量。证明以下一致界，
$$
         C_0\in\mathcal C,\qquad
         \frac{[B,C_0]^2}{Q(C_0)}-Q(B)\le C_1.                     \tag{4}
$$
取实 Lorentz 变换将 $\Im v$ 化为 $(\tau,0)$，$\tau>0$，写 $\Re v=(x,y)$。此时
$$
    D(s)=T+\tfrac12(\tau^2+|y|^2-x^2)S+\mathrm i\tau xS,\qquad
    C_0=\tau\left(T+\tfrac12(\tau^2+|y|^2+x^2)S,\ x S y\right).
$$
因此 $C_0$ 在开锥中，且 $Q(C_0)\ge\tau^2|y|^2 ST$。再算
$$
               [B,C_0]^2-Q(B)Q(C_0)=\tau^2 |y|^2|D(s)|^4.
$$
用 (3) 得 (4)，$y=0$ 时左侧为零。

把 (1) 中 $A$ 换为 $A_m$。括号若为零，则令 $\delta=b/a$ 有
$$
                  Q(u+\delta w)=2/a+\delta^2 Q(w).
$$
写 $u+\delta w=P+\mathrm i R$，$Q(R)>\delta^2 Q(C_0)$。比较虚部，$[P,R]=\delta^2[B,C_0]$。相对时间方向 $R$ 分解 $P$，得
$$
 \begin{aligned}
       \Re Q(u+\delta w)
           &\le [P,R]^2/Q(R)-Q(R)\\
           &<\delta^2\left(\frac{[B,C_0]^2}{Q(C_0)}-Q(C_0)\right)
             \le\delta^2\Re Q(w)+\delta^2 C_1 .
 \end{aligned}
$$
当 $b^2 C_1<2a$ 时矛盾。最后以 $(1-Q(u)/(2m))^m$ 逼近高斯因子，同样在锥上无零。所得实多项式在复紧集上一致逼近 (1)，且换回两种荷源后仍为配平的非负系数多项式，故同一侧的多次非负方向偏导也保留相应稳定性或恒零。

这说明仅凭两窗的场锥、同一端点的球面恒等式和正配对项，不能从 (2) 推出 $a=0$。还需利用两窗以外的限制，或真实图给出的更强两窗不等式。
