# 从双流中点概率读出极限质量的偏差

**研究推导，待复核。** 取整数 $R\to\infty$，最近邻自由 XY 用[指数率定温](inversion.md)，或只需 $0<\beta_R<\beta_\chi$，$R m(\beta_R)\to\mu\in(0,\infty)$。温度下标省去时记 $\beta=\beta_R$，$g(n)=G_\beta(ne_t)$，$m=m(\beta)$，$\chi=\chi(\beta)$。临界磁单位为 $A_R=X_R/R^3$。本页不需要先验的临界幂律、热场或相关长度比较。

## 一个判据和定量的余项

令 $p_\beta(n)$ 是一份 $0\to2ne_t$ 有源流与一份真空流合并后，对一套平衡定向按入出半边均匀配对，所得开迹访问 $ne_t$ 的概率。具体算法是[双副本拆点 (4)](../../../ising-to-o-n/work/switch/identity.md#拆点与一次访问)，可在有限自由盒上计算再耗尽。定义
$$
 \begin{aligned}
 p_\beta(n)&=\frac{g(n)^2}{g(2n)},\
 L_{R,k}&=\sum_{j\ge k}2^{-j-1}
            \log^+\!\frac{A_R}{p_\beta(2^jR)},\
 d_R&=1+\log^+\!\frac{X_R}{Ra(\beta)},\qquad
 a(\beta)=\lim_{n\to\infty}e^{mn}\sum_{x_t=n}G_\beta(x).
 \end{aligned}
$$
这里 $\log^+ u=\max(0,\log u)$。分子的平方和分母各用**同一热温度**。普通单流的中点访问概率一般是另一项三点荷矩。

在[磁窗共同收敛列](limit.md)上，有以下精确判据。用 $B$ 表极限磁二阶位移矩的一半，$M$ 表极限可见质量。
$$
 \boxed{\begin{aligned}
 B>0&\quad\Longleftrightarrow\quad\limsup_R L_{R,0}<\infty,\\
 M-\mu
   &=\lim_{k\to\infty}\liminf_R L_{R,k}
    =\lim_{k\to\infty}\limsup_R L_{R,k} &&(B>0).
 \end{aligned}}                                                    \tag{1}
$$
若 $B=0$，每个固定 $k$ 上 $L_{R,k}\to\infty$。无论是否有非零极限，均有
$$
              L_{R,k}\lesssim_\mu 2^{-k}(d_R+k),
             \qquad d_R\lesssim_\mu \log(2R).                       \tag{2}
$$
因此判定 $B>0$ 可把总和截在 $2^j\le \log(2R)$，只测 $O(1+\log\log(2R))$ 个位置。判定 $M=\mu$ 时，若用截断，则将上限增加为 $2^j\le u_R \log(2R)$，其中 $u_R\to\infty$ 可任意慢。也可将两处 $\log(2R)$ 换成 $d_R$。

一个足够输入是对某个 $C<\infty$ 和 $0\le\alpha<1$，所有充分大的 $R$ 及上述扩大截断内的 $n=2^jR$ 有
$$
      \boxed{\quad p_\beta(n)\ge A_R\exp[-C(n/R)^\alpha].\quad}      \tag{3}
$$
这时沿所有收敛子列都有非退化及 $M=\mu$。例如 $p_\beta(n)\ge c A_R(R/n)^q$ 对任何固定 $q>0$ 即可。尚未对真实模型证明 (3)。下文也给出只测同一距离、不同温度的另一种充分条件。

## 幂二分解

$g(n)$ 是 $v^n$ 的正混合，支撑在 $[0,e^{-m}]$。于是 $g(n+1)/g(n)$ 不减，$g(2n+2)/g(2n)\ge(g(n+1)/g(n))^2$，即 $p_\beta(n)$ 不增。写
$$
 w_j=\log\frac{A_R}{p_\beta(2^j R)},\qquad
 b_j=\log\frac{A_R}{g(2^jR)} .
$$
则 $w_j=2b_j-b_{j+1}$ 不减。固定 $R$，由指数率定义 $2^{-j}b_j\to Rm$，故
$$
 \sum_{j\ge k}2^{-j-1}w_j=2^{-k} b_k-Rm,
 \qquad
 L_{R,k}=\sup_{l\ge k}\big(2^{-l} b_l-Rm\big) .                     \tag{4}
$$
后式用负项只可能在前缀出现，若无正项上确界为零。

有界 $L_{R,0}$ 由 (4) 保证 $g(R)\gtrsim A_R$。反过来，$B>0$ 给出 $g(2R)\gtrsim A_R$，而 $g(R)\lesssim A_R$，故 $w_j\ge w_0\ge-C$。于是
$$
       0\le L_{R,k}-(2^{-k}b_k-Rm)\le C2^{-k}.
$$
结合[固定距离非退化](limit.md#一个二阶矩与一个层谱检验)即得 (1) 第一式。若 $B=0$ 则 $g(tR)/A_R\to0$ 对每个固定正整数 $t$ 成立，否则可在相同极限的子列上用该非退化判据。故 (4) 给 $L_{R,k}\to\infty$。

当 $B>0$ 时，说明二次取极限精确读出 $M$。给定 $t=2^k\ge4$，在位移测度的盒 $t-2\le y_t\le t-1$、$|y_\perp|_1\le1$ 上原格点积均不小于 $g(tR)$。由[时间边缘 (4)](limit.md#一个二阶矩与一个层谱检验)，整段总量至多 $C e^{-Mt}$，故
$$
     \limsup_R g(tR)/A_R\le C e^{-Mt}.
$$
反向取 $t\le y_t\le t+1$，其中点积均至多 $g(tR)$。任意 $\epsilon>0$，这段总量至少 $c_\epsilon e^{-(M+\epsilon)t}$，去掉 $|y_\perp|_\infty>Kt$ 至多损失 $C e^{-MKt}$，取 $MK>M+\epsilon$。这个盒的边界为零测，因各坐标的非零层在极限均无原子。故充分大 $t$ 时
$$
    \liminf_R g(tR)/A_R\ge c'_\epsilon t^{-2} e^{-(M+\epsilon)t}.
$$
令 $k\to\infty$ 再送 $\epsilon\downarrow0$ 即得 (1) 的第二式。

## 多远以后无需再测

记 $H_n=\sum_{x_t=n}G_\beta(x)$。由[整层原子](inversion.md#整层谱的原子)，$H_n\ge a e^{-mn}$。对 $n\ge R$，用时间坐标压缩对 $0\le x_t\le n$ 作平均，再用[几何尾](limit.md#同一格距和磁单位)，
$$
   \sum_{x_t=n,\ |x_\perp|_\infty>l}G_\beta(x)
       \le C\chi e^{-ml}/n.
$$
因 $\chi\lesssim_\mu X_R$，取 $l=\lceil n+C_\mu R d_R\rceil$ 可以使该项至多 $a e^{-mn}/2$。剩下每项都至多 $g(n)$，故
$$
   p_\beta(n)\ge e^{mn}g(n)\gtrsim_\mu\frac{a}{(n+Rd_R)^2}.
$$
首个不等式是轴谱支撑的直接后果。因此 $w_j^+\le C_\mu(d_R+j)$。用 $a\ge1$ 和 $X_R\lesssim R^2$ 完成 (2)。与只用 $g(n)\ge g(1)^n$ 相比，此处没有留下随 $n$ 线性增长的对数代价。

## 中点对温度的比较

设沿这条列有非零临界分离二点，且临界极限协方差的总质量无穷。例如可用[双向磁场复返](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#结论)。这时 (3) 中的 $A_R$ 可换成 $p_{\beta_\chi}(n)$。为证此点，临界二点每个固定倍数轴距与 $A_R$ 可比。由[临界质量谱表示 (4)](../../../ising-to-o-n/work/non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)，若支撑离零，则全空间质量为接触系数加质量平方倒数的积分，有限。因此支撑下达零，极限轴向指数率为零。具体地，任意 $\epsilon>0$ 可取有限质量平方区间 $[0,\epsilon^2]$ 含正测度，在 $t\le y_t\le t+1, |y_\perp|_\infty\le1$ 用 Yukawa 核下盖得到
$$
    \liminf_R g_{\beta_\chi}(tR)/A_R
               \gtrsim_\epsilon (1+t)^{-1}e^{-\epsilon t}
                      \qquad(t=2^k\ge1).
$$
对临界的 (4) 取 $m=0$，同样有 $w_j\ge-C$，即知临界 $L_{R,k}$ 的迭代上极限随 $k\to\infty$ 趋零。对截断内各项用
$$
 \log^+\frac{A_R}{p_\beta(n)}
 \le\log^+\frac{A_R}{p_{\beta_\chi}(n)}
       +\log^+\frac{p_{\beta_\chi}(n)}{p_\beta(n)} .
$$
截断外用 (2) 即可。

特别地，如能证明 $p_\beta(n)\ge c p_{\beta_\chi}(n)$ 在全部所需二幂处成立，(1) 便给出非退化和准确质量。若此比较延至所有 $2^j n$，不用任何临界列假设，对冷热两份 (4) 的有符号级数直接相减还给
$$
                 g_\beta(n)\ge c e^{-mn} g_{\beta_\chi}(n).
$$
这只是一项待证输入的后果。逐边增大耦合时中点概率不总是递减，比如保留端点直接连边，使指定的第三点最初孤立，再逐条开启从它到两个端点的边，访问概率由零变成正值。因此不能把所需的齐次比较直接归给 Ginibre 单调性。
