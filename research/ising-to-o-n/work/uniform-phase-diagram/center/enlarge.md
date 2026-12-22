# 将角积分用于更大的盒

沿用[对数衰减](decay.md)的三维最近邻模型，固定整数 $N\ge3$，$m_\beta=0$。取[窗口总变差](smooth.md)中的 $b=2,\ c=N-2$ 和 $\gamma$，设 $0<\theta\le 1/3$。写
$$
                  a_*=\frac{4\theta\gamma}{9(1+\gamma)} .
$$
以下为研究证明，待复核。

## 结论

对任意 $0<a<a_*$，存在 $\epsilon>0$ 使
$$
     \boxed{\qquad
        f(t)=\frac{2g(t)}{t^2}
            \le \widehat{\mathcal K}_{11}(0,t^a,t^a)+Ct^\epsilon
            = F(t^a)+Ct^\epsilon,\qquad 0<t\le1 .
        \qquad}                                                     \tag{1}
$$
因此 $N\ge4$ 时，[对数衰减 (1)、(2)](decay.md#结论)及随机半边长结论可取
$$
                  0<\nu<\frac{\log\lfloor N/2\rfloor}
                                   {\log(1/a_*)}.
$$
特别采用[统一指数](../ordering/bubble.md#结论) $\theta=1/126$，当 $N\ge7$ 有 $1/a_*=1701/4$，故 **$N\ge852$ 的每个零磁化点，普通自由盒在固定原点沿全部整数半边长收敛到唯一平移不变 Gibbs 态**。有界长宽比的居中自由长方体也成立。这将[原先的分量数限制](decay.md#结论)从 $1136$ 降到 $852$。仍无 $5\le N\le851$ 一般零磁化点的全列结论。

## 只需一侧的二阶矩

固定
$$
                  3a/2<p<\frac{2\theta\gamma}{3(1+\gamma)},
                            \qquad 6p<1 .
$$
这里采用上述统一指数，或更一般的 $0<\theta\le 1/3$。按[平面角积分](angle.md)的记号取 $l=\lceil t^{-p}\rceil$，给定任意固定边表 $|A|\le1$，对 $\mu_M$ 作 $e^{t^2 H_l(A,s)/2}$ 倾斜得到 $\lambda$。该文 (2)、(3) 只须 $t l^6$ 足够小，仍有 $D(\lambda\Vert\mu_M)\le CV t^2$。

$V_D^+$ 是 $D^+$ 中两维投影表的同一个非负函数。取 $M\to\infty$ 时，各 $D^+$ 重数有界，块数与 $V/l^3$ 同阶。由[窗口式 (1)](smooth.md#结论)，
$$
      \limsup_M\operatorname{av}_D
          \|\lambda_{u_{D^+}}-(\mu_M)_{u_{D^+}}\|_{\rm TV}
                 \le C l^{3/2}t^{\theta\gamma/(1+\gamma)}
                 \le C t^{\epsilon_0},\qquad \epsilon_0>0 .
$$
在各块上分别最大耦合，不要求这些耦合相容。在投影表不同时只用倾斜侧的非负性，另一侧按[未倾斜的四次矩](angle.md#二按一个平面比较全部盒子)有 $\mu_M[(V_D^+)^2]\le C l^6$。两次 Cauchy 给出
$$
    \limsup_M V^{-1}\sum_D(\mu_M V_D^+-\lambda V_D^+)
                            \le C t^{\epsilon_0/2}.
$$
这里投影不相同时不需比较两个角核。接触项照原文用一次投影输运。于是[角积分 (1)](angle.md#结论)在这里的 $p$ 范围内仍成立，一致于全部 $A$。

在[有限频率比较](frequency.md)中，$p$ 的上限只用于刚替换的角积分，其余选参只需 $p>3a/2$。故得到 (1)。后续[两个方向的迭代与柱端积分](decay.md#一两个方向的迭代)只需将 $2\theta/9$ 换成 $a_*$。在 $\lfloor N/2\rfloor>1/a_*$ 时可取 $\nu>1$，即得全列结论。
