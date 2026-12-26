# 角荷重权的输运与任意位置测试

研究推导，待复核。取[旋转实场](convex.md)的两块模型，场分量 $H_X=h c,H_Z=h s$，$c=\cos\theta,s=\sin\theta$，$0<\theta<\pi/2$。第一块维数 $m\ge1$，第二块维数 $n\ge2$，无其它要求处可任意选 $m,n$，也可先固定块外的分量。$\partial_i$ 对第一块的平方半径 $a_i$ 微分。$\mathbb E$ 包括两块的分配，$\mathbb E\pi(U)=\mathbb E\sum_i x_i y_i U_i$。以下都允许先在第一块加入[固定同号荷](convex.md#第一块先加同号荷)，此时相应地换掉 $x_i$ 和平均所用的概率。

## 带标记位置的矩阵序

任取不依赖角度的非负递增光滑函数 $F(a)$，以及任意固定实表 $t$。以 $K,K^{[i]},D,r$ 表示[变表公式 (9)](convex.md#随半径变化的测试)中的量。则有
$$
 \boxed{\quad
 -\partial_\theta\frac{\mathbb E[F K[t]]}{s^2}
       =\frac{2}{s^2}\mathbb E\pi
                    \big(F r\,D r+K^{[i]}[t]\partial_i F\big)
       \ge0 .
       \quad}                                                       \tag{1}
$$
等式即该处 (10)，第一项非负由逐表能量式。第二项可用下列逐表比较：
$$
        0\le K^{[i]}[t]\le K[t]-r_i^2 .
                                                                    \tag{2}
$$
这是同号源稳定性的一个方向性推论。令 $P$ 为[两荷源的齐次稳定逼近](../anisotropy/harmonic.md#改变场强的两个界)中的多项式，保留当前真实场基点 $v>0$。令 $w$ 只在正荷源上取任意实方向，$e$ 为第 $i$ 个正荷源方向，写 $P_e=\partial_e P$。则
$$
            R(z)=P_e(zv+w)/P(zv+w)
                =\sum_\alpha \frac{\lambda_\alpha}{z-\alpha},
                    \qquad \lambda_\alpha\ge0,\quad\alpha\in\mathbb R .
$$
证明同[齐次稳定的三阶式](../pressure/phase.md#齐次实稳定多项式的公式)：上半平面中对数导数虚部非正，极点只能实且简单；无穷处为 $O(1/z)$。于是 $P_e/P$ 在 $v+u w$ 上是 $\sum_\alpha\lambda_\alpha/(1-\alpha u)$。在零处用 Cauchy 得
$$
      (\log(P_e/P))''\ge ((\log(P_e/P))')^2 .
$$
撇号沿 $w$。同时 $-(\log P_e)''\ge0$ 由偏导仍齐次稳定给出。代回源的实基点并取极限，$P_e/P$ 正是 $y_i$，对数一阶导是 $-r_i$，二阶导是 $(K-K^{[i]})[t]$，即得 (2)。乘回半径或给各个源乘正系数只改变 $w,e$ 的取法。此处不要求 $t$ 为正。

## 第二块的任意同号荷

下面把第二块取成圆周，因而可用于每个 $N\ge3$。写 $w_i=Z_i+\mathrm i W_i$，令 $P_k(w)$ 为任意具有非负实系数的 $k$ 次齐次多项式。定义
$$
  U_k=\frac{\langle P_k(w)\rangle_b}{s^k},\qquad
  U_{ki}^{+}=\frac{\langle P_k(w) w_i\rangle_b}{s^k y_i} .
$$
允许把不同次数的有限多个 $U_k$ 求和为 $U$，$U_i^+$ 也按同样的系数求和。所有系数取非负。则 $0\le U_i^+\le U$，由角配对正性及同号比较；$\partial_i U\le0$ 由 Ginibre。

任取光滑的 $\Psi=\Psi(a,\theta)$，记 $\dot\Psi=\partial_\theta\Psi$ 为固定 $a$ 的显式导数。则
$$
   \boxed{\qquad
      \partial_\theta\mathbb E[U\Psi]
       = \mathbb E[U\dot\Psi]-2\mathbb E\pi(U_i^+\partial_i\Psi).
          \qquad}                                                    \tag{3}
$$
只需对一项单项式证明。按[第一块先加同号荷时的分部](convex.md#第一块先加同号荷)，还可在第二块预加 $P_k$，条件配分的一处径向导数仍有相同的公式，因推导全用同号偏导。第二块的一阶均值换成 $y_i U_{ki}^+/U_k$，额外的 $k\cot\theta$ 项与 $s^{-k}$ 的导数相消。乘回总质量即得 (3)。第一块若也预加荷，给定两块长度后仍独立，两个归一因子分别是 $c$ 和 $s$ 的相应次幂。没有任何一处要除以可能为零的多项式系数。

对光滑凸函数 $\phi$ 的精确公式为
$$
   \boxed{\qquad
      \partial_\theta\mathbb E\phi(U)
           =2\mathbb E\pi((U-U_i^+)\phi''(U)\partial_i U)\le0 .
          \qquad}                                                    \tag{4}
$$
证明时写 $\phi(U)=U\phi'(U)+[\phi(U)-U\phi'(U)]$，对第一项用 (3)，对第二项用不加荷的分部。显式微分项正好抵消。若取多个这类测试 $U_\alpha$，同一计算给
$$
   \partial_\theta\mathbb E\Phi((U_\alpha)_\alpha)
       =2\mathbb E\pi\left[
          \sum_{\alpha,\beta}(U_\alpha-U_{\alpha i}^+)
          (\partial_{\alpha\beta}\Phi)\,\partial_i U_\beta
                          \right].
$$
所以只要 $\Phi$ 的二阶偏导每一项都非负，平均就随 $\theta$ 不增。例如两枚归一角谐波的乘积均值有这个单调性。

还可以取 $U=\langle\exp(\sum_i t_i w_i/s)\rangle_b$，$t_i\ge0$。在紧角度区间上有限图的级数及所用导数绝对收敛，或先对有限和使用比较再传极限。令 $R=U/\mathbb E U$，$\mathbb E U$ 不随角度改变。由 (4) 取 $\phi(v)=v\log v$，相对熵 $\mathbb E R\log R$ 随角度不增。当 $t_i=t\ge0$ 相同时，这个 $R$ 有纯实场意义。保持第一块场不动，把第二块场从 $H_Z$ 改为 $\sqrt{H_Z^2+2ht}$，所得半径分配律对原律的密度恰是 $R$。确实单块统一场的配分只看两个相反荷源的乘积，这里为 $(H_Z/2+t/s)(H_Z/2)$。因此整个比较都可在固定 $h,t$ 下进行，两个实场的总模分别为 $h$ 与 $\sqrt{h^2+2ht}$。

式 (4) 是在第二块的平方半径随 $\theta$ 一同改变时的断言。它没有在保持原半径分配不动时给出两个不同场下的同一凸序，也没有同时给两块的高次乘积作上界。
