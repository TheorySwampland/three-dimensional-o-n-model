# 删柱能量作用于平面磁窗只留两个空间矩

**格点推导，待复核。** 延续[带标记的删柱](marked.md)。取物理能带 $P=P_{u/R}$，$u$ 固定，$R\to\infty$。单点能量差仍记 $D_i=H(\Lambda)-H(\Lambda\setminus\{i\})$，只读它在原能带上的配对及带有固定磁乘子的配对。取 $Z_j=e^{i\theta_j}$，或取任一实分量。设 $b_R>0$ 满足 $R b_R\to\infty$。例如纯幂单位 $R^{-\Delta}$ 且 $\Delta<1$ 即可。

## 平面伸缩

对平面试函数令
$$
     T_R(f)=R\sum_i f(i/R)D_i,\qquad
     \Phi_R(g)=\frac{1}{R^2 b_R}\sum_j g(j/R)Z_j ,
$$
其中 $f\in C_c^2(\mathbb R^2)$，$g$ 有界且紧支。所有交换子按先在未压缩的代数中作两次序之差、再压缩和耗尽的约定。定义
$$
 \begin{aligned}
    M_0(j)&=\sum_{|h|_\infty\le R} P[D_{j+h},Z_j]P,\\
    M_a(j)&=\sum_{|h|_\infty\le R} h_a P[D_{j+h},Z_j]P
                            \qquad (a=1,2).
 \end{aligned}
$$
这三者范数一致有界，且
$$
 \boxed{\quad
   P[T_R(f),\Phi_R(g)]P
       =\frac1{R b_R}\sum_j (f g)(j/R) M_0(j)
          +\frac1{R^2 b_R}\sum_{j,a}(g\,\partial_a f)(j/R) M_a(j)
                       +O_{u,f,g}\big((R b_R)^{-1}\big).
            \quad}                                                  \tag{1}
$$
误差为算子范数。特别，两支撑有正物理距离时整个交换子趋零，这一结论对任意随 $R$ 变化的能带向量成立。

确实，若 $i,j$ 限于某一固定物理盒，$d=|i-j|_\infty$，则
$$
          \|P[D_i,Z_j]P\|\le b(d),\qquad
             \sum_{h\in\mathbb Z^2}(1+|h|_\infty^2)b(|h|_\infty)<\infty .
$$
对大 $d$ 这是[端点操作 (2)](marked.md#带标记的两组操作)，因为 $u/R\le C u/d$；小 $d$ 用[固定邻距](marked.md#固定邻距的补充)。展开交换子后，丢掉 $d>R$ 的代价至多
$C R b_R^{-1}\sum_{d>R} d b(d)\le C/(R b_R)$。其余逐项对 $f$ 在 $j/R$ 处作一阶展开，以 $d^2/R^2$ 控余项即可。矩的截断半径可换成任意固定正倍数的 $R$，误差同阶。

## 平移定标仍需的两项

若 $f=1$ 于 $g$ 支撑邻域，则第二项消失。此时 $T_R(f)$ 在磁窗上的作用与真实时间平移 $R H$ 相同到 $o(1)$，恰要求
$$
          \left\|\frac1{R b_R}\sum_j g(j/R)
               \sum_{0<|h|_\infty\le R}P[D_{j+h},Z_j]P\right\|=o(1).
                                                                    \tag{2}
$$
这是因为零位项已经精确等于 $P[H,Z_j]P$。允许以固定倍数 $c T_R(f)$ 做定标时，在内和前补 $c$，另加 $(c-1)P[H,Z_j]P$ 即可。对非平坦 $f$，若要保留纯粹的逐点时间导数，还须控制 (1) 的一阶项。平移协变和横向反射把它化成对单一方向 $a=1$ 的平面平均检验；空间向量的反射奇性本身并不保证这个量小于 $b_R$。本页没有假设两项已取等，也未得到 $T_R(f)$ 自身的能带范数界。
