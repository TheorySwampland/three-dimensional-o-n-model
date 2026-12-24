# 局部修正的误差再取一次倒数

研究推导，待复核。以下采用[未归一的两端响应](joint.md)，$|\beta-NG_0|\le C_0$，记 $F$ 为[格点修正核](shift.md#两个格点核)，$G=U/b,\ b=\beta/N$，$g$ 是零场周期极限。取 $A=\langle a\rangle\le C\sqrt N$，则
$$
   \boxed{\qquad
        |\beta\mathcal L g(a)-N\mathbf1_{a=0}-F(a)|
                                      \lesssim_* \frac1{N A}.
   \qquad}                                                         \tag{1}
$$
以往[局部界](site.md#结论)给右侧 $O_*(1/N)$。现在的误差在半径 $R$ 的盒中乘格林核只花费 $O_*(R/N)$。由于 $F$ 在大半径还能给三次倒数，内外分割在 $R=\sqrt N$ 即可达到 $O_*(N^{-1/2})$。

## 两端响应在原点

只在 $A$ 超出固定对数幂时证明。令 $r=\lfloor N^{3/4}\rfloor$，用中心零、半径 $r$ 的对角测试作用于[未归一方程 (4)](joint.md#第一遍反演)。分部费用为 $O_*(r^{-2})$，去掉两接触行的截断也只付 $O_*(r^{-2})$，均在 $O_*(1/(NA))$ 内。为处理 $E$ 及换核，在 $Q_{cA}$ 内另用远端为 $a$ 的归一化计算。这里 $g(a)\asymp A^{-1}$，因为[局部输入](site.md#有序点)给 $\|g-G\|_\infty\lesssim_*1/N$。于是
$$
  |D_i|\lesssim_* A^{-1}(K(i)+A^{-2}),\qquad
     |\sum\rho E|\lesssim_* A^{-1}(s^{-2}+N^{-1})                 \tag{2}
$$
在此内区成立，$\rho$ 是尺度 $s$ 的双窗口。第一式用[旧尺度界](weak.md#尺度及记号)，第二式用[双窗口 (1)](weak.md#结论)，都乘回 $g(a)$。这里 $H=|a|_\infty\lesssim\sqrt N$，取 $s\le cA/\log^5(2N)$，按[整段温区的说明](site.md#有序点)只需把该文的 $O(1/N)$ 输入放成 $O_*(1/N)$。

在较大距离 $l\le c A/\log^5(2N)$、两点间距 $s$ 时，(2) 乘测试质量 $O(s^2/l)$ 每层至多 $O_*(A^{-1})$。更远处用[未归一两窗 (2)](joint.md#记号与估计)，每层至多 $O_*(l^{-1}+N^{-1/2}+\sqrt l/N)=O_*(A^{-1})$。因此 $E/N$ 的代价足够小。换核用行和上界，需估计 $\sum_{|i|\le Cr} K(i)|D_i|$。在 $|i|\le c A$ 用 (2) 得 $O_*(A^{-1})$。以外用[两端局部化 (1)](joint.md#记号与估计)，至多
$$
    O_*\left(\sum_{|i|>c A} K(i)^2+\sum_i K(i)K(i-a)+r N^{-3/2}\right)
                                      =O_*(A^{-1}).
$$
故以 $\Phi$ 表示[未截断的六维核](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)，有
$$
           D_0=2\sum_q[\Phi_{0q}g(q-a)+\Phi_{aq}g(q)]
                                      +O_*(1/(NA)).                 \tag{3}
$$

## 消去局部常数

写 $w=g-G$。由 $|2-\delta-D^*_0|\lesssim_*1/N$、[主项卷积](shift.md#全格上的局部主项)及 $D^*_0=2\sum_q\Phi_{0q}$，(1) 要估计的有符号量为
$$
  2\sum_q\Phi_{0q}(w(a)-w(a-q))-2\sum_q\Phi_{aq}w(q)
                                      +O_*(1/(NA)).
$$
后一行核绝对和 $O(A^{-2})$，故足够。前一行 $|\Phi_{0q}|\lesssim\langle q\rangle^{-5}$，用到 $|q|\le c A$ 时
$$
                   |w(a)-w(a-q)|\lesssim_* |q|/(NA).
$$
事实上在 $Q_{2c A}(a)$ 内 $|w|\lesssim_* 1/N$，而由[原局部修正](site.md#结论)及 $F$ 的三次倒数，
$|\mathcal Lw|\lesssim_*1/(NA^3)+1/N^2\lesssim_*1/(NA^2)$。
取半径 $c A$ 的截断格林表示，将一阶差分移给格林核，核差绝对和 $O(A)$，截断余项的权差绝对和 $O(1/A)$，即得所需估计。远尾直接用 $w$ 的一致界。这证明了 (1)。
