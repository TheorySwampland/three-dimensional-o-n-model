# 稀疏消去只需非对角行和小

**研究推导，待复核。** 在[稀疏点对的镜像消去](../splice/cancel.md)中，将双曲方向的起点从零正腿改成全部变量取一。在这个点对数 Hessian 可用一份齐次占位律估计。间隔要求由点对数的一次幂减到它的对数平方。实稳定性仍适用于所有固定有限分量。

## 齐次占位

给 $m$ 对变量 $(p_i,q_i)$，令 $Q$ 是 $m$ 次齐次多仿射实稳定多项式，系数非负，$Q(0,\mathbf1)=1$。写
$$
 H_{ij}=[p_i\textstyle\prod_{l\ne j}q_l] Q,\qquad
 r_i=\sum_j H_{ij},\qquad
 \Delta=\sum_i\sum_{j\ne i}H_{ij}.
$$
选出 $M\ge2$ 个局部对，指标集为 $I$。设在 $I$ 上 $H_{ii}=1$，$\max_{i\in I}r_i\le1+\delta$，$0\le\delta\le1$，并有 $\sum_i r_i\le C m$。对任意实方向 $v$，各坐标绝对值至多一，在 $I$ 上 $v_{p_i}=-v_{q_i}=\pm1$。则
$$
 \boxed{\quad
        |Q(v)|\le
          \left[C'\left(
              \frac{m-M+1}{m}+\delta+
                     \frac{\Delta\log(2m)}m
                \right)\right]^{m/2}.
       \quad}                                                       \tag{1}
$$
常数 $C'$ 仅依赖 $C$。

在 $(p,q)=(t\mathbf1,\mathbf1)$ 处，用各单项式的贡献作概率权，$0<t\le1$。用 $\xi_\alpha$ 记变量 $\alpha$ 被选中的指示。$\sum_\alpha\xi_\alpha=m$，不同变量的协方差非正，由实稳定的 Rayleigh 不等式。记
$$
 a_i=\mathbb P(\xi_{p_i}=1),\quad b_i=\mathbb P(\xi_{q_i}=1),\quad
 c_i=\mathbb P(\xi_{p_i}=\xi_{q_i}=1),\quad
 d_i=\mathbb P(\xi_{p_i}=\xi_{q_i}=0).
$$
对 $p_i$ 的选取比，增大其它正腿的参数只会降低。条件于 $q_i$ 已选，等价于对 $q_i$ 求导，同一性质仍适用。于是
$$
      \frac{a_i}{1-a_i}\le t r_i,\qquad
          c_i\le t\sum_{j\ne i}H_{ij},\qquad
          \sum_i d_i=\sum_i c_i\le t\Delta .
$$
第二式只需在 $\partial_{q_i}Q$ 中先将其它正腿都置零。最后的等式由总数固定。

对 $A(t)=\sum_{i\in I} a_i(t)$，有
$$
 \begin{aligned}
  t A'(t)
    &=\sum_{i\in I,j}-\operatorname{Cov}(\xi_{p_i},\xi_{q_j})
        \ \ge\sum_{i\in I}(a_i b_i-c_i)\\
    &\ge\sum_{i\in I} a_i(1-a_i)-2t\Delta
        \ \ge\frac{A(t)}{1+(1+\delta)t}-2t\Delta .                 \tag{2}
 \end{aligned}
$$
这里用 $b_i=1-a_i+c_i-d_i$。另一方面 $\log Q(t\mathbf1,\mathbf1)\le C m t$，例如积分 $\sum_i a_i(t)/t$。在 $t_0=m^{-2}$ 时只保留局部 $p_i$ 换掉同对 $q_i$ 的一次项，有
$A(t_0)\ge M t_0 e^{-C/m}$。在 (2) 最后一行乘上积分因子，等价于
$$
      \frac{d}{dt}\left[(t^{-1}+1+\delta)A(t)\right]
                         \ge -2\Delta(t^{-1}+1+\delta).
$$
故 $A(1)\ge M/2-O_C(1+\delta M+\Delta\log(2m))$。把这个下界代回 (2) 中间的估计，
$$
      \sum_{i\in I}(a_i b_i-c_i)\big|_{t=1}
                \ge M/4-O_C(1+\delta M+\Delta\log(2m)).            \tag{3}
$$

在全一处，$\operatorname{Cov}(\xi)$ 的行和为零，故
$$
 \begin{aligned}
 -\partial_v^2\log Q(\mathbf1,\mathbf1)
  &=\sum_\alpha v_\alpha^2\mathbb E\xi_\alpha
                          -\operatorname{Var}(\xi\cdot v)\\
  &=\sum_\alpha v_\alpha^2\mathbb E\xi_\alpha
       -\sum_{\alpha<\beta}(-\operatorname{Cov}(\xi_\alpha,\xi_\beta))
                                (v_\alpha-v_\beta)^2\\
  &\le m-4\sum_{i\in I}(a_i b_i-c_i).
 \end{aligned}
$$
由齐次实稳定性，$Q((\mathbf1,\mathbf1)+u v)/Q(\mathbf1,\mathbf1)$ 为 $\prod_{l=1}^m(1+u\lambda_l)$，$\lambda_l$ 均实，可含零。确实先对正方向 $(\mathbf1,\mathbf1)$ 作一元限制，再倒转变量。上一式左边为 $\sum_l\lambda_l^2$，最高次系数为 $Q(v)/Q(\mathbf1,\mathbf1)$。用 (3)、算术几何平均和 $Q(\mathbf1,\mathbf1)\le e^{Cm}$ 即证 (1)。

## 有向核

用[有荷三角表的幂阈值](diagonal.md#结论)的全部设置，$K=\log(2+R)$，$k=\lceil C_1 K\rceil$，固定 $C_1>0$。把该文深度和间隔条件中的 $C_0 k$ 都换成
$$
                       L=C_0\log^2(2+k).
$$
则对任意 $D>0$，$C_0,B$ 充分大时仍有
$$
 \boxed{\qquad
      \mathcal M\{A(x_i,y_j)\le R^{-B}\text{ 于全部 }i\le j\}
                         \lesssim R^{-D}.
       \qquad}                                                      \tag{4}
$$
方向、整表翻转及辅助次数如原文。若先取 $C_1$ 充分小，仍可用 $g_s R^{-D-\epsilon}$。同样的间隔缩减也适用于[留侧真实桥的短匹配](../splice/cancel.md#留侧真实桥上的短匹配)。

只需说明镜像消去的变化。按[反射平方的辅助标签](../splice/charged.md#反射平方中的额外标签)，取原图 $2k$ 个局部对和 $2a$ 个辅助对的齐次多项式，保留 $a\le a_0=\lceil C_D K/\log K\rceil$。即 $m=2k+2a$，$M=2k$。局部块的非对角元在同侧至多为 $C/(L|i-j|)$，异侧至多为 $C/(L(i+j))$，由轴值比较。辅助内部各项至多 $C/(1+a)^2$，跨块每项至多 $C R^{-\eta/2}/(1+a)$。故
$$
       \delta\lesssim \frac{\log(2+k)}L + R^{-\eta/2},\qquad
       \Delta\lesssim \frac{k\log(2+k)}L+1+k R^{-\eta/2} .
$$
对每一组局部符号和辅助实参数 $|u|\le1$，相应的方向都符合 (1)。于是
$$
                 |Q(v)|\le
          [C(C_0^{-1}+a/k+o(1))]^{m/2}.
$$
这正是引文消去辅助标记所需的界。取 $C_0$ 足够大，再用[只抽一根正腿](diagonal.md#先抽一根腿)及[余腿退火](diagonal.md#余腿退火)即可。后一步所需的行和至多二，因同侧只多 $O(\log(2+k)/L)$。留侧真实桥的应用直接取 $a=0$，也不需要固定记录下的有向抽腿。
