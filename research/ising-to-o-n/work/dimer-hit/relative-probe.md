# 一个磁窗的四阶量控制所有观测点的相对响应

本页不使用大分量极限、图的大小限制、耦合单调性或角度的有符号比较。取任意有限零场铁磁球面图，整数 $N\ge2$，同一坐标 $X_i=s_i^1$。对非负窗口 $V$ 写 $X_V=\sum_i V_iX_i$，
$$
 \begin{gathered}
    \chi_V=\langle X_V^2\rangle,\qquad
       \chi_{iV}=\langle X_i X_V\rangle,\qquad
       m_i(r;V)=\frac{\langle X_i e^{rX_V}\rangle}
                                 {\langle e^{rX_V}\rangle},\\
       D_V=-\tfrac13\operatorname{cum}_4(X_V),\qquad
       \delta_V=D_V/\chi_V^2\quad(V\ne0).
 \end{gathered}
$$
允许 $i$ 完全在窗口外。这里的 $D_V$ 与[实场逆矩阵](saddle-field.md)中的点积记号不同。

## 相对估计

固定 $U\ge0$，$U\ne0$。对**所有** $0\le V\le U$，所有观测点 $i$，以及任意 $r\ge0$，有
$$
       \boxed{\qquad
          \frac{r\chi_{iV}}{1+r^2\sqrt{D_U}/2}
                         \le m_i(r;V)\le r\chi_{iV}.
          \qquad}                                                   \tag{1}
$$
完全不需要 $\chi_{iV}$ 的下界。以任意非负权对观测点求和亦然。特别地，若某列图及窗口上 $\delta_U\to0$，则在幅度 $r=t/\sqrt{\chi_U}$ 下，所有非零线性响应的相对误差在每个固定有界 $t$ 区间一致趋零。

反过来，若在任一这样的子窗与单个观测点上，已知
$$
    m_i(t/\sqrt{\chi_U};V)
       \le (1-\eta)\frac{t\chi_{iV}}{\sqrt{\chi_U}},
    \qquad 0<\eta<1,\quad t>0,\quad \chi_{iV}>0 ,
$$
则原窗口满足
$$
                       \delta_U\ge\frac{4\eta^2}{t^4(1-\eta)^2}.      \tag{2}
$$
这个判据允许观测点随体积变化，连同线性响应本身衰减到零。关键仍是获得严格且一致的**相对**压低。只知道无场二点的绝对上界通常不足以直接给出 (2) 的假设。

## 证明和全部奇阶导数

先取 $U,V$ 各坐标严格正。由[平面荷的极点表示](cubic/charge-pole.md#结论)，对 $z\ge0$，
$$
 F_V(z)=\langle e^{\sqrt{2z}X_V}\rangle
                =\prod_j(1+z/R_j),\qquad
       g_i(z)=\frac{m_i(\sqrt{2z};V)}{\sqrt{2z}}
                     =\sum_j \frac{a_j(i)}{z+R_j}.
$$
所有 $R_j>0$，$a_j(i)\ge0$，且 $\sum_i V_i a_j(i)=1$。因而
$$
 \chi_V=\sum_j R_j^{-1},\qquad D_V=\sum_j R_j^{-2},\qquad
       -g_i'(0)=\sum_j a_j(i) R_j^{-2}
                   =-\tfrac13\operatorname{cum}(X_i,X_V,X_V,X_V).
                                                                    \tag{3}
$$
特别地 $D_V$ 关于非负坐标逐项不减，因为其第 $i$ 个偏导是 $4(-g_i'(0))$。故 $R_j^{-1}\le\sqrt{D_V}\le\sqrt{D_U}$。在 $g_i$ 的每个分式中取这个上界，按 $g_i(0)=\chi_{iV}$ 求和就得 (1)。若有零权或观测点在窗外，对两个窗口同时加 $\epsilon\mathbf1$，再由有限图读数和导数的连续性去掉 $\epsilon$。特别地，当 $\chi_{iV}=0$ 时真实响应也恒为零。

对每个整数 $k\ge1$，同样得到
$$
 0\le (-1)^k\,\operatorname{cum}
       (X_i,\underbrace{X_V,\ldots,X_V}_{2k+1})
       \le \frac{(2k+1)!}{2^k}\,\chi_{iV}\,D_U^{k/2}.                \tag{4}
$$
沿任意未知符号的实观测列求和时，右侧要对该列逐项取绝对值，不能声称相对误差在有正负相消的观测上仍成立。

## 单点幅度给出的下界

还可用 $|X_i|\le1$ 单独控制 $g_i$ 的曲率。当 $\chi_{iV}>0$ 时，$1/g_i(z)$ 在 $z\ge0$ 凹。这可对级数求导用 Cauchy 不等式 $2(g_i')^2\le g_i g_i''$ 验证，等价地也可将各项按初始值重权后用 Jensen 不等式。因此
$$
 \frac{1}{g_i(z)}
           \le\frac1{\chi_{iV}}+
                     \frac{-g_i'(0)}{\chi_{iV}^2}\, z .
$$
另一方面 $1/g_i(z)\ge\sqrt{2z}$。代入 $z=2/\chi_{iV}^2$ 得
$$
           -g_i'(0)\ \ge\ \tfrac12\chi_{iV}^3,\qquad
     -\operatorname{cum}_4(X_U)\ \ge\
                     \tfrac32\sum_i U_i \chi_{iU}^3 .               \tag{5}
$$
后式是 (3) 按 $U$ 求和。更一般地，若在正场上有 $m_i(r;U)\le b_i(r)$，则
$$
 -\operatorname{cum}_4(X_U)\ge
    3\sum_{i:\chi_{iU}>0} U_i\chi_{iU}\,
        \sup_{r>0}\frac2{r^2}
          \left(\frac{r\chi_{iU}}{b_i(r)}-1\right)_+.                \tag{6}
$$
各点可独立选择有界场区间或单个 $r$ 作下界。按 $a_j(i)/(\chi_{iV}R_j)$ 重权后用 Jensen，(4) 左侧的量还至少为
$(2k+1)!\,\chi_{iV}^{2k+1}/4^k$。含零权时仍用上述连续性。单独的 (5) 和[增广给出的改进](saddle-field.md#零场的四阶后果)在扩散窗口上均可能比方差平方小一个趋零因子。
