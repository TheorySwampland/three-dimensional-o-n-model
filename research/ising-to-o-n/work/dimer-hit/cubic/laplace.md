# 谱余项的 Laplace 正性

## 一个由迹读出的条件

沿用[谱余项流](../flow.md#记号及条件)的 $r_i,b_i[V],h_i[V],E_i[V]$。取 $N=2\alpha\ge2$，$V$ 为任意实列。先假设 $0<r_1<\cdots<r_n$。记
$$
            J(s)[V]=\sum_i e^{-s r_i} E_i[V]\qquad (s\ge0).
$$
检验条件
$$
                   J(s)[V]\ge0\qquad(s\ge0,\ V\in\mathbb R^n).
                                                                       \tag{1}
$$
[全部前缀半正定](../../infrared/spectral-residue.md#一个充分的谱条件)由分部求和推出 (1)。(1) 又蕴含 $E_1\succeq0$，只须把 $e^{s r_1}J(s)$ 送到 $s=\infty$。因此若 (1) 对任意允许图成立，由[首根切向比较](../orthogonal.md#用最大值原理消去重复标记)及[增添弱边的推论](../leaf.md#对两键下界的含义)，有任意图的相应两键上、下界。以下证明 (1) 的保持性与若干等价读法，未证明其在一般图上成立。

由[虚场下的等价读法](../leaf.md#虚场下的等价读法)，对 $x<r_1$，
$$
 \begin{aligned}
 T_{\mathbf1}(V;x)
   &=\int_0^\infty e^{xs}\,[J(s)[V]+J_0(s)[V]]\,ds,\\
 J_0(s)[V]&=\sum_i(\alpha-1+r_i s)b_i[V]^2e^{-r_i s}.
 \end{aligned}                                                        \tag{2}
$$
确实第二行的变换等于
$\sum_i[\alpha/(r_i-x)+x/(r_i-x)^2]b_i[V]^2$。定义扣除第二行后的差
$$
             D(V;x)=T_{\mathbf1}(V;x)
                         -\int_0^\infty e^{xs} J_0(s)[V]\,ds .
$$
则 (1) 等价于 $\partial_x^k D(V;x)\ge0$ 对每个 $k\ge0$ 及 $x<0$ 成立。一边直接求导。反向给定 $s>0$，有
$$
     J(s)[V]=\lim_{k\to\infty}
       \frac{(k/s)^{k+1}}{k!}\,\partial_x^k D(V;-k/s).
$$
只须把第 $i$ 项写成 $(1+s r_i/k)^{-k-1}E_i[V]$，再由连续性补 $s=0$。

特别地，(1) 保证 $T_{\mathbf1}$ 及其全部 $x$ 导数在 $x<r_1$ 上半正定，包括[方向导数](../leaf.md#一条边的一阶作用) $K_{x,\mathbf1}=\partial_x T_{\mathbf1}$。即使只要求 $J+J_0$ 半正定，也能推出 $E_1\succeq0$。先取 $b_1[V]=0$ 后乘 $e^{s r_1}$ 趋于无穷，再对任意 $V$ 减去 $b_1[V]\mathbf1$，利用 $E_1$ 的平移不变性即可。下节的保持性针对 (1) 本身。

## 公共增量下的保持

条件 (1) 在独立直和及加入共同高斯增量时保持。直和从[谱余项的直和公式](../flow.md#直和与树)立得 $J=J^{(1)}+J^{(2)}$，右边分别在对应分块上取值。这里先要求直和两块的根彼此不重合。

对公共方差 $t$，固定 $V$，下面略去方括号。由[封闭方程](../flow.md#余项的封闭方程)及其源项的前缀符号，
$$
 \dot E_i=\sum_{j\ne i}\frac{2(r_i E_j-r_j E_i)}{(r_i-r_j)^2}+S_i,
 \qquad
 S(s)=\sum_i e^{-s r_i} S_i\ge0\quad(s\ge0),\qquad S_1\ge0 .
$$
因此 $f(s)=\sum_i e^{-r_i s}$ 时，$J$ 满足
$$
 \partial_t J(s)=s^2 J'(s)+(2-\alpha-2n)s J(s)
              +2\int_0^s[-f'(s-v)]v J(v)\,dv+S(s).                 \tag{3}
$$
此处撇号表示对 $s$ 微分。事实上[留数方程 (5)](residue.md#更弱的-laplace-条件)只用根流及同一交换项。把该式的 $2r_i$ 源项改成 $S_i$ 即得 (3)。

令 $E_i^\epsilon$ 解同一线性方程，初值增加 $\epsilon$，源项增加 $2\epsilon r_i$。其变换 $J^\epsilon(s)$ 在初时严格正，乘 $e^{s r_1}$ 后在无穷处也严格正。若在某个时刻处处非负，(3) 中的源项因增加了 $-2\epsilon f'(s)$ 而严格正，故有限零点处的时间导数严格正。无穷处的零条件是 $E_1^\epsilon=0$，此时
$$
       \dot E_1^\epsilon
        =2r_1\int_0^\infty s e^{s r_1}J^\epsilon(s)\,ds
                    + S_1+2\epsilon r_1>0 .
$$
同一紧化论证给出严格正性保持。有限时间上所有系数连续有界，令 $\epsilon\downarrow0$ 得到 (1)。

对重根情形可以只断言 (2) 中 $T_{\mathbf1}$ 的各阶符号以及其他对多项式系数连续的推论，按[单根逼近](../flow.md#直和与树)传递即可。这里不需要给出碰撞根内部单独的 $E_i$。
