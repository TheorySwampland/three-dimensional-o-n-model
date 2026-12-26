# 多个电荷在磁化球面边缘的共同尺度

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge3$ 和任一有序逆温度。固定两两正交的电荷平面，$P_j$ 为相应投影，$T_j$ 为单位转动。写
$$
 I(x,b)=\sup_{\mu,H}
       \left[\sum_j x_j\mu_j+b\cdot H-
                \mathcal P\Big(\sum_j\mu_j T_j,H\Big)\right],
 \qquad \lambda=m/\rho,\qquad B=\frac{N-1}{12\pi}\lambda^{3/2}
$$
如[旋转矩阵插值](rotor.md)。取固定单位向量 $n$，令 $J=\{j:P_j n=0\}$。取趋向 $m n$ 的磁化约束 $b_t$，满足
$$
       t^{-1/4}P_j b_t\longrightarrow w_j\quad(j\in J),\qquad
       \frac{|b_t|-m}{\sqrt t}\longrightarrow d,
                  \qquad t\downarrow0.
$$

## 结论

任取固定电荷向量 $x$，或趋向给定 $x$ 的向量列，均有
$$
 \boxed{\quad
  \lim_{t\downarrow0}\frac{I(t x,b_t)}{t^{3/2}}
      =\max_{\substack{z\ge0\\ v_j^2\le\lambda z,\ j\in J}}
        \left[d z-B z^{3/2}
           +\sum_{j\in J}
                  \left(x_j v_j-\frac{|w_j|^2 v_j^2}{2m\lambda}\right)
        \right].
       \quad}                                                       \tag{1}
$$
$J$ 为空时仅保留 $z$。每个 $j$ 的最优 $v_j$ 可以在固定 $z$ 下单独求出。若 $w_j\ne0$，把 $m\lambda x_j/|w_j|^2$ 截到 $[-\sqrt{\lambda z},\sqrt{\lambda z}]$ 即可。这里计算的是联合压强的凸对偶，不声称有电荷与磁化的同时测量。

例如 $b_t=m n$ 时，(1) 还原[垂直平面的电荷代价](pole.md#正交化学势)。若仅一张平面且 $w_j=w$，则在 $b_t=(m+\sqrt t\,y)n+t^{1/4}w$ 下有 $d=y+|w|^2/(2m)$，对应[单荷过渡 (1)](tangent.md#结论)。

## 不垂直的平面

在对偶中仅保留表达式非负的测试。写 $l=|H|$。由增压至少为 $p(l)$ 和 $g(\|\mu\|_\infty)$、[刚度二次下界](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)，有
$$
   \|\mu\|_\infty\le C(t+\sqrt l),\qquad
   p(l)-m l+|b_t|l-b_t\cdot H
                   \le C(t^2+t\sqrt l+\sqrt t\,l).
$$
由[实场压强修正 (2)](../thermal/correction.md#结论)，$p(l)-ml$ 在原点等价于 $B l^{3/2}$，离开零后由凸性至少线性增长。故 $l=O(t)$，$\mu=O(\sqrt t)$。若 $l/t\to0$，则 $\mu=o(\sqrt t)$，此列的归一化贡献至多为零。

否则取子列 $l/t\to z>0,\ \mu_j/\sqrt t\to v_j$。第二个不等式给
$$
               H/l-b_t/|b_t|=O(t^{1/4}),
                      \qquad H/t\longrightarrow z n .
$$
按[多荷方向选择 (1)](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)，必要条件为
$$
         \max_{|a|=1}
           \left[m z\, n\cdot a+\frac\rho2\sum_j v_j^2|P_j a|^2\right]
                         \le m z .
$$
取 $a=n$ 给 $v_j=0$ 对 $j\notin J$，再从 $n$ 向每一张 $j\in J$ 平面旋转小角，得 $v_j^2\le\lambda z$。因此在求上界时可舍弃 $j\notin J$ 的所有化学势，其线性项为 $o(t^{3/2})$，增压只会减小。后一点由各平面反射和化学势方向凸性得出。求下界时亦可直接取这些参数为零。

## 共用的背景场

将 $J$ 中各平面和的正交补记为 $E$。调整 $H$ 的 $E$ 分量使之沿 $b_t$ 的 $E$ 投影，增压不变，对偶值不减。写 $h=|P_E H|,\ s_j=P_j H$。有
$$
  |P_E b_t|=m+\sqrt t
       \left(d-\frac1{2m}\sum_{j\in J}|w_j|^2+o(1)\right),
            \qquad h/t\to z,\qquad s_j=O(t^{5/4}).
$$
再取子列 $s_j/t^{5/4}\to a_j$。在全部 $v_j^2<\lambda z$ 的情形，将[多荷切向压强 (3)](rotor.md#有序实场下的横向扰动)用于 $P_E H$ 作背景，得归一化对偶表达式的极限
$$
       d z-\frac z{2m}\sum_{j\in J}|w_j|^2-B z^{3/2}
          +\sum_{j\in J}
              \left(x_j v_j+w_j\cdot a_j
                     -\frac{m|a_j|^2}{2(z-v_j^2/\lambda)}\right).
$$
对 $a_j$ 各自优化即为 (1) 的方括号。遇到边界时，在增压项中先把全部化学势乘同一固定 $c<1$，再送 $c\uparrow1$。边界处若 $a_j\ne0$ 就与非负性矛盾，若为零则相应二次项按零取值。因此上界成立。

下界任选 $z>0$、严格内部的 $v_j$、最优 $a_j$，按上述尺度进行对偶测试，所用背景方向总沿 $P_E b_t$。再由连续性逼近闭域即可。右侧因 $-B z^{3/2}$ 占优而取到最大值。
