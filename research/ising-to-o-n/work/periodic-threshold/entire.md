# 把有界局部读数化为指数型整函数

固定整数 $N\ge2$。对无外场单位球面 Gibbs 律，给定支在有限点集 $D$ 上的有界 Borel 读数 $F$。本页将其写成
$$
                   F=H+\sum_{i\in D}R_i,\qquad \gamma_iR_i=0 ,       \tag{1}
$$
其中 $\gamma_i$ 是点 $i$ 的 Gibbs 更新，$H$ 是全部相关自旋实坐标上的指数型整函数限制到球面的值。所有读数的支撑都包含在 $D$ 及其一层邻点的并 $D^+$ 中。具体地，有只依赖 $N,D$、图度及耦合度上界的 $C$，使
$$
 \|R_i\|_\infty\le C\|F\|_\infty,\qquad
 |H(z)|\le C\|F\|_\infty\exp\left(C\sum_{x\in D^+}|z_x|\right)
             \quad(z_x\in\mathbb C^N).                              \tag{2}
$$
这是为了将[最近邻差的自旋恢复](recovery.md)用于非多项式的局部读数。以下证明不用反射正性，也不要求空间平移不变。可在任意有限图上作，亦可在无穷格上逐有限窗作。

## 单点配分函数及其导数

令 $a=N/2$，用双线性内积 $q\cdot q=\sum_\ell q_\ell^2$，单点均匀球面概率记为 $\sigma$。球面偶矩给
$$
 \int e^{q\cdot s}\,d\sigma(s)=F_a(z),\qquad
 z=q\cdot q/4,\qquad F_a(z)=\sum_{k=0}^\infty c_k z^k,\qquad
 c_k=\frac1{k!(a)_k}.
$$
$(a)_k=a(a+1)\cdots(a+k-1)$，$(a)_0=1$。此外
$$
 \tfrac12\int(q\cdot s)e^{q\cdot s}\,d\sigma(s)=z F_a'(z).
$$
存在两个实系数整函数 $A,B$ 使
$$
 \boxed{\quad A(z)F_a(z)+B(z) zF_a'(z)=1,\quad
           |A(z)|+|B(z)|\le C_a e^{C_a\sqrt{|z|}} .\quad}           \tag{3}
$$

**构造。** 由系数递推 $zF_a''+aF_a'-F_a=0$。因此若
$$
 z A'=-z B+E(z)zF_a',\qquad
 z B'=-A+(a-1)B-E(z)F_a,\qquad A(0)=1,                               \tag{4}
$$
则 (3) 左边的导数恒为零。非整数 $a$ 取 $E=0$。若 $a$ 为正整数，令 $m=a-1$，取 $E(z)=c z^m$，$c$ 待定。附加项与 $(F_a,zF_a')$ 正交，恰好消去递推中的零分母。

具体写 $A=\sum a_k z^k,\ B=\sum b_k z^k$。$a_0=1$，$k\ge1$ 时
$$
 k a_k=-b_{k-1}+c(k-m)c_{k-m}.
$$
$k\ge0$ 时
$$
                     (k+1-a)b_k=-a_k-c c_{k-m}.
$$
非整数时所有含 $c$ 的项删去，整数时 $k<m$ 也改作零。若 $k=m$，$a_m$ 已由前面唯一确定，取 $c=-a_m$，再取 $b_m=0$。这也包括 $m=0$。以后所有步骤都有非零分母。

为核对增长，由 $a\ge1$ 有 $0<c_k\le1/(k!)^2$。对固定的非负整数 $m$，$(k!)^2 c_{k-m}\le k^{2m}$ 于 $k\ge \max(m,1)$。对充分大的 $k$，$|k+1-a|\ge k/2$，上述两个递推先后给出
$$
 (k!)^2 |b_k|\le 2((k-1)!)^2|b_{k-1}|+C_a k^{2m+1}.
$$
非整数时可去掉多项式项。迭代后再用第一个递推即得
$|a_k|+|b_k|\le C_a^{k+1}/(k!)^2$。由
$\sum r^k/(k!)^2\le e^{2\sqrt r}$ 得到整性和 (3) 的界。代入 (4) 证得恒等式。

## 一次替换

对实际邻点自旋置 $q=\sum_{j\sim i}J_{ij}s_j$，$z=q\cdot q/4$。把当前读数写成 $G(s_i,\widehat s)$，$\widehat s$ 表示其余自旋。令
$$
 \begin{aligned}
       U_i(\widehat s)&=\int G(v,\widehat s)e^{q\cdot v}\,d\sigma(v),\\
       H_i(s)&=U_i(\widehat s)\left[A(z)+\tfrac12 B(z)q\cdot s_i\right].
 \end{aligned}
$$
由 (3)，
$$
        \int H_i(v,\widehat s)e^{q\cdot v}\,d\sigma(v)=U_i(\widehat s).
$$
所以 $G-H_i$ 的 $\gamma_i$ 平均严格为零。这一步只取未归一化分子并使用两个整函数。直接对通常的条件均值作复延拓时，分母 $F_a$ 的复零点会造成困难。

按任意次序处理 $D$ 中的点。开始时 $D$ 外的变量均可取任意复向量，因为 $F$ 不依赖它们。假设当前读数在已处理的点和 $D^+\setminus D$ 中是联合整函数，并对未处理点的所有真实自旋一致满足 (2) 型增长。处理 $i$ 时，在积分中 $i$ 位仍取真实球面，其它已处理点可为复向量。由原增长估计与
$$
 |q|\le\sum_j J_{ij}|s_j|,\qquad
 |e^{q\cdot v}|\le e^{|q|},\qquad 2\sqrt{|z|}\le |q|,
$$
积分在复紧集上一致有界，给出关于前述复变量的整函数，增长仍为指数型。再乘 (3) 的系数及 $q\cdot s_i$，即可将 $i$ 也作为任意复向量，常数按当前步骤增加即可。真实自旋上的残差有界。有限次后得到 (1)、(2)。

特别地，把所得 $H$ 展开为各自旋坐标的单项式，写 $h_\lambda$ 为多重指标 $\lambda$ 的系数。对任意 $k\ge1$，
$$
                  \sum_{|\lambda|=k}|h_\lambda|
                       \le C\|F\|_\infty(C/k)^k .                    \tag{5}
$$
只须在固定有限个复变量上取半径 $k$ 的 Cauchy 公式，单项式个数至多为固定维数的 $k$ 次幂。实值 $F$ 时系数可取实数。

## 残差的计数尺度

在平移不变的格点作用上，对 (1) 的每个 $R_i$ 及有限支撑的实系数表 $f_x$ 有
$$
  \log\mathbb E\exp\left(\sum_x f_x R_i\circ\tau_x\right)
                           \le C\|F\|_\infty^2\sum_x f_x^2 .         \tag{6}
$$
将 $D^+$ 的平移按是否有邻接或相交着色，每种颜色中，给定全部相应更新点外的自旋，这些残差条件独立且均值零，因而可以先用有界中心化的次高斯界，再对颜色作 Hölder。它也适用于没有平移对称的 Gibbs 态。有限周期盒中只须 $D^+$ 无自重叠。这个估计与[有界局部读数的条件均值零部分](../continuity/factorial.md#条件均值为零的部分)一致。
