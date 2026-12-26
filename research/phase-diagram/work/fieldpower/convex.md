# 旋转实场时条件磁化的凸序和能量恒等式

研究推导，待复核。以下结论适用于任意 $N\ge3$。先沿用[双圆周分配](adjoint.md)的四轴记号，文末说明如何把第一块换成任意维数，包括三分量时的单轴。把实场写成
$$
                 H_X=h c,\qquad H_Z=h s,\qquad
                 c=\cos\theta,\quad s=\sin\theta,\quad 0<\theta<\pi/2 .
$$
两块的 $\lambda,\pi$ 都在当前角度取值。记 $\mathbb E$ 为包括半径及四轴外资料在内的平均。$a_i$ 增大时 $b_i=d_i^2-a_i$ 减小。$\partial_i$ 表示这个方向。记第二块的 $w_i=Z_i+\mathrm iW_i$，仍以 $x_i,y_i$ 表示两个条件磁化。置
$$
       K_{ij}=y_i y_j-\langle w_i w_j\rangle_b,\qquad
       P=y^\mathsf T t,\qquad r_i=\frac{(K t)_i}{y_i},
$$
其中 $t$ 是不随角度或半径变化的实表。$K$ 逐项非负且半正定，见[空向量转动中两块矩阵的性质](../resample/divergence.md#空向量转动)。以下除特别注明外都可用相同方法固定四轴外的资料。

## 结论

对于 $t\ge0$ 和任意凸函数 $\phi$，有
$$
       \boxed{\qquad
          \mathbb E\,\phi(P/s)
                  \quad\text{随 }\theta\text{ 增加而不增}.
                        \qquad}                                    \tag{1}
$$
平均时可以先在第一块乘任意指定的同号荷，再按其总质量归一。此时 $P$ 仍然用未加荷的第二块。若使用第二块自己的荷，则下述单调性论证不直接适用。

对于任意实表 $t$，即使有两种符号，仍有二阶版本。写 $K[t]=t^\mathsf T Kt$，把[伴随算子](adjoint.md#传输与反向)中 $k_i,l_i$ 分别改成 $H_X/x_i,H_Z/y_i$，令 $D=(S_X+S_Z)/2$。未加荷时，
$$
  \boxed{\qquad
       -\partial_\theta\frac{\mathbb E K[t]}{s^2}
       =-\partial_\theta\operatorname{Var}(P/s)
       =\frac{2}{s^2}\,\mathbb E\pi(r\,D r).
          \qquad}                                                  \tag{2}
$$
右侧的 $\mathbb E$ 表示只需再平均 $\pi$ 里未平均的资料。能量为
$$
   2\,\mathbb E\pi(r\,D r)=
       \mathbb E\sum_i(H_X y_i+H_Z x_i)r_i^2
       +\mathbb E\sum_{i<j}J_{ij}(x_i y_j+x_j y_i)(r_i-r_j)^2.
                                                                    \tag{3}
$$
此外有不依赖最初取哪一块加场的精确差值。以 $\mathcal K$ 表示原球面模型中沿实场及任一正交虚轴的同号负协方差矩阵，则
$$
                   \frac{\mathbb E K[t]}{s^2}
                       = \mathcal K[t]+\operatorname{Var}(P/s).
                                                                    \tag{4}
$$
这是因为 $w$ 的双线性模方为零，沿实场的分量为 $s$，故其无条件一次及二次矩分别是沿场同号矩的 $s,s^2$ 倍。把每枚外腿配到场端也可直接读出这个因子。若固定四轴外的资料，$\mathcal K$ 相应指给定这些资料后的四轴模型。

## 一次微分

先不加荷。由 $\partial_\theta\log\lambda=H_X g-H_Z f$ 和[逐点分部](adjoint.md#传输与反向)，对任意光滑测试 $F$，
$$
      \partial_\theta \mathbb E F
           =\mathbb E\partial_\theta F
                  -2\mathbb E\pi(\partial_i F).                     \tag{5}
$$
这里 $\pi(\partial_i F)$ 按标记点 $i$ 求和。$\partial_\theta F$ 保持全部平方半径固定。给定它们时，第二块的旋转恒等式给
$$
         \partial_{H_Z} y_j=y_j/H_Z-\sum_i K_{ij}.
$$
另一条所需的局部等式是
$$
                        S_Z r=-2\partial_i P.                     \tag{6}
$$
为作证明，按 $u$ 乘入 $\exp(u\sum_j t_j w_j)$，以 $Z_Z(u),y_i(u)$ 记第二块配分及均值。这些均值在 $u=0$ 附近解析，且 $\partial_u y_i(0)=-(Kt)_i$。有
$$
         2\partial_{b_i}(Z_Z(u)y_i(u))
              =Z_Z(u)\left(H_Z+\sum_j J_{ij}y_j(u)\right).          \tag{7}
$$
确实，单点 $i$ 处写作 $\exp(p w_i+q\bar w_i)$，则未归一的角平均为 $\sum_{k\ge0}(b_i p q)^k/(k!)^2$。先对 $p$ 再对 $b_i$ 微分得到原级数乘 $q$，而 $2q=H_Z+\sum_j J_{ij} w_j$，没有 $u$ 项。对 (7) 除以 $Z_Z(u)y_i(u)$，在零处对 $u$ 微分即得 (6)。这里 $\partial_{b_i}$ 只在单个角模型内使用，回到两块后等于 $-\partial_i$。

现在取 $F=\phi(P/s)$，先令 $\phi$ 光滑。由 (5) 和场强导数，
$$
  \partial_\theta\mathbb E F
    =-\frac1s\,\mathbb E\pi\Big(
       \phi'(P/s)\,[k_i r_i-(S_Z r)_i]\Big)
    =\frac{2}{s^2}\,\mathbb E\pi\big(
       \phi''(P/s) r_i\,\partial_i P\big).                          \tag{8}
$$
最后一步用 (1) 的[伴随关系](adjoint.md#传输与反向)，对不含标记位置的表作用 $S_X$ 时，跳步项为零。若 $t\ge0$，则 $r_i\ge0$，且 $\partial_i P\le0$ 由圆周 Ginibre。这就给出 (1)，一般凸函数在任意紧角度区间内按有界取值区间作光滑逼近。若取 $\phi(v)=v^2$，用 (6) 即得 (2)，此时无需 $r_i$ 逐项有符号。由[实平方展开](adjoint.md#传输与反向)得 (3)。

## 第一块先加同号荷

设 $z_j=X_j+\mathrm iY_j$，固定非负整数表 $m$，$R=\prod_j z_j^{m_j}$。以 $\langle R\rangle_a$ 对半径律改权，再归一。它几乎处处正，因真实场为正。置
$$
             x_i^R=\frac{\langle R z_i\rangle_a}{\langle R\rangle_a}.
$$
上述计算中的 $x_i$ 一律改为 $x_i^R$，包括 $\pi$ 和 $S_X$ 中的读数，而 $y_i,K,P,r$ 与 $S_Z$ 不动。确实，(7) 的单点级数证明允许在第一块多取任意同号偏导，因此第一块的 (2) 式[配分微分](adjoint.md#传输与反向)仍成立。改权前后的 $\partial_\theta\log\lambda$ 要核对一次。记 $m_*=\sum_j m_j$，则
$$
     \partial_{H_X}\log(Z_X\langle R\rangle_a)
              =\sum_i x_i^R+m_*/H_X .
$$
这是第一块的共同转动，或按正负荷源的总次数平衡。改权的总质量随角度正比于 $c^{m_*}$，正好消去额外项。故 (5) 仍成立。两个端点分部中的通量仍为零，可从未除分母的 (7) 直接看出。于是 (8) 和能量式仍适用，特别仍有 (1)。这里的带荷结论只说条件磁化的矩及能量比较，并未把 (4) 的无荷矩阵拿来代替改权后的矩阵。

## 随半径变化的测试

若 $t=t(a,\theta)$ 是光滑实表，$r_i=(Kt)_i/y_i$，置
$$
 K^{[i]}=-\left.\nabla_\xi^2\log
       \left\langle w_i\exp\Big(\sum_j\xi_j w_j\Big)\right\rangle_b
        \right|_{\xi=0}.
$$
则有
$$
 \boxed{\begin{aligned}
      \partial_\theta\frac{\mathbb E K[t]}{s^2}
              +\frac2{s^2}\,\mathbb E\pi(r\,D r)
       ={}&\frac2{s^2}\mathbb E\big[(Kt)^\mathsf T\partial_\theta t\big]\\
          &-\frac4{s^2}\mathbb E\pi\big[(K^{[i]}t)^\mathsf T
                                                    \partial_i t\big].
       \end{aligned}}                                               \tag{9}
$$
可以直接从分部得到保留位置的版本。先以固定 $t$ 对 $K[t]$ 乘光滑实函数 $F(a)$。用 (7) 除以 $Z_Z(u)y_i(u)$ 后对 $u$ 作二次微分。写
$$
           R_i=\left.\partial_u^2\log y_i(u)\right|_{u=0}
                     =K[t]-K^{[i]}[t].
$$
所得是
$$
      (S_Z R)_i=-2\partial_i K[t]+l_i r_i^2
                +\sum_j J_{ij}\frac{y_j}{y_i}(r_i-r_j)^2 .
$$
把 $F$ 乘入后用 (1) 的伴随关系及 (5)，有
$$
 \begin{aligned}
  2\mathbb E\pi(F r\,D r)
    ={}&\mathbb E\sum_i F H_X y_i(R_i+r_i^2)
         +\mathbb E[(H_Z f-H_X g) F K[t]]\\
      &-2\mathbb E\pi(K^{[i]}[t]\,\partial_i F).
 \end{aligned}                                                       \tag{10}
$$
这里 $D$ 只在标记位置做矩阵乘法，不含半径偏导，因为两份一阶项抵消。第一项中的
$$
  H_X\sum_i y_i(R_i+r_i^2)
     = H_X\sum_i\partial_u^2 y_i(0)
     = 2\cot\theta\,K[t]-\partial_\theta K[t]
$$
只用固定半径的场强微分。具体地，记两类荷源的一致平移导数为 $\partial_+,\partial_-$，基点都为 $H_Z/2$。最左端是 $-H_X\partial_+ K[t]$，而 $\partial_\theta=H_X(\partial_++\partial_-)/2$，且
$(H_Z/2)(\partial_+-\partial_-)K[t]=-2K[t]$，因为两次同号偏导使齐次次数变成 $-2$。代回 (10)，对固定表的二次式极化，再将每一对指标前的 $F$ 换成相应的 $t_i(a,\theta)t_j(a,\theta)$。用乘法微分即得 (9)。

当测试随分配变化时，(9) 右侧额外的两项还未得到所需的小量。特别不能将随半径选择的表放入 (2) 直接取得同一角度积分界。

## 改变块的维数

可取第一块为 $m\ge1$ 维、第二块为 $n\ge2$ 维，$m+n=N$，或者先固定两块以外的资料。场分别沿两块的 $X,Z$ 轴，第二块另有 $W$ 轴。在第二块使用 $w=Z+\mathrm iW$。每一块都用实际半径上的均匀球面自旋。把分割先验的两个因子
$$
         \prod_i a_i^{m/2-1},\qquad \prod_i b_i^{n/2-1}
$$
分别包括在 $Z_X,Z_Z$ 中，$\lambda$ 仍然正比于两者的乘积。令 $x_i,y_i$ 为沿各块实场的条件均值。它们在半径非零时严格正，由非负场及铁磁符号展开即可。

此时 (7) 与第一块的对应式不变。为说明这一点，固定其余自旋，令一块的维数为 $k$，本点平方半径为 $b$，单点复源为 $v$，记 $P_k(b,v)$ 为球面平均的 $\exp(v\cdot S)$。双线性内积下
$$
  P_k(b,v)=\sum_{r\ge0}
       \frac{b^r (v\cdot v)^r}{4^r r! (k/2)_r},
  \qquad
  2\partial_b\big[b^{k/2-1}\partial_e P_k(b,v)\big]
       =(e\cdot v)b^{k/2-1}P_k(b,v),
$$
其中 $\partial_e$ 对源沿 $e$ 微分。等式按项成立，包含 $k=1$ 和任意 $e$。在第二块取 $e=e_Z+\mathrm i e_W$，于是沿 $e$ 加的额外源不改变 $e\cdot v$。第一块只有一根轴时，取实的 $e_X$，此时不在第一块预加同号荷。两块的 $x_i,y_i$ 分别含 $a_i,b_i$ 因子，边界通量带 $a_i^{m/2}b_i^{n/2}$，故分部仍合法。由此，(2) 至 (10) 的等式在这些维数下均成立。若 $m\ge2$，也可如前在第一块先加同号荷。

特别取 $m=N-2,n=2$，第二块仍为圆周，(8) 的符号证明没有变化，所以任意 $N\ge3$ 都有 (1)。当 $n>2$ 时，(2) 的二次序不需第二块的半径单调性，但尚未由这里的论证取得全部凸函数的 (1)。
