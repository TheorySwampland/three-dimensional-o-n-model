# 有号报告的方向由一个逐点内积决定

**研究推导，待复核。** 用[有号报告的不动零集](../forecast/divisor.md#每份报告的管)的三维零场单位球面、固定有限整数 $N\ge3$、周期磁化率端点 $\beta_*$ 原温度的周期极限，假定 W，取 $3/2<\rho<2$ 宽纪录和相应的共同子列。以下用固定闭盒 $D$ 和主特征值单位的极限磁核 $G$。整个函数 $\Phi$ 按所引页在主窗磁亏损的四次根尺度定义，已经扣除二次项。

## 不用选报告的判别式

令
$$
    J=\operatorname{diag}(1,-1,\ldots,-1),\qquad
    \mathscr C=\{f\in C(D,\mathbb R^N): f_0>|f'|\},\quad
    \mathcal A=-JG .
$$
所有锥不等式逐位置取，$f'$ 是空间色部分。$G$ 对每根色轴分别作用。取任一实连续场 $F$，要求在 $\partial D$ 的一个内邻域上 $F_0>|F'|$。记 $z=G F$。则
$$
 \boxed{\begin{gathered}
    z\in\mathscr C,\qquad F(x)^\top J z(x)>0\quad(x\in D)\\
    \Longrightarrow\quad
       \Phi(a+\mathrm i F)\ne0
                         \quad(a\in C(D,\mathbb R^N)).
 \end{gathered}}                                                     \tag{1}
$$
具体地，上面两项条件恰好刻画 $F$ 能否写成
$$
           F=(I+Q\mathcal A)^{-1}n,\quad n\in\mathscr C,\quad
           Q=B^\top B,\quad I+B\mathcal A B^\top\succ0               \tag{2}
$$
其中 $B$ 为[逐点报告](../forecast/bent.md#设定)，可选有限行，支撑在开盒内的固定紧集。严格算子不等式表示有一致正底。这个描述没有要求 $F$ 自身全在未来锥内。

## 加常数杀死率

置 $G_b=(I+bG)^{-1}G$，下标在本页表示只在 $D$ 内加常数杀死率 $b\ge0$。它保持逐点非负，且
$$
          \min_D G_b\mathbf1>0,\qquad
          \|G_b\|_{\infty\to\infty}\le 1/b\quad (b>0).
$$
确实 $G$ 是[正 Yukawa 混合的势核](../slow/ball.md#结论)限在盒上，可吸收一份正常数改时间单位。对在 $D$ 内的总时长 $L$ 用 Feynman–Kac，$G_b\mathbf1$ 是 $(1-e^{-bL})/b$ 的均值。$G\mathbf1$ 有正下界及有限上界，$\mathbb E L^2=2G^2\mathbf1$ 有界，故下界对固定 $b$ 一致。$G$ 在连续函数空间紧，由截去近对后作一致逼近可见。在二阶空间上它紧且非负，且 $G^2$ 从二阶空间有界地映入连续函数，见[格胞核](../forecast/divisor.md#初始极限)。$G_b$ 用同一空间上的逆，非零特征问题可在连续空间检查。具体对有界连续的乘子 $M$，若 $u=G_b M u$ 且 $u$ 二阶可积，则
$$
             u=G(M-bI)G(M-bI)u
$$
连续，仍用 $G$ 核的两重卷积及近对截断。以下把标量算子按各色延拓。$G_b$ 将严格未来场送入严格未来场，因为它是正核且 $G_b\mathbf1$ 有正底。

对任意连续逐点半正定阵 $Q$，选 $\lambda>2\sup_x\|Q(x)\|$。则
$$
                        \lambda I+QJ
$$
逐点保持闭未来锥。确实对锥内 $w$，像的时间分量非负，由 $|w|\le\sqrt2 w_0$ 即得。像的 Lorentz 平方至少为
$\lambda^2 w^\top Jw+(2\lambda-\|Q\|)(Jw)^\top Q(Jw)$，故非负。

## 锥内解与报告的正底

先设 (2) 成立。把 $Q$ 换成 $tQ$，$0\le t\le1$，由报告的正底有连续解
$$
     F_t=(I-tQJG)^{-1}n,\qquad
     z_t=G F_t=G_\lambda[n+(\lambda I+tQJ)z_t].
$$
在 $t=0$ 时 $z_t$ 严格在锥内。若有首次到边界，由右边保锥和 $G_\lambda n$ 的严格性又回到内部。这不可能，故 $z=z_1\in\mathscr C$。而
$F^\top Jz=n^\top Jz+(Jz)^\top QJz>0$。这一方向未用 $B$ 每行的具体形式。

反之，只要 $F-QJz=n\in\mathscr C$ 且 $z=G F\in\mathscr C$，就自动有报告的正底。确实对任意 $b\ge0$，
$$
         z=G_{\lambda+b}[n+bz+(\lambda I+QJ)z] .
$$
在连续空间用以 $z$ 为序单位的范数，取满足 $-c z\le_{\mathscr C} u\le_{\mathscr C} c z$ 的最小 $c$，不等号按闭锥取。该范数与一致范数等价。保锥算子 $G_{\lambda+b}(\lambda I+QJ)$ 对 $z$ 的像至多为 $(1-\delta_b)z$，其中 $\delta_b>0$，由 $G_{\lambda+b}(n+bz)$ 严格在锥内。这给出严格收缩。因此 $u=G_b QJ u$ 无非零解，因它等价于上述算子的不动点方程。二阶空间上也成立。对任意 $Q=B^\top B$，于是
$$
                         I-BJG_bB^\top
$$
没有零特征值。这是一条连续自伴路径，每项均为恒等加紧算子，$b\to\infty$ 时依算子范数回到恒等。故 $b=0$ 处有正底。

## 逐点只需两行

现在设 (1) 左侧成立。取小常数 $\epsilon>0$，在整个 $D$ 上
$$
            d=F-\epsilon e_0,\qquad d^\top Jz>0 .
$$
这里 $e_0$ 是时间色单位向量。令 $r=(z_1/z_0,1,0,\ldots,0)$。则 $r^\top Jz=0$，且 $r^\top Jr$ 一致严格为负。取充分大固定 $L$，两个向量
$$
                  b_\pm=(d\pm Lr)/\sqrt{2d^\top Jz}
$$
均为严格类空向量。它们满足
$\sum_\pm b_\pm b_\pm^\top Jz=d$。取连续截断 $0\le\chi\le1$，开盒紧支，除 $F$ 已在未来锥的边界带外都为一。矩阵
$Q=\chi\sum_\pm b_\pm b_\pm^\top$ 使
$$
          n=F-QJz=(1-\chi)F+\chi\epsilon e_0\in\mathscr C.
$$
用开盒内的 Gevrey 截断逼近 $\sqrt\chi$，并用多项式一致逼近 $b_\pm$，令两份近似的乘积为报告行。每一份多项式仍严格类空，因此可写作正倍数乘 $(-\sinh q,\cosh q\,j)$，$|j|=1$，允许截断后倍数为零。参数有界。可选 Gevrey 阶二的截断，例如用归一化的 $\exp[-1/(1-|x|^2)]\mathbf1_{|x|<1}$ 经缩放作卷积。由严格性，改后用同一 $F,z$ 仍有 $n\in\mathscr C$。前节给出正底，故满足 (2)。用[整个函数的无零管 (3)](../forecast/divisor.md#每份报告的管)得到 (1)。

对于纯时间方向，原先的锥内积判别还不允许 $F_0$ 改号。[两个色方向合并](scalar.md)后就能用实有号窗。
