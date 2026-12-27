# 只读一张分散的子表时允许接近一次幂的查签数

**研究推导，待复核。** 在[幂次个指定符号](twinleaf.md)中令 $d=0$。这时只要控制指定位置自身的磁核和二荷权，位置数量可以由排列决定。

## 位置条件

取该页 $N=3,4$、$0<\eta\le1/100$，$\rho=1+\eta$ 的二荷纪录，任意两根 $i,j$。仍有 $m^3\ge Y$ 的最小间隔，计入根与读点之间的距离。$A$ 为所查符号位置，$W$ 是[普通距离矩阵](twinword.md#确定点表)，$M_{uv}=b(R/(|u-v|_\infty\wedge R))^\rho$。只取不同点。假设
$$
   \|W_{A\cup\{i,j\}}\|_{\rm HS}
      + \max_{v\in A\cup\{i,j\}}\sum_{u\in A,u\ne v} M_{vu}
      + \left(\sum_{u,v\in A,u\ne v} M_{uv}^2\right)^{1/2}
                                                \le C R^{-\eta}.
                                                                    \tag{1}
$$
则对任意符号取值 $\sigma$，以 $X$ 表[真实和上的归一化远对](twinleaf.md#结论)，
$$
       \boxed{\quad
            |\mathbb E[X\mid\xi_A=\sigma]-\mathbb E X|
                                           \lesssim_\eta R^{-\eta/2}.
               \quad}                                               \tag{2}
$$
事实上按[固定次截断](twinleaf.md#先把次数截在固定处)，(1) 的第一项处理高阶。余下的[树求和](twinleaf.md#余下的混合求和)中只有 $E=\varnothing$。在根块删掉一条长边，剩下每一枚所查点用 (1) 中项；其它块的第一条边连同根用末项的平方。固定全部次数以后才选最短距离的小幂。分别对 $Z=1,X$ 求和相除即可。

## 例如一张较粗的网格

若
$$
          |A|\le R^{1-3\eta},\qquad
                |u-v|_\infty\ge R^{2/3}
                     \quad(u,v\in A,\ u\ne v),
$$
则 (1) 成立。这两个条件不加强两根到 $A$ 的距离。确实 $W_A$ 的 Hilbert–Schmidt 范数至多 $C |A|^{2/3}R^{-2/3}\le C R^{-2\eta}$。其余两项限制到 $A$ 内时都至多
$$
            C b R^{\rho/3}|A|^{1-\rho/3}
                              \lesssim R^{-2\eta+\eta^2}.
$$
最后一步用 $b\lesssim1/R$。加进两根时，各根附近半径 $R^{2/3}/3$ 内至多一枚读点，额外单项至多 $C/m+C b(R/m)^\rho\lesssim R^{-\eta}$，由 $m^3\ge R^3 b^2$ 及纪录 $b\gtrsim R^{-1-\eta}$ 可得。其它距离的堆积计算保持。

由此在[双空孔的必要下界](twinsparse.md#必须检出的异常量)中，每棵只返回已查符号函数的决策树，只要每条分支的点位满足 (1)，叶上的远对密度就一致接近初值。允许按查到的签值安排不同的下一点。这个结论容许查到 $R^{1-3\eta}$ 个互相分散的位置，尚未允许在这些分支之后再读取全部剩余符号的定次多项式；后者可用[近平方根深度](twinsearch.md)。
