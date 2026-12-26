# 大磁密度下 Maxwell 余项与磁源斜率

**研究推导，待复核。** 取[原 GG 的齐次物理压强](../convex/constant.md#结论)。每层先送周期体积，再去格距，以下只对这份连续代价取大密度。记
$$
      C=c_e^2=e^2/(4\pi^2),\qquad Q(B)=\frac{|B|^2}{2C},
      \qquad J_t(B)=A(t,B)-Q(B).
$$
$B$ 是单位磁通为一的三分量密度，$t$ 是原反项上的物理质量平方增量。固定 $t_0\in\mathbb R$。

## 结论

存在 $K<\infty$，使一切 $t\ge t_0$、$B,z\in\mathbb R^3$ 及 $H\in\partial_B A(t,B)$ 满足
$$
 \boxed{\begin{aligned}
   0\le J_t(B)&\le K\big(|B|+|B|^{3/2}\big),\\
   |H-B/C|&\le K(1+\sqrt{|B|}),\\
   |J_t(B+z)-J_t(B)|
       &\le K |z|\big(1+\sqrt{|B|}+\sqrt{|z|}\big).
 \end{aligned}}                                                    \tag{1}
$$
这里不要求 $A$ 可微，也不使用小源三次假设。

## 先提高质量再以凸性返回

真空热压强记 $P$，采用零点切线减除。由[固定磁密度原子及凸性](../insertion/burden.md#同时的曲线聚点)与[唯一极限](../convex/constant.md#结论)，$t\mapsto P(t)-J_t(B)$ 凸，且 $J_t(B)$ 非负、随 $t$ 不增。对充分大的 $s$，由[连续零源 Hessian (2)](../guard/equality.md#结论)在共轭式中有
$$
   J_s(B)\le \frac{w_{s+}^{-1}-1}{2C}|B|^2
     =\left(\frac{\pi}{12}+o(1)\right)\frac{|B|^2}{\sqrt s}
                               \qquad(s\to\infty).
                                                                    \tag{2}
$$
这里 $w_{s+}$ 是右侧真空的 Maxwell 留数。确实 $G(s,H)\ge Cw_{s+}|H|^2/2$ 对全部 $H$ 成立，取共轭即得第一步。第二步用[留数的首项](../convex/residue.md#结论) $1-w_{s+}\sim e^2/(24\pi\sqrt s)$，故误差与 $B$ 无关。

令 $b=|B|$，对大 $b$ 取 $s=b$。以 $s$ 为中点用上面的凸性，
$$
  J_t(B)\le J_{t_0}(B)
   \le 2 J_s(B)-J_{2s-t_0}(B)
                        +P(t_0)+P(2s-t_0)-2P(s).
$$
由 (2) 和[大正质量热压强](../gauge/asymptotic.md#结论) $P(s)\sim s^{3/2}/(6\pi)$，
$$
   \limsup_{b\to\infty}\ \sup_{\substack{|B|=b\\t\ge t_0}}
          \frac{J_t(B)}{b^{3/2}}
       \le \frac{\pi}{6}+\frac{2^{3/2}-2}{6\pi}.
$$
关键是 $Q$ 已从固定密度的压强中精确减去，故丢掉的是 $-J_{2s-t_0}$。在有界密度段用 $A(t_0,\cdot)$ 的凸性和原点值即可得 (1) 第一行。这一常数只作上界使用。

## 余项的斜率

由[周期双副本二差](../convex/constant.md#导数与平台)，减去平行四边形恒等式后仍有
$$
         J_t(B+z)+J_t(B-z)-2J_t(B)\le 2J_t(z).
$$
固定单位向量 $u$，写 $d_j=J_t(B+2^j u)-J_t(B)$。在 $B+2^j u$ 使用上式得
$$
             d_j\le\tfrac12d_{j+1}+J_t(2^j u).
$$
取 $1+b\le 2^m<2(1+b)$，由 (1) 第一行，
$$
       d_0\le 2^{-m}d_m+\sum_{j<m}2^{-j}J_t(2^j u)
                       \le K'(1+\sqrt b).
$$
因 $H\cdot u\le A(t,B+u)-A(t,B)$，故
$(H-B/C)\cdot u\le d_0+1/(2C)$。对所有单位向量取上确界得到第二行。有限凸函数限制在一段上绝对连续，沿 $B+s z$ 的可微点，其一维导数等于任一支撑向量与 $z$ 的内积。积分即为第三行。

## 点核内的扰动

特别地，若 $g_b(x)=b x/(4\pi|x|^3)$，$0<r\le1$，$w\in L^2(B_r;\mathbb R^3)$，则
$$
 \begin{aligned}
 \int_{B_r}|J_t(g_b+w)-J_t(g_b)|\,dx
    &\le K'\left[(r^{3/2}+\sqrt{|b|r})\|w\|_{L^2(B_r)}
                      +r^{3/4}\|w\|_{L^2(B_r)}^{3/2}\right]\\
    &\le \delta\|w\|_{L^2(B_r)}^2
                         +K_\delta(r^3+|b|r) \qquad(\delta>0).
 \end{aligned}                                                     \tag{3}
$$
第一步用 $\int_{B_r}|g_b|=|b|r$ 及 Hölder，第二步用 Young。未对两个可能发散的单独积分分别取极限。若 $w$ 在球内无散，则每个正内半径的同心球壳上 $\int g_b\cdot w=0$，因为 $g_b$ 乘球壳指示恰是一份截平径向势的梯度。可用支在略小外球的梯度逼近，并以二阶可积性传至外壁。于是扣掉同心纯点费用后，壳内 Maxwell 项只留 $\|w\|_2^2/(2C)$，余下误差由 (3) 控制。
