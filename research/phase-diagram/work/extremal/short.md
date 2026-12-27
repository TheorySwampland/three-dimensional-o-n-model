# 短热核并联的全部次数及任意串并外接

研究推导，待复核。固定 $d\ge3$、$p\ge2$，用[并联热核的一致估计](saddle.md)的 $a=(d-2)/2,\ \sigma=(p-1)a>0,\ T=\max_\ell t_\ell,\ R=(\sum t_\ell^{-1})^{-1}$。把 $p$ 条时间 $t_\ell>0$ 的球面热核并联，$h_n$ 为该核归一化后的第 $n$ 阶球谐，$\lambda_n=n(n+2a)$。

## 结论

存在 $T_0(d,p)>0$，只要 $T<T_0$，不限制各时间比，**同时对所有** $n\ge1$ 有
$$
  \boxed{\quad
       h_{n+1}^{\,1/\lambda_{n+1}}>
                             h_n^{\,1/\lambda_n}.
         \quad}                                                       \tag{1}
$$
并且可在[外接图](transmit.md)中将这一整块换成一条热核，在最终的 $g_1$ 匹配后所有 $g_j,\ j\ge2$ 都不增。这个结论对应于[长时间](long.md)以外的另一端，在高次随 $1/R$ 变化或更快增长时仍适用。

## 连续的次数参数

置 $w_n=2R(n+a)$，$B_K$ 如[Abel 系数](abel.md#精确系数)。定义
$$
        D(w)=\frac1{\sqrt{4\pi R}}\int_{-\pi}^{\pi}
             e^{-v^2/(4R)}
             \frac{B_K(w+\mathrm i v)}
                        {C_{\mathbf t}\exp((w+\mathrm i v)^2/(4R))}
                         \,dv .
$$
这是实轴上为实的偶整函数。在格点上应用[精确系数 (1)](abel.md#精确系数)并将积分线移至实部 $w_n$，得到
$$
                      h_n=e^{-R\lambda_n}
                              \frac{D(w_n)}{D(w_0)} .                \tag{2}
$$
不要求移动直线的公式在非格点也给球谐。

对某个固定 $\eta>0$，在 $|\Im w|\le\eta$ 上一致有
$$
                    D(w)=P(w)^\sigma(1+O(T)),\qquad
                        P(w)=w/(2\sinh w).                           \tag{3}
$$
确实在 $|v|\le\delta$ 用[主段估计 (1)](saddle.md#结论)，以 $P(w)^\sigma$ 为单位取到 $v$ 的一次 Taylor 项，奇部积分为零，二阶余项给 $O(R)$。余项常数一致，因 $P$ 在较小固定横带的对数导数及其导数有界。外段设 $w=u+\mathrm i y$，用[离主角估计 (2)](saddle.md#结论)取角间隔 $\delta/2$，$|y|\le\eta$。除去 $P(w)^\sigma$ 后指数模上界为
$$
             C\exp\left(((v+y)^2-v^2)/(4R)-c_{\delta/2}/R\right).
$$
只需 $\eta$ 取得充分小，整个外段包括 $1/\sqrt{R}$ 都可忽略。这样即使 $T/R$ 无界，(3) 也有 $O(T)$ 而无额外的次数费用。

## 一份严格的曲率

取实轴上为实的对数 $Q=\log D$。由 (3) 及 Cauchy 估计
$$
              Q(w)=\sigma\log P(w)+O(T)
$$
在实轴上一致成立，误差的任意固定阶导数也是 $O(T)$。令 $F(x)=Q(\sqrt x)$，$x\ge0$。在任一固定的 $[0,A]$，同一估计可对 $x$ 求两次导数，零附近由余项偶解析直接得到。利用双曲正弦的 Euler 乘积，
$$
             \frac{d^2}{dx^2}\log P(\sqrt x)
                         =\sum_{j\ge1}\frac1{(x+\pi^2 j^2)^2}>0 .
$$
所以先固定 $A$ 再令 $T$ 充分小，$F$ 在该段严格凸。

只需证明从 $x_0=w_0^2$ 出发的割线斜率在整个 $x>x_0$ 上严格递增。对于 $w=\sqrt x\ge\sqrt A$，其导数符号等于
$$
 \begin{aligned}
        (x-x_0)F'(x)-F(x)+F(x_0)
       &=\frac{w^2-w_0^2}{2w}Q'(w)-Q(w)+Q(w_0)\\
       &=\sigma w/2+O_{d,p}\big(\log(2+w)+wT\big).
 \end{aligned}
$$
只须先将 $A$ 固定充分大，再缩小 $T_0$ 即全为正。由 (2) 有
$$
         \frac{\log h_n}{\lambda_n}
          =-R+4R^2\frac{F(w_n^2)-F(x_0)}{w_n^2-x_0} .
$$
这就证明 (1)。根比较给 $h_{n+1}/h_n\ge h_n^{(\lambda_{n+1}-\lambda_n)/\lambda_n}$，故 $h_n e^{s\lambda_n}\ge1$ 后保持不降。为说明外接所需的小于一的水平，另见下节。

## 外接所需的水平

写 $A_n=-\log h_n/\lambda_n$，$b_n=(\log h_n-\log h_{n+1})/(\lambda_{n+1}-\lambda_n)$。若 $w_{n+1}^2\le A$，则 $b_n$ 不增，因上节的真实凸性。若 $w_n\ge\sqrt A/2$，上节大参数界还给
$$
                   \lambda_n(A_n-b_n)\ge c_{d,p} w_n .
$$
确实割线函数对 $x$ 的导数在 $x\in[w_n^2,w_{n+1}^2]$ 上至少 $c_{d,p}x^{-3/2}$，代回两个相邻 $A_n$ 的差并用
$A_n-b_n=\lambda_{n+1}(A_n-A_{n+1})/(\lambda_{n+1}-\lambda_n)$ 即得。

若[替换判据](replace.md#判据)在某个 $s>0$ 及 $c\ge c_*(s)$ 上失败，取两段严格下水平集之间峰的最左端 $n$，有
$$
      b_{n-1}<s\le b_n,\qquad h_n e^{s\lambda_n}\ge c_*(s).
$$
于是 $w_{n+1}>\sqrt A$，故 $w_n\ge\sqrt A/2$。又 $s\ge R$，因为 (2) 中 $Q$ 在正半轴严格递减。在任意固定紧区间由 $Q'(w)/w$ 趋于 $\sigma(\log P)'(w)/w<0$，零处按极限；大 $w$ 则由 $Q'(w)=-\sigma+O(1/w+T)$。

此处用替换判据本身的部分和下界，不只保留其中的第零项。对所有 $s\ge R$，一致有
$$
       c_*(s)=\inf_{m\ge0}
          \frac{\sum_{j=0}^m D_j h_j}
               {\sum_{j=0}^m D_j e^{-s\lambda_j}}
                          \ \ge\ 1-o(1)\qquad(T\to0).
$$
这里 $D_j$ 是球谐维数。确实 $j\le R^{-2/3}$ 时 $w_j=O(R^{1/3})$，故 $h_j e^{R\lambda_j}=1+o(1)$，而此后分母的全部尾和一致为 $o(1)$，用 $D_j$ 的多项式增长即可。与 $h_n e^{s\lambda_n}\le e^{-c_{d,p}w_n}$ 矛盾。由此有外接替换，亦不要求时间比有界。
