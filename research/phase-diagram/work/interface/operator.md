# 非负 Fourier 乘子的逆矩与熵

**研究推导，待复核。** 固定任意 $N\ge2$，采用[对称 Bessel 记录的酉移动](../record/local.md#精确的离散算子)。对下述乘子可在一个统一的谱比较中把自旋的负矩传给记录。这也给出[移荷二次式的反集中](small.md#结论)的另一个证明。

## 乘子与记录

取实非负的有限角 Fourier 多项式
$$
                 F(V,\theta)=\sum_q c_q(V) E_q(\theta)\ge0,
       \qquad E_q(\theta)=e^{\mathrm i\sum_i q_i\theta_i},
$$
其中 $c_{-q}=c_q\ge0$ 为有界可测函数。在 $m_*=0$ 时只用中性荷，在 $m_*>0$ 时允许一切有限整数荷。取 $P$ 上的随机变量和算子
$$
   T=\sum_q c_q R_q,\qquad
   A=\sum_q c_q U_q,\qquad
   (U_q g)(V,b)=R_q(V,b)g(V,b-q),\qquad A1=T .
$$
由[亲和度内积](../record/tolerance.md#两点的实现)和移动的群性质，$A$ 在向量一上的谱分布即 $F$ 在 $\nu$ 下的分布，因为每个整数次幂都有相同的矩。$A$ 自伴非负，非负性也可直接由可交换酉算子的联合谱定理看出。这里即使 $c_q$ 只给定为可测函数，也可先用简单函数逐项一致逼近，同时给 $F$ 添趋于零的常数抵消一致误差。对简单函数的公共分块，每块的 $U_q$ 仍为可交换酉算子。中性荷群上的每个特征标可用一组相对角表示，故逐点非负足够。

记 $T$ 的乘法算子为 $D$。则对其二次型定义域内的 $g$，
$$
     \boxed{\quad
      \langle g,(D-A)g\rangle
           =\frac12\sum_q\mathbb E_P\left[
                   c_q R_q |g(V,b)-g(V,b-q)|^2\right]\ge0.
     \quad}                                                          \tag{1}
$$
这只需在第二项的平方中以 $b-q$ 换元，平方根密度使权与反向移动一致。对有界 $g$ 先展开，后用截断及 $A$ 有界即可。

## 逆矩、正矩和两个方向的熵

取 $t>0$。由 (1)，
$$
    \boxed{\qquad
            \mathbb E_P\frac1{T+t}\le \nu\left(\frac1{F+t}\right).
    \qquad}                                                          \tag{2}
$$
事实上在 $D+t$ 的逆上用二次变分式，将 $D$ 换成 $A$ 只会增大上确界，再读向量一的谱分布。也有
$$
 \begin{aligned}
    \mathbb E_P T^a &\le \nu(F^a),
                    && -1\le a<0\quad\text{或}\quad 1\le a\le2,\\
    \mathbb E_P T^a &\ge \nu(F^a),
                    && 0<a\le1\quad\text{或}\quad 2\le a\le3 .
 \end{aligned}                                                       \tag{3}
$$
负幂允许无穷，$a=1,2$ 均为等号。具体地，对 $0<s<1$，以正权 $t^{-s}$ 积分 (2) 给负幂 $-s$。将 $x/(x+t)=1-t/(x+t)$ 对正权 $t^{s-1}$ 积分，给 $s$ 的方向。对于 $1+s$，同一正权下改用 $x^2/(x+t)=x-t+t^2/(x+t)$ 并使用一阶矩等号。对于 $2+s$ 再改用 $x^3/(x+t)=x^2-tx+t^2-t^3/(x+t)$。上述积分等式均可用 $t=xu$ 验证。$a=3$ 也可对 $g=T$ 用 (1)，若三阶矩无穷则显然。

若 $\nu(F)=1$，在零处及一处由 (3) 取导数得
$$
        D_{\rm KL}(P\Vert T P)\le -\nu(\log F),\qquad
        D_{\rm KL}(T P\Vert P)\le \nu(F\log F).
$$
首式允许无穷，可从正幂一侧取差商，$x\le1$ 处用单调收敛，另一侧由一阶矩控制。次式用介于一二阶的差商及二阶可积性。另有更定量的 (2) 余项，以 $g=(T+t)^{-1}$ 在 $A+t$ 的变分式中作测试，
$$
       \nu\left(\frac1{F+t}\right)-\mathbb E_P\frac1{T+t}
                  \ge \langle g,(D-A)g\rangle .
$$

## 两个例子

取 $F=|M_f|^2$ 即有 $T=T_f$，用[零场磁窗的负矩 (1)](small.md#结论)和 (3) 直接得 $T_f$ 的全部所列负矩。这一步不再需要给定净次数后的高阶移荷上界。反过来，本页没有给出该逐记录上界。

对有限角向增耦合
$$
         F=\exp\left(\sum_{ij} t_{ij} r_i r_j
                                \cos(\theta_i-\theta_j)\right),
                      \qquad t_{ij}\ge0 ,
$$
其所有 Fourier 系数非负且一致绝对可和。此时同一证明成立。可将每项指数先用其 Taylor 多项式逼近，取次数充分大使整个乘积仍为正。算子范数和向量一的 $L^2$ 范数共同收敛，(1) 也可直接按非负项求和。因此
$$
                    \mathbb E_P\log T\ge\nu(\log F).
$$
这项比较只用角向作用增量，没有处理另外 $N-2$ 个分量上的变温作用。
