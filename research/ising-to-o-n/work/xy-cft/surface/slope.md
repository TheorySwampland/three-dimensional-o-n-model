# 一阶数上的相邻比和对数导数

**研究推导，待复核。** 平面反射给[归一差商](count.md)关于半径的统一复邻域。下面证明在一个选定阶数上，只要正比例位置的相邻比有固定偏离，便有该阶归一差商的指数下降。允许坏比例按幂趋零，此时得到亚指数下降。这里给出纯分析形式，格点尚需相邻比估计。

## 多项式的一条实线界

若 $P$ 为次数至多 $d$ 的非零复多项式，$L>0$，则
$$
         \left|\{x\in\mathbb R:|P'(x)/P(x)|\ge L\}\right|
                    \le C d/L .                                      \tag{1}
$$
按重数记其复零点为 $a_j+i b_j$，将上半平面中的根反射到下方，置
$$
            W(z)=\sum_j\frac1{z-a_j+i|b_j|}.
$$
对实 $x$，实部仍为原对数导数的实部，虚部的绝对值只增不减。在开上半平面 $\Im W\le0$。故 $V=W/(W-iL)$ 在闭上半平面无极点，实轴上
$$
         \Re V=\frac{|W|^2-L\Im W}{|W-iL|^2}\ge0,
            \qquad \Re V\ge1/4 \quad\text{当 }|W|\ge L .
$$
在实极点处按可去值理解。又 $V(z)=i(\deg P)/(Lz)+O(|z|^{-2})$，沿上半圆闭合积分便得 $\int_{\mathbb R}\Re V=\pi(\deg P)/L$，证 (1)。

## 由一阶数的相邻比得到指数

固定实闭区间 $I\Subset(0,\infty)$ 及有限维实闭盒 $Q$，均取非空内部。令 $M(v,x)$ 在邻域内全纯，实参数上取实值。表中的 $x$ 也可不出现。令
$$
      A_n(v,x)=\frac{(-v)^n}{n!}\partial_v^n M(v,x).
$$
假设全部 $A_n$ 在 $I\times Q$ 的某固定复邻域内模至多 $C(1+n)^C$。对一个选定 $n$，取 $0<\delta,\tau\le1$，假设
$$
     \Pr_{v,x}\!\left\{
        |n A_n-(n+1) A_{n+1}|\ge\tau n|A_n|
                       \right\}\ge\delta,                            \tag{2}
$$
按实盒的均匀概率。特别当 $\partial_v^n M$ 与 $\partial_v^{n+1}M$ 同号或任一为零时，$\tau=1$ 的不等式成立。若 $n\tau\delta\ge n^\epsilon$，$\epsilon>0$ 固定，则对充分大的 $n$，
$$
 \boxed{\quad
    \sup_{\mathcal U}|A_n|
        \le C\exp\!\left(-\frac{c\,n\tau\delta}
                 {(1+|\log\delta|)^{1+\dim Q}}\right) .
       \quad}                                                        \tag{3}
$$
$\mathcal U$ 是盒的固定较小复邻域。常数可依赖 $\epsilon$、盒及复上界。没有对其它阶数作 (2) 的假设。

确实，有比例至少 $\delta/2$ 的 $x$，在其 $I$ 截面上有至少 $\delta/2$ 的比例满足
$$
                  |v\partial_v A_n|\ge\tau n |A_n|.
$$
所用恒等式是 $v\partial_v A_n=n A_n-(n+1)A_{n+1}$。固定此 $x$，用次数 $D=\lfloor c_0 n\tau\delta\rfloor$ 的多项式 $P$ 在 $I$ 逼近 $A_n$。于是
$$
        \|P-A_n\|_\infty+\|P'-\partial_v A_n\|_\infty
                               \le C e^{-c_1 D}
$$
由复邻域内截断 Chebyshev 级数得到，$D$ 的增长吸收了全部多项式因子。在上述位置若还有 $|A_n|\ge e^{-c_1D/2}$，则 $P\ne0$ 且 $|P'/P|\ge c_I \tau n$。由 (1)，取 $c_0$ 充分小，后一种位置在 $I$ 占比至多 $\delta/4$。若 $P$ 恒为零，上述小量已直接成立。因此在比例至少 $\delta/4$ 的实段上有 $|A_n|\le e^{-c_1D/2}$。

记录从实测度到固定复邻域的损失。在固定实区间上，某函数全纯于固定复邻域，粗上界 $C(1+n)^C$，在比例至少 $\alpha$ 的子集上模至多 $e^{-L}$，其中 $L/(1+|\log\alpha|)\gg\log n$，此处表示比值趋于无穷。将区间分为固定多个相对复邻域宽度很短的等长小段，总有一段同样保持该比例。在这个小段上按序选
$$
               k=\left\lfloor\frac{c_2 L}{1+|\log\alpha|}\right\rfloor
$$
个相距至少 $\alpha/(4k)$ 倍段长的好点。按[分组插值中的一维估计](remez.md#逐组穿过好集)，Lagrange 插值多项式在该段的固定复小盘上至多 $e^{-L}(C'/\alpha)^k$，外圈 Cauchy 余项至多 $C(1+n)^C 2^{-k}$。取 $c_2$ 小即可得到 $C'e^{-c_3 k}$。用有限次三圆定理传到整个实区间的较小复邻域，只损失固定的指数因子。先对 $v$ 用这一论证，再对 $x$ 的各坐标用 Fubini 和同一论证，见[正比例的实表](count.md#从平均符号传播到所有内点)，即为 (3)。由于 $n\tau\delta\ge n^\epsilon$，固定有限次损失后上述比值条件仍保持。

## 稀疏阶数间的填隙

再假设对同一个实内点表 $x$、固定 $v_0\in I^\circ$，有
$$
             A_n(v_0,x)=b_x(n)+O(e^{-c n}),
$$
其中 $b_x$ 在开扇区 $|\Im z|<c'\Re z$ 上全纯且有共同多项式增长。对某列递增的整数 $n$，相邻比至多 $B$，若在固定复小盘 $|v-v_0|\le r v_0$ 上有
$$
                    |A_n(v,x)|\le C e^{-c n^\sigma},
                              \qquad 0<\sigma<1 ,
$$
则对每个 $\sigma'<\sigma$，在**全部**正整数 $n$ 上有 $|A_n(v_0,x)|\le C'e^{-c'' n^{\sigma'}}$。各输入取一致界时结论也一致。若 $\sigma=1$，可保留 $\sigma'=1$，见[二幂阶填隙](dyadic.md#填满稀疏序列的间隔)。

证明。对已知的 $n$，取 Cauchy 半径 $v_0/n$，得到
$$
            |A_{n+k}(v_0,x)|\le C e^{-c n^\sigma}
                       (1-1/n)^{-n}n^k\binom{n+k}{k}^{-1}.
$$
因此在 $0\le k\le c_4 n^\sigma/\log n$ 上有 $|b_x(n+k)|\le C e^{-c n^\sigma/2}$。在 $[1,B]$ 的共同复邻域上考虑 $h_n(z)=b_x(nz)$。以 $1+k/n$ 的这批点作插值，取 $c_4$ 充分小。在一附近的固定小圆盘，$l$ 个节点的 Lagrange 代价至多 $(C n)^l$，余项至多 $C(1+n)^C2^{-l}$。取 $l=\lfloor c_4 n^\sigma/\log n\rfloor$ 即有 $C'e^{-c_5 n^\sigma/\log n}$ 的界。有限次三圆定理传至 $[1,B]$ 即证。
