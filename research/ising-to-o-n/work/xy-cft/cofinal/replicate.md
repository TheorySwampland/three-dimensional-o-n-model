# 用同一批实位置的两场方差消去线性项

**研究推导，待复核。** 取[有号表](average.md#有号表)中的正距物理互信息。这里改用[全部阶数输出的距离](match.md#统一阶数的距离)，无需另选网格逼近精度。测量位置数显式给出。亦可在同一份[规范分槽](split.md#一份有限分槽)中操作。关键是两场比较时把**同一个输出算子**放到两场各自的真空上估计方差。

## 一份试验的多次放置

固定正离有界开片 $A,B$，按[有限图册](arc.md#结论)取形状。记
$$
           J(P)=I_P(A:B),\qquad \lambda=1+\log K,
$$
$K$ 为两场各自的[产品上盖常数](first.md#正离物理片给出统一产品上盖)的共同上界。将两片收入同一半径 $r$ 的方框。取整数 $N\ge1$，作 $N$ 份刚性平移。所有 $2N$ 个开片闭包互离，同一对仍可在 $r$ 框内。记这些方框的中心为 $x_l$，要求
$$
    |x_l-x_j|_\infty\ge 8r\quad(j\ne l),\qquad
               \sup_l\sum_{j\ne l}\frac{r}{|x_l-x_j|_\infty}\le C_0 .
                                                                    \tag{1}
$$
可在步长 $10r\lceil\sqrt N\rceil$ 的方格上取边长为 $\lceil\sqrt N\rceil$ 个格点的方阵中的任意 $N$ 个点，$C_0$ 为绝对常数，总框半径 $O(Nr)$。按壳对行求和，每一层至多付 $8/(10\lceil\sqrt N\rceil)$ 即可。

令 $d_N(P,Q)$ 为这 **$2N$ 个开片各自独立输出**的整份联合态集之间的双向 Bures 距离，对所有有限输出阶数取上确界。按[全表匹配 (2)](match.md#统一阶数的距离)它随场连续。则
$$
           \boxed{\qquad |J(P)-J(Q)|
                      \le C\lambda\,\frac{d_N(P,Q)}{\sqrt N}
                   \qquad\text{若 }d_N(P,Q)\le1 .
                          \qquad}                                   \tag{2}
$$
更精确可把距离取为从信息较大的一方向较小一方的单向距离。对于 $d_N<\sqrt2$，右边另除以 $1-d_N^2/2$ 也给一般上盖。$C$ 只依赖 $C_0$。

## 两份联合态的方差

在两场上各有一组实际读数，所有对应阶数相同。记整张输出态为 $\rho,\sigma$，第 $l$ 对边缘为 $\rho_l,\sigma_l$。取 $0<t<1$，置
$$
       m_l(t)=(1-t)\rho_l+t\sigma_l,\qquad
       H_l(t)=\log m_l(t)-\log m_{l,A}(t)-\log m_{l,B}(t).
$$
对数在支撑上取值，补角置零。每个 $m_l(t)$ 受 $4K$ 倍一份产品态支配，取两端各自两份参考的算术平均即可。由[真实边缘乘积的相对谱 (2)](score.md#真实边缘乘积的相对谱)或[两侧谱尾 (2)](first.md#两侧谱尾)，有
$$
      \operatorname{Tr} m_l(t) H_l(t)^2\le C\lambda^2,\qquad
      \operatorname{Var}_{\rho_l} H_l(t)\le\frac{C\lambda^2}{1-t},
      \qquad
      \operatorname{Var}_{\sigma_l} H_l(t)\le\frac{C\lambda^2}{t}.
                                                                    \tag{3}
$$
此处同一枚 $H_l(t)$ 在两场上都可测。没有要求两个场在第 $l$ 对上使用同一命名的仪器。

对同一场的不同方框，协方差可通过各自实际的保幺完全正映射拉回。两框各自拉回后的量是相应方框内的一枚自伴算子，方差不增，由 Schwarz 即得。故用[真平面的最大相关 (1)](../../ising-ii/maximal.md#结论)，
$$
   |\operatorname{Cov}_{\rho}(H_l(t),H_j(t))|
               \le C \frac{r}{|x_l-x_j|_\infty}
                                     \frac{\lambda^2}{1-t}
                             \qquad(j\ne l).
$$
对物理方框使用该估计时先为两侧的自伴收缩及真空上的作用作[有限表强星实现](../comparison/tilted.md#物理读数的支撑)，再回到原格最大相关。可以略扩方框保留固定严格余量，传递后任意缩小，所得是物理方差而非算子范数。较大的自伴算子先除以各自的范数。用 (1) 及 $\sigma$ 的同一估计，得到
$$
     X(t)=\frac1N\sum_l H_l(t),\qquad
     \operatorname{Var}_\rho X(t)\le\frac{C\lambda^2}{N(1-t)},\qquad
     \operatorname{Var}_\sigma X(t)\le\frac{C\lambda^2}{Nt}.           \tag{4}
$$

## 一次比较全部阶数

设 $d=d_{\rm B}(\rho,\sigma)$，取两份纯化 $\xi,\zeta$ 的内积为 $p=1-d^2/2$。对任一自伴 $X$，分别从 $\xi$ 和 $\zeta$ 向 $\langle\xi,X\zeta\rangle$ 展开，得
$$
       p|\operatorname{Tr}(\rho-\sigma)X|
          \le\sqrt{1-p^2}\big(\sqrt{\operatorname{Var}_\rho X}
                                  +\sqrt{\operatorname{Var}_\sigma X}\big).
                                                                    \tag{5}
$$
确实两侧的中心化向量各同相应纯化正交，配另一纯化只用正交分量。沿输出状态的算术线段，对互信息求导，有
$$
        \frac1N\sum_l(I_{\sigma_l}-I_{\rho_l})
                    =\int_0^1\operatorname{Tr}(\sigma-\rho)X(t)\,dt .
$$
在开区间内各核固定。由 (4)、(5) 右侧可按 $t^{-1/2}+(1-t)^{-1/2}$ 支配，端点用有限维熵连续性。因而左侧绝对值至多 $C\lambda d/(p\sqrt N)$。

在 $P$ 上取任意接近 $J(P)$ 的一对实际试验，各位置用平移的同一对。对 $Q$ 取整张表的近下确界匹配。每个 $I_{\sigma_l}\le J(Q)$，不需反向匹配这批已选的读数。先用上式再送精度即证 (2) 的单向版。交换两场得全部结论。若取同一中点 $t=1/2$ 的一次读数，则由[中点一阶式 (4)](midpoint.md#同一联合态上的多个边缘)和距离在取边缘下收缩，另有
$$
 \left|\frac1N\sum_l(I_{\sigma_l}-I_{\rho_l})
                   -\operatorname{Tr}(\sigma-\rho)X(1/2)\right|
                                      \le C d^2 .
$$
这一版的二次系数不依赖 $K$。它也可用于[同一批分槽的两份试验](average.md#共同分槽和有号比较)，对每一平移副本在对应的格子内取两态共同的有限逼近，单份方框中的各输出仍满足 (3)–(4)。

## 势的固定精度版本

对[有号表的逼近 (5)](average.md#对内在势的含义)，使用[固定回路 (1)](short.md#固定物理半径比)，$\tau>0$ 小时可以取 $h\asymp\tau/\log(e/\tau)$。有限张正距普通试验的系数绝对值和 $W_\tau\lesssim1/h$。写 $\Lambda_\tau=\sum_j|c_j|(1+\log K_j)$。各项可以独立选位置表，令 $D_{\tau,N}$ 为对应 $d_N$ 的最大值。则
$$
       \boxed{\quad
       |m(P)-m(Q)|\le C\tau+
              C\Lambda_\tau D_{\tau,N}(P,Q)/\sqrt N
                  \qquad(D_{\tau,N}\le1).
               \quad}                                               \tag{6}
$$
特别取 $N=\lceil(1+\Lambda_\tau)^2/\tau\rceil$，得
$$
              |m(P)-m(Q)|\le C\tau+C D_{\tau,N}(P,Q)^2 .
$$
末式对 $D_{\tau,N}>1$ 可由势有界补齐。此处无须对不同符号的试验先找同一根位移向量。所用代价是距离在许多平移副本上计算，不能当成一份试验的距离。即便对彼此独立的 $N$ 个复制态，小距离也可以增大到原来的 $\sqrt N$ 倍。故 (6) 尚不推出对一份固定度量的一阶驻值。
