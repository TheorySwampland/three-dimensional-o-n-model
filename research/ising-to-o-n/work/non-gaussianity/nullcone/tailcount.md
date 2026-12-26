# 以同一位置的删除差控制割面大计数

**研究推导，待复核。** 用[水平副本移动](hop.md)的真空概率 $p\,d\lambda$，参数 $1/8\le s\le1/4$、$-1\le t\le0$。每点自环均参加，移动水平边可以只取任意预定子集。设 $u(y,k)$ 为复函数，$\int |u|^2 p\,d\lambda=1$，令 $\nu=|u|^2 p\,d\lambda$。写
$$
   d_i=\int |\nabla_{y_i}u|^2p\,d\lambda,\qquad
   b_i=\mathbb E\sum_{e\ni i:\ l_e>0}
                l_e\, |u(y,k)-u(y,k-\partial e)|^2 ,
$$
期望包括实际的移动副本数 $l_e$。对割面每个点 $i$ 和 $M\ge2$，有
$$
 \boxed{\begin{aligned}
     \int_{k_i\ge M} k_i\,d\nu
         &\le C b_i+C\exp[-c M\log M],\\
     \int_{|y_i|\ge M}|y_i|^2\,d\nu
         &\le C d_i+C\exp[-c M^2] .
 \end{aligned}}                                                    \tag{1}
$$
常数与截面无关。于是用[同一时刻](hop.md#已移动副本上的形式)取归一荷态，$\sum_i(d_i+b_i)\lesssim E_q$。这里不用一个点是邻域内的最大值。

## 配对换成自环

记 $n_i$ 为割边原先的隐轴纵副本数。$k_i=n_i+\sum_{e\ni i} l_e(\partial e)_i$。在给定全部 $y,k$ 后有
$$
                \mathbb E[n_i(n_i-1)\mid y,k]
                       \le C\mathbb E[l_{ii}\mid y,k].               \tag{2}
$$
事实上将右半积分写成[带号腿的匹配](step.md#右半图的移动副本)。$n_i$ 对应留给右半图的剩腿数。在 $i$ 选择两枚不同的有序剩腿，改为一个同点对。除去 $Z_i^2$ 后半积分不减，因为给定可见投影后，符号展开的奇偶约束不变且 $|Z_i|\le1$。新增同点对给固定正因子 $2s/\beta$，逆向只须选择是哪一个同点对及两个次序。这给 (2)。也可在原来的纵割上以两枚副本换掉一枚移动自环，记录 $k$ 完全不变。

设 $B(M)=\nu(k_i\ge M)$。用 $n_i\le1+n_i(n_i-1)$、(2) 和 $M\ge2$，有
$$
 \begin{aligned}
        \int_{k_i\ge M}k_i\,d\nu
        &\le C\mathbb E\sum_{e\ni i:\ l_e>0}
                     \mathbf1_{k_i\ge M}l_e |u(y,k)|^2\\
        &\le C b_i+C B(M-2).
 \end{aligned}                                                       \tag{3}
$$
第二行先用两倍平方和换成 $u(y,k-\partial e)$。按[实际删除差 (2)](hop.md#已移动副本上的形式)的计数换元，费用为 $s$ 乘前向权 $c_e L_0(k+\partial e)/L_0(k)$，后者由[逐条系数 (1)](step.md#逐条系数)至多为常数。每点只接有界条边。这证明 (3)。由 $B(M)\le C(b_i+B(M-2))/M$，在 $[M/2,M]$ 上每次减二迭代，并用 $B(M/2)\le1$，得 (1) 第一行。小 $M$ 直接由 (3) 处理。

## 实坐标的尾

给定其它记录，$y_i$ 的条件律为均值位移不超过固定常数的正态混合。在 Lebesgue 密度 $P$ 上有 $|\nabla\log P+y_i|\le C$。对只在该坐标变化的光滑紧支 $w$ 分部，用 Cauchy 吸收一半二次项，得到
$$
          \int |y_i|^2|w|^2P
                 \le C_0\int (|\nabla w|^2+|w|^2)P .
$$
可先大球截断再送半径至无穷。令 $F(x)=\int_{|y_i|^2\ge x}|y_i|^2\,d\nu$，取 $w=u\chi(|y_i|^2)$，$\chi$ 在 $x-H$ 以下为零，在 $x$ 以上为一，斜率至多 $2/H$。对其余坐标取回平均，在 $x\ge2H$ 时
$$
                F(x)\le C d_i+C(H^{-2}+H^{-1}) F(x-H).
$$
取固定充分大的 $H$ 使第二项系数小于二分之一。由起始的 $F(0)\le C(1+d_i)$ 即得 (1) 第二行。

因而任一方形 $D$ 在局部最大计数或最大记录模长至少 $M$ 上的 $\nu$ 质量至多
$$
            C\sum_{i\in D}(b_i/M+d_i/M^2)
                        +C|D|e^{-c M\log M}.
$$
若需加固定宽度的光滑实截断或整数截断，差分的增量次数至多二，将 $M$ 换成 $M-2$ 即可。上述不等式不保证任意高次的带权梯度有界。
