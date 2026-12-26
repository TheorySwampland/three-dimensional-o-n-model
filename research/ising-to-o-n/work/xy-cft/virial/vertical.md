# 整层磁差分的高斯表示

**研究推导，待复核。** 在有限横截面 $\Lambda$ 上取任意 $N\ge1$ 的单位球自旋，时间方向竖键 $\beta_i>0$，横向势可以不均匀。沿用[整数层转移](../../ward/flux/transfer.md#格点和转移)
$$
        A=U V U/\lambda,\qquad
        V(x,y)=\exp\Big(\sum_{i\in\Lambda}\beta_i x_i\cdot y_i\Big),
                 \qquad \lambda=\|UVU\|.
$$
$U$ 是严格正、有界且逆有界的乘子。$A$ 为正、自伴、单射的压缩。记
$$
       F_f(x)=\sum_i f_i\cdot x_i,\qquad
                       |f|_*^2=\sum_i |f_i|^2/\beta_i
$$
其中 $f_i\in\mathbb R^N$。则
$$
\boxed{\qquad
    \|A^{-1/2} e^{F_f} A e^{-F_f}v\|
           \le e^{|f|_*^2/2}\,\|A^{1/2}v\|,
   \qquad
    \|e^{F_f} A^m e^{-F_f}\|\le e^{m|f|_*^2/2} \quad(m\ge1).
    \qquad}                                                         \tag{1}
$$
第一式特别断言左边在所有 $v$ 上有定义。两个结论在零场自由 XY 无限格点的反射空间中成立，$f$ 取有限支撑，$A^{-1/2}$ 按正谱的逆并要求向量正交于核。

## 竖键的平移

在每个格点添一份 $L^2(\mathbb R^N,d\xi)$，令
$$
      h_a^{(i)}(\xi)=(2\beta_i/\pi)^{N/4}
              \exp(-\beta_i|\xi-a|^2),\qquad
      h_x=\bigotimes_i h_{x_i}^{(i)} .
$$
记 $\tau_d h_x=h_{x+d}$ 为这个张量空间中的平移。设
$$
           L v=\lambda^{-1/2} e^{\sum_i\beta_i/2}
                   \int h_x U(x)v(x)\,d\nu(x)
$$
其中 $\nu$ 是乘积均匀概率。由高斯重叠
$\langle h_a^{(i)}, h_b^{(i)}\rangle=e^{-\beta_i |a-b|^2/2}$ 得
$$
     A=L^* L,\qquad
      J_f:=e^{F_f}A e^{-F_f}
                       =e^{|f|_*^2/2}L^*\tau_{(f_i/\beta_i)_i} L.     \tag{2}
$$
事实上将 $b$ 改为 $b+f_i/\beta_i$，重叠之比即为
$\exp(f_i\cdot(a-b)-|f_i|^2/(2\beta_i))$。极分解给 $\|A^{-1/2}L^*\|\le1$，且 $\|L v\|=\|A^{1/2}v\|$，这就给出首式。第二式由 $\|L\|=1$ 和 $J_f^m=e^{F_f} A^m e^{-F_f}$ 得到。

不用在无限横层选取辅助空间。有限截面已经给出
$$
       |\langle w,J_f v\rangle|\le
        e^{|f|_*^2/2}\,\|A^{1/2}w\|\,\|A^{1/2}v\| .                  \tag{3}
$$
在半空间有限词上只含通常的整层矩，故按自由圆柱耗尽传到[无限格点反射空间](../../ward/flux/cone.md#联合谱的下界)，再由稠密性及 Riesz 表示得到 (1)。对 $v$ 固定，(3) 把左侧的线性泛函写在 $A^{1/2}w$ 上，这也说明核的处理。对任何存在同一耗尽的 $O(N)$ 态论证相同。

## 任意层外向量

把 $m$ 步核乘以 $\exp(u(F_f(x)-F_f(y)))$，得到的算子范数对一切实 $u$ 至多为 $\exp(m u^2|f|_*^2/2)$。若用不同的 $f_j$ 量每一根层间差，取乘积 $\prod_{j=1}^m J_{u f_j}$ 即得 $\exp(u^2\sum_j|f_j|_*^2/2)$。各步之间仍可夹任意压缩。以单位顶向量封闭时得到通常磁差的次高斯界。

有限截面取 $D=F_f(x)-F_f(y)$，$p\ge1$。利用正核和
$|D|^p\le(p/(eu))^p(e^{uD}+e^{-uD})$，取 $u=\sqrt{p/m}/|f|_*$，有
$$
             \big\|\,|D|^p A^m(x,y)\,\big\|_{\rm op}
                \le 2(p m/e)^{p/2}|f|_*^p.                             \tag{4}
$$
左边也可将 $|D|^p$ 换为受其控制的任意可测因子。特别给出 $\operatorname{ad}_{F_f}^p(A^m)$ 的同界，$p$ 为正整数。只取固定有限支撑自旋的连续因子时，用张量积多项式一致逼近并传到无限格点即可。一般的点态正核支配只在有限截面中使用。

## 短步线性项

对单位顶向量 $\Omega$，由 $A\Omega=\Omega$、(1) 和 $A^{-1}-A\ge2(1-A)$，或直接由 (3) 的二次项，有
$$
 \mathbb E(F_f(x_1)-F_f(x_0))^2\le |f|_*^2 .
$$
更强的是
$$
          \langle F_f\Omega,(A^{-1}-A) F_f\Omega\rangle
                              \le |f|_*^2 .                            \tag{5}
$$
这里取二次型。为证，令 $P$ 为 $L$ 的像的闭包上的正交投影。由 (2)，
$$
 \langle J_{u f}\Omega,A^{-1}J_{u f}\Omega\rangle
    = e^{u^2|f|_*^2}\,\|P\tau_{(u f_i/\beta_i)_i}L\Omega\|^2
    \le e^{u^2|f|_*^2}.
$$
在有限截面中高斯平移在此向量上可按范数微分。展开 $J_{u f}\Omega$，一阶为 $(1-A)F_f\Omega$，二阶导数与 $\Omega$ 的内积为 $2\langle F_f\Omega,(1-A) F_f\Omega\rangle$。左边二次系数即 (5) 左边。无限截面用谱截断及下半连续性，或直接对 (3) 所给的向量取差商。此界与[等时谱求和规则](../../ward/flux/cone.md#同层磁多项式的精确能量矩)相容，且常数不依赖横向耦合。一般非线性读数的梯度量不能由 (4) 的逐项三角不等式直接得到。
