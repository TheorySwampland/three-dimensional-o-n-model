# 三份实分量乘积的四阶累积量在所有位置非负

研究推导，待复核。有限图零场铁磁 XY，图、耦合、位置均任意。固定实单位轴，记分量为 $X_i$。取三份独立副本，令
$$
        T_i=X_i^{(1)}X_i^{(2)}X_i^{(3)} .
$$
这里取三个实数的积，区别于[三个复数乘积的实部](law.md)。后者在同点的四阶累积量为负。

## 任意四个位置

给定四个带标号的点 $a,b,c,d$，允许重合。记 $m=\langle X_aX_bX_cX_d\rangle$，三种配对的二点乘积记作
$$
         A_1=\langle X_aX_b\rangle\langle X_cX_d\rangle ,
             \qquad A_2,\ A_3\text{ 按另两种配对定义}.
$$
重排使 $A_1\ge A_2\ge A_3$。存在绝对常数 $c>0$ 使
$$
        \boxed{\qquad
             \kappa(T_a,T_b,T_c,T_d)
               =m^3-\sum_{i=1}^3 A_i^3
                  \ge c\,m A_2^2\ge0.
        \qquad}                                                     \tag{1}
$$
因而三份可分别使用不同图和不同耦合，只要求所选的各点在各自图上都有对应。此时四阶累积量仍非负，由 (1) 的 $m\ge(\sum A_i^3)^{1/3}$ 分别对三份使用再用 Hölder。

在同一图的证明中，令 $F_i$ 是对应配对的两点取正荷、另两点取负荷的复矩，例如 $F_1=c(a+b-c-d)$。由[双角定向数 (1)–(2)](../../../ising-to-o-n/work/switch/identity.md#四个外腿)，有
$$
        8m=F_1+F_2+F_3,\qquad 4A_i\le\sqrt{F_jF_k}
                     \qquad(\{i,j,k\}=\{1,2,3\}).
$$
第二式在两种定向数乘积上用 Cauchy。$m=0$ 时已得结论。否则将 $F_i/(8m)$ 重排成 $x\le y\le z$，三数非负且和为一。于是
$$
       \sum_i A_i^3/m^3\le8\big[(xy)^{3/2}+(yz)^{3/2}+(zx)^{3/2}\big],
                       \qquad A_2^2/m^2\le4xz\le4x .
$$
固定 $x$ 后，令 $s=1-x$，$u=\sqrt{yz}$。括号中量等于
$$
           u^3+x^{3/2}(s-u)\sqrt{s+2u}.
$$
对 $u$ 的导数是 $3u(u-x^{3/2}/\sqrt{s+2u})\ge0$，因 $u\ge x$。所以右边在 $y=z=(1-x)/2$ 最大。乘回八得到
$$
      (1-x)^3+4\sqrt2\,x^{3/2}(1-x)^{3/2}\le1-c_0 x
                                          \qquad(0\le x\le1/3).
$$
确实 $3-3x+x^2\ge 19/9$，而 $4\sqrt{2x}(1-x)^{3/2}$ 在 $x=1/4$ 取到最大值 $3\sqrt6/4<19/9$。取 $c=c_0/4$ 即证 (1)。

## 在假设开温带中的增长

取三维全格零场自由态，$\beta_\chi<\beta<\beta_c$，$G(x)=\langle z_x\bar z_o\rangle$，$g(r)=G(re_1)$，$D_j=2^{3j/2}g(2^j)$。写 $S_R=\sum_{x\in Q_R}T_x$。虽有[三层乘积的高斯尾](third.md#结论)，仍有
$$
       \boxed{\qquad
           |Q_R|^{-1}\kappa_4(S_R)
                    \gtrsim \sum_{j:\ 16\le 2^j\le R} D_j^6
                    \gg (\log R)^4 .
       \qquad}                                                      \tag{2}
$$
这里末项表示比值趋于无穷。确实在内半盒固定第一点，其余三点在距第一点 $[2^j/16,2^j/8)$ 的壳上任取。四点间的一范数距离均小于 $2^j$，故每种 $A_i\ge g(2^j)^2/4$。用 (1)，这组四点各有至少 $c g(2^j)^6$ 的贡献，其余所有项也非负。各层的选择互不相交，得第一个不等式。再用[假设温带的倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)中 $\sum_j D_j^{-2}<\infty$，在末半段指标上用 Hölder 即得第二个不等式。

在 $\beta=\beta_\chi$，不假设有开温带，仍有 $|Q_R|^{-1}\kappa_4(S_R)\to\infty$，只须上式首个不等式及[无界端点 (1)](../../../ising-to-o-n/work/large-charge/strictendpoint.md#定理)。因而这里并不把第四阶的发散本身作为两阈值不同的矛盾。即使平均第四累积量发散，与小实场的二次上界以及中心极限定标仍相容。
