# 归一二次势传到真面的误差

**研究推导，待复核。** 三维零场最近邻单位球面，$N=4$，在偶周期磁化率端点取原温度的周期热力学极限。用[二次势窗口](sector.md)的 $1<\rho<3$ 纪录，不要求 W 或 $G^2$ 的局部可积性。以下在零场真面空间得到一份强一阶展开，特别补上[二荷偶部 (1)](even.md#分开势支撑后的二荷偶部)未确定的零剂量导数。

## 两处分离的响应

写 $z=x_1+\mathrm i x_2,\ w=y_1+\mathrm i y_2,\ D=|z|^2-|w|^2$。$K(i,j)=\langle z_i^2\bar z_j^2\rangle$。关于一个格点坐标面反射 $\theta$，给定该面的真自旋记作 $\Pi$。$0\le v_i\le C/(R^3 b_R)$ 支在开负侧，距面至少 $c_0R$，支撑及镜像在边长 $CR$ 的盒中。令
$$
    V=\sum_i v_iD_i,\qquad
    S(h)=\langle e^{h\cdot D}\rangle,\qquad
    L_t=\frac{\Pi e^{tV}}{S(tv)} .
$$
则对 $|t|\le c$ 有
$$
 \boxed{\qquad
     \|L_t-1-t\Pi V\|_2\lesssim |t|^{3/2},\qquad
     \|\Pi V\|_2^2=\sum_{i,j}v_i v_j K(i,\theta j)\lesssim1 .
                  \qquad}                                           \tag{1}
$$
特别是对正侧任意可积读数 $F$，只要 $\Pi F$ 有二阶矩，就有
$$
          \langle F\rangle_{tv}
               =\langle F\rangle+t\langle FV\rangle
                       +O\big(|t|^{3/2}\|\Pi F-\langle F\rangle\|_2\big) .
                                                                    \tag{2}
$$
$\langle\cdot\rangle_h$ 是加势 $h\cdot D$ 后的归一期望。这里用的范数只在真面上计算，原体积指数未必有一致矩。

对于开正侧的 $x,y$，两点互距、各自到面距离均为 $\asymp R$，且都在上述固定倍率盒中，(2) 具体给出
$$
 \boxed{\quad
      \langle z_x^2\bar z_y^2\rangle_{tv}
           =K(x,y)+t\sum_i v_i\langle z_x^2\bar z_y^2 D_i\rangle
                          +O(|t|^{3/2}b_R^2).
                  \quad}                                           \tag{3}
$$
因为 $F=z_x^2\bar z_y^2$ 的条件二阶范数平方是四枚分离双荷的反射矩，按[逐腿界](../twoplane/envelope.md#分离多点)为 $O(b_R^4)$。(3) 是先送格距后仍可使用的一阶式。若只要求三点都分离，可逐点沿有间隙的坐标分面使用，不过此处对同一份 $v$ 要求一张公共分面。

## 交叉二阶导数

对任意有限图及逐点非负势 $h$，记 $K_h(i,j)=\langle z_i^2\bar z_j^2\rangle_h$。有
$$
       0\le\partial_i\partial_j\log S(h)
                     \le \tfrac12(K_h(i,j)+K_{-h}(i,j)).
                                                                    \tag{4}
$$
首式在两同势平面之间用振幅 FKG。对次式取[两种分面 (3)](sectorpair.md#再按异势的两轴分面)的
$$
       D_1=x_1^2-y_1^2,\qquad D_2=x_2^2-y_2^2,\qquad T=D_1-D_2 .
$$
在混合平面上第一块的 $D_{1,i}$ 为非负振幅乘二阶余弦，故按同一证明有 $\operatorname{Cov}_h(D_{1,i},D_{2,j})\le0$。同势图中交换两个混合平面不改变权重，所以
$$
  \operatorname{Cov}_h(D_i,D_j)
       \le 2\operatorname{Cov}_h(D_{1,i},T_j)
       =\langle T_i T_j\rangle_h .
$$
按原来的两个平面独立转角，末式等于 (4) 的右端。在 $h=0$ 时混合平面间亦有独立转角，上界取等。

在 $h=u v+w\,\theta v$、$0\le u,w\le t\le c$ 时，[短表估计 (2)](sector.md#短表)给
$$
         |K_{\pm h}(i,\theta j)-K(i,\theta j)|
                    \lesssim t b_R^2\qquad(i,j\in\operatorname{supp}v).
$$
实际所用表为两个反向双荷，允许势与端点重合。势表 $h/t$ 可乘一固定小常数满足该页条件，取 $\theta$ 指数小于 $3-\rho$ 即可，此处指数与反射符号无关。上述有限图结论传至全格只用固定支撑的自旋矩。

## 范数与一次内积

记 $C=\sum v_i v_j K(i,\theta j)$。由[整层条件独立](../../ising-ii/plane.md#整层-markov-性)与 (4) 在零场的等号，$C=\|\Pi V\|_2^2$。同理，取 $0\le t\le c$，
$$
     \begin{aligned}
     \log\mathbb E L_t^2
        &=\log S(t v+t\,\theta v)-2\log S(tv)\\
        &=\int_0^t\!\int_0^t
          \operatorname{Cov}_{u v+w\,\theta v}(V,\theta V)\,du\,dw
           \le t^2 C+O(t^3).
     \end{aligned}                                                   \tag{5}
$$
这里没有分别估计两份同侧方差。

又有
$$
                    \mathbb E[L_t\Pi V]
                       =\langle\theta V\rangle_{t v}
                       = t C+O(t^2).                               \tag{6}
$$
具体在位置 $y=\theta j$ 取[实际时间一访 (1)](sectorpair.md#结论)中的两根重合端腿，$P(t)=\langle|z_y|^2\rangle_{t v}$，故 $\langle D_y\rangle_{t v}=P(t)-P(-t)$。零剂量的一访为 $\sum_i v_i K(y,i)/2$。两次时间代价为 $O(b_R)$，因为第一枚切口给两条 $y\to i$ 共表桥，再读一访由短表上界为 $O(b_R^2)$，最后乘 $\sum v_i=O(1/b_R)$，也见[远盒合根 (3)](sector.md#一只远盒的磁响应)。故 $\langle D_y\rangle_{t v}=t\sum_i v_i K(y,i)+O(t^2 b_R)$，得 (6)。

展开 (1) 的平方，代入 (5)–(6) 及 $\mathbb E L_t=1$ 即得 $O(t^3)$。两平面对换给负的 $t$。最后以真面为条件分开 $F$ 与 $V$，再用 Cauchy 即得 (2)。
