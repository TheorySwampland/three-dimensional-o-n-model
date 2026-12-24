# 极点检验中的单轴转移

**研究推导，待复核。** 以下仅假定固定有限 $N\ge3$ 的一列有限零场铁磁图满足[一个高斯向量及其二次型 (1)](polemode.md)，包括各固定阶矩。由该文，有可积二荷纪录时 W 必提供这样的图。这里给出有限图上一个三步协方差检验。它与[分色转移的近一谱](../replica/channel.md)使用同一单轴核，要求的近一方向由一枚具体的条件磁化率指定。

## 两个可观测的数

令 $a^j_i=(s_i^j)^2$，任一单轴表的边缘律为 $\nu$。记
$$
 \begin{aligned}
      P\varphi(a^1)&=\mathbb E[\varphi(a^2)\mid a^1],&
      U(a^1)&=\mathbb E[M_1^2\mid a^1],\\
      V&=P U,& L(a)&=\sum_i H_i(a_i-1/N),\qquad
      T=\sum_{j=1}^N M_j^2 .
 \end{aligned}
$$
其中 $M_j=\sum_i F_i s_i^j$，$F,H$ 是非负权。$P$ 在 $L^2(\nu)$ 上自伴，在任意 $L^p(\nu)$ 上收缩，$p\ge1$。$U$ 是给定半径 $\sqrt{a_i}$ 的 Ising 磁二点；$V$ 是给定半径 $\sqrt{1-a_i}$ 的 $O(N-1)$ 图中一根实轴的磁二点。确实给定所有绝对值后该轴的条件磁二点仍只读自身绝对值。由其余轴的对称性，$P L=-L/(N-1)$ 在每张图上精确成立。

记 $T_*(a)=U(a)+(N-1)V(a)$。任意有限 $p\ge1$ 下
$$
 \boxed{\qquad
   U(a^j)-M_j^2\to0,\qquad
   T_*(a^j)-T\to0,\qquad
   T_*(a)-N[U(a)-L(a)]\to0
                     \qquad\text{于 }L^p .
       \qquad}                                                       \tag{1}
$$
第一项在二阶已由[条件符号 (3)](polemode.md#条件符号的后果)给出，因为给定全部绝对值和给定一根轴的绝对值表所得的该轴条件磁二点相同。高阶由磁矩插值得到。读 $e_j e_j^{\mathsf T}-I/N$ 的无迹式，得 $N[U(a^j)-L(a^j)]-T\to0$。而 $T_*(a^j)=\mathbb E[T\mid a^j]$，条件收缩即证 (1)。特别是同一份非退化的 $\chi^2_N$ 极限变量可以用每根轴的平方表各自恢复。

## 三步符号

由 (1) 对 $i\ne j$ 有
$$
 \boxed{\quad
       \operatorname{Cov}(V(a^i),V(a^j))
          =\langle U^\circ,P^3 U^\circ\rangle
                     \longrightarrow\frac{2(N-2)}{(N-1)^2}>0 .
              \quad}                                                \tag{2}
$$
上标 $\circ$ 表减去均值。事实上 $V(a^i)$ 逼近 $(T-M_i^2)/(N-1)$，两端只共同保留 $N-2$ 项，每项极限方差为二。相比之下 $\langle U^\circ,P U^\circ\rangle\to0$。对整数 $k\ge0$ 更一般地有
$$
      \langle U^\circ,P^k U^\circ\rangle
                  \longrightarrow
             \frac2N\left[1+(N-1)\left(\frac{-1}{N-1}\right)^k\right].
                                                                    \tag{3}
$$
这由 $P T_*-T_*\to0$、$P L=-L/(N-1)$ 和 $U\simeq T_*/N+L$ 直接得到，两个极限方向正交。还可用任意固定的 $|\lambda|<1$，将 (3) 乘 $\lambda^k$ 求和。由收缩及 $U$ 二阶矩有界，得到 $(I-\lambda P)^{-1}$ 的对应式。

特别在 $N=3$，$U$ 递增，$V$ 递减，$\nu$ 满足[格条件](../../os/vector/cluster.md#振幅单调差与正链权)。若在这列图上有某个固定 $c$、$d<1/2$，使 $P^2 U+cU-dV$ 在二阶均方上距某个递增函数为 $o(1)$，就会与 (2) 矛盾。确实与 $V$ 的协方差上极限至多零，而 (2) 给出极限 $1/2-d$。这里没有得到所需单调性，特别不能由每个 $a_i^2$ 的条件均值随 $a^1$ 递减，就认为 $P$ 把任意递增函数变为递减函数。

## 两变量测试

对每个有界连续函数 $\varphi$，任意有限 $p\ge1$，
$$
  P[\varphi(T_*,U)](a)
     -\int_0^1\varphi\!\left(T_*(a),v(T_*(a)-U(a))\right)
              \,d\operatorname{Beta}_{1/2,(N-2)/2}(v)
               \longrightarrow0\qquad\text{于 } L^p(\nu).         \tag{4}
$$
先按 (1) 将第一项换为 $\mathbb E[\varphi(T,M_2^2)\mid a^1=a]$，误差由紧截断、连续性和条件 Jensen 控制。给定 $a^1$，其余坐标的共同旋转保持原律。即使再给定 $T,M_1^2$ 仍可对剩余磁向量作均匀转动，故其第一根实轴的平方正是 $(T-M_1^2)$ 乘所写的 Beta 变量。再用 (1) 即得。多项式增长的连续测试也可用高阶矩截断。

例如按 $U/T_*$ 用固定次数的多项式作测试，$T_*=0$ 处可置零，因 $\chi^2_N$ 在零点没有原子。取 $\operatorname{Beta}(1/2,(N-1)/2)$ 下的首一正交多项式 $p_r$，再乘任意固定有界连续函数 $\psi(T_*)$。则 (4) 给出
$$
  P[\psi(T_*)p_r(U/T_*)]
        -(-1)^r\frac{(1/2)_{\uparrow r}}{((N-1)/2)_{\uparrow r}}
                        \psi(T_*)p_r(U/T_*)\to0
                    \qquad\text{于 } L^2(\nu).
$$
因右侧极限的转移对应同一标准高斯向量的两根正交坐标，固定总平方后仍可交换，故自伴。它不增加次数，最高次系数由 (4) 的 Beta 矩给出，从而作用在每阶正交多项式上都是所示常数。此处给出的是单轴表上必须出现的一组具体近似特征函数，未断言整个转移只含这些特征值。
