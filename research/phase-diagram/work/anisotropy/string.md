# 各层势的增压上界与长管内磁化的平方平均

**研究推导，待复核。** 取三维最近邻铁磁球面，零场体磁化为零，$\pi$ 为唯一平移不变 Gibbs 态。第三格轴作时间，$V$ 是有界连续实单层函数，$\tau_j V$ 表示在第 $j$ 层读它。记
$$
     Z_l(V)=\pi\exp\sum_{j=1}^l \tau_j V,\qquad
                   q(V)=\lim_{l\to\infty}l^{-1}\log Z_l(V).
$$
[长管反射](../disorder/rod.md)已由对数凸性证明此极限存在，并证明对任意固定单层测试 $F$，沿同一根长管的时间平均极限 $\nu$ 满足 $\nu(F_0 F_d)\ge0$。若函数连续但非局部，可作一致逼近。下文另说明此时的反射符号如何保留。

## 一串不同的层势

对任意固定 $l$ 和 $V_1,\ldots,V_l$，有
$$
       \boxed{\qquad
       \log\pi\exp\sum_{j=1}^l\tau_j V_j\le\sum_{j=1}^l q(V_j).
                    \qquad}                                       \tag{1}
$$
只需先证明单层函数都局部的情形，因为两边对各函数在一致范数下均为一阶 Lipschitz。按[长管的有限截面](../disorder/rod.md#从有限截面出发)，取宽度 $W$ 的偶周期横截面，$T$ 是未加势、按首值归一的层转移，$u$ 是单位正首向量。它自伴半正定且核逐点非负。令
$$
                   B(V)=T^{1/2} e^V T^{1/2} .
$$
先在有限截面上将时间送至无穷，有势的对数前读数是 $\langle u,B(V_1)\cdots B(V_l)u\rangle$。让 $W$ 趋于无穷，这些量收敛到相应的 $\pi$ 读数，由平移不变态唯一性即可。

从右往左考察当前向量 $w$。它总可写成 $T^{1/2} z$，其中 $0\le z\le C u$，常数只读这一有限串的势的模。初值如此，推进一步时只须把 $z$ 换成 $e^V Tz$。因此对任意 $n>2$，
$$
 \begin{aligned}
        \|B(V)w\|^2
          &\le \|w\|^{2-4/n}\langle w,B(V)^n w\rangle^{2/n}\\
          &\le \|w\|^{2-4/n}\big(C^2\langle u,B(V)^n u\rangle\big)^{2/n}.
 \end{aligned}
$$
第一步用谱测度的 Jensen，第二步在 $z$ 之间把核写成 $T e^V T\cdots e^V T$。不需要 $T^{1/2}$ 的核非负。先送 $W\to\infty$，再送 $n\to\infty$，每次推进至多把范数上极限乘 $e^{q(V)}$。逐次迭代并用 Cauchy 即得 (1)。

若固定一个非局部有界连续 $V$，在上述每个 $W$ 先取局部函数 $V^{(W)}$，使其读数一致逼近 $V$，其支撑在横截面中心且到周缝的距离趋于无穷。例如用固定截断序列，令截断尺寸为 $\lfloor\sqrt W\rfloor$。固定 $l$ 时，上述有限截面极限仍为 $Z_l(V)$，只需先作一次固定窗口的一致逼近。于是[两时边缘的相对熵](../disorder/rod.md#两时边缘的相对熵)及其后的同向量比较原样成立。该证明允许 $V^{(W)}$ 随 $W$ 变化，因为除固定长度的极限外只用了单层势模的一致上界。这就说明了 $\nu(F_0 F_d)\ge0$ 在这个版本中仍成立。

## 由一根线上的场强扰动得到集中

设 $V=t\sum_x b(x)X_x$，$x\in\mathbb Z^2$，$t>0$，$b\ge0$ 可和。记 $m_l(x,j)$ 为 $\pi$ 乘 $\exp\sum_{j=1}^l\tau_j V$ 并归一后第 $j$ 层在 $x$ 处的纵向磁化。对每个 $b(x)>0$ 有数 $\bar m(x)$ 满足
$$
       \boxed{\qquad
         \lim_{l\to\infty}\frac1l\sum_{j=1}^l
                        (m_l(x,j)-\bar m(x))^2=0 .
                       \qquad}                                     \tag{2}
$$
这里对每个固定 $t,b$ 先取极限，不需要关于它们的统一速率。

令 $c=t b(x)>0$。给同一处每层场强增加相同的 $\theta$，$|\theta|\le c/2$。在有限周期图上由[纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及场乘横核的行和，得到
$$
        0\le\frac{d^2}{d\theta^2}
          \frac1l\log Z_l(V+\theta X_x)\le 2/c .
$$
确实所加场的位置实际场仍至少为 $c/2$，每一行的横向二点乘相应场强后求和至多为一。固定长度和有界窗口时先送周期体积，再对 $b$ 作截断极限，即得所写全格式。故极限在零点有导数 $\bar m(x)=\partial_\theta q(V+\theta X_x)|_{\theta=0}$，一阶 Taylor 余项至多为 $\theta^2/c$。这是均匀二阶上界与割线比较的直接结果。

现在准许各层改变量 $\theta_j$ 分别选择，$|\theta_j|\le c/2$。用 (1) 上估改动后的对数配分，再用原始串上的 Jensen 下界，有
$$
       \sum_j\theta_j(m_l(x,j)-\bar m(x))
           \le l q(V)-\log Z_l(V)+c^{-1}\sum_j\theta_j^2 .
$$
取 $\theta_j=c(m_l(x,j)-\bar m(x))/4$ 即得 (2)。这只是磁化的确定数列沿时间平均后的平方收敛，未要求每个单层的整个边缘一致收敛。
