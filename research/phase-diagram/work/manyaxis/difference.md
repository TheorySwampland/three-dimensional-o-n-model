# 用每处任意有限差分代替投影梯度，保留单位圆周二点

**研究推导，待复核。** 接[平面单点权的交叉抵消](cancel.md#先在一般隐轴数下消去一项)及[线性提升](design.md#线性解的存在)。取任意有限铁磁零场单位球面图，$N\ge3$。每点总边强及度数有上界。隐去一个平面，$z_i$ 是全部 $N-2$ 根可见投影，$s_i=1-|z_i|^2$ 为隐平面平方长度。本页用 $s_i$ 代替通常的 $r_i^2$，整根自旋另记 $\omega_i$。

## 结论

给定 $z$，$G_{ij}$ 是边强 $J_{ij}\sqrt{s_i s_j}$ 的完整隐圆周图上**单位方向**点积的均值，$G_{ii}=1$。取任意非空位置集 $S$ 和确定权 $c_i>0$。任意平方可积 $F=F(z_S)$ 满足
$$
 \boxed{\qquad
     \operatorname{Var} F
        \le C E\sum_{i\in S}\frac{H_i}{c_i}|F-F_i|^2,
            \qquad H_i=\sum_{j\in S} c_j G_{ij}.
        \qquad}                                                     \tag{1}
$$
$F_i$ 是任意可见平方可积读数，只要求不读第 $i$ 处，可读 $S$ 外。常数只读分量数和上述图的局部上界。此处没有对 $F$ 的单调性、连续性和取值范围作假设。因而[正凹权的球面梯度式 (2)](concave.md#任意单点形状)在保留相同二点权的情况下，可以改成按点擦除或重采。证明需要用到交叉抵消后余下的**同点二阶项**。

## 每个位置的散度

先让 $S$ 是全图，并取光滑 $F$。取足够小的 $\tau>0$，允许依赖整图和所有 $c_i$。记
$$
  q_i=s_i+\tau,\qquad a_i=c_i/\sqrt{q_i},\qquad
  K_{ij}=\tfrac12\sqrt{s_i s_j}G_{ij},\qquad m_i=\sum_j K_{ij}a_j.
$$
取[线性解](design.md#线性解的存在)，$w_i=\nabla_i\psi$，
$R=F-E F$。令 $b_i=z_i\cdot w_i$。将[变权散度](adaptive.md#变权的平方式)按**速度 $w_i$ 所在点**分成 $R=\sum_i R_i$，则
$$
 R_i=\left(a_i+\sum_k J_{ik}m_k\right)b_i
        -m_i\left(\operatorname{div}_i w_i+\sum_k J_{ik}w_i\cdot z_k\right)
        -K_{ii}\nabla_i a_i\cdot w_i .
                                                                    \tag{2}
$$
一次分部仅用一个位置的速度给 $E[R_i\mid z_{\ne i}]=0$。由[抵消式 (4)](cancel.md#先在一般隐轴数下消去一项)取 $d=2$，
$$
 E\sum_i m_i a_i\left(
        |w_i|^2+\frac{b_i^2}{q_i}
                       +s_i\|\partial_i w_i\|_{\rm HS}^2\right)
                           \le C E R^2 .                            \tag{3}
$$
确实按[奇权的正则化](cancel.md#在隐平面半径为零处允许奇权)取 $p=1/2$，其 $A_i$ 下界为
$\tfrac12a_i(I+z_i z_i^{\mathsf T}/q_i)$。另由 $M_{ii}$ 的一组指标只取 $i$，有
$M_{ii}\ge s_i a_i m_i/4$。

## 靠近边界前的逐点估计

固定表。角 Ginibre 及单边圆周下界给
$$
         G_{il}\ge G_{ik}G_{kl}
                   \ge c J_{ik}\sqrt{s_i s_k}\,G_{kl}.
$$
第一步可固定 $\theta_k=0$。此时 $G_{il}$ 中的余弦乘积均值由 Ginibre 至少是 $G_{ik}G_{kl}$，正弦乘积均值在给出各余弦后由铁磁符号模型非负。于是对每个邻点 $k$，$K_{il}\ge c J_{ik}s_i K_{kl}$。逐个乘 $a_l$ 求和，再用度数上界，故
$$
     \sum_k J_{ik}m_k\le C m_i/s_i,\qquad
      a_i\le2m_i/s_i,\qquad
            |K_{ii}\nabla_i a_i\cdot w_i|\le a_i|b_i|/2.
$$
另外有
$$
   m_i\le\tfrac12\sqrt{s_i}H_i,\qquad
   m_i\le C s_i\left(c_i/\sqrt{q_i}+\sum_j c_j\right),
$$
后一式用[首尾一步](reflect.md#首尾一步)的 $G_{ij}\le C\sqrt{s_i s_j}$ 对异点。取 $\tau<1/8$ 且 $\sqrt{3\tau}\sum_j c_j\le\min_i c_i$，即有
$$
      s_i\le2\tau \ \Longrightarrow\ m_i\asymp c_i s_i/\sqrt{\tau},
           \qquad \frac{m_i\sqrt{q_i}}{s_i H_i}\le C
                         \quad\text{在整个开球内}.                \tag{4}
$$

由 (2)，$(c_i/H_i)|R_i|^2$ 至多为下列三项之和乘固定常数，
$$
        \frac{c_i m_i^2}{H_i}\left(
           |w_i|^2+\|\partial_i w_i\|_{\rm HS}^2+b_i^2/s_i^2
                              \right).
$$
前两项由 (4) 直接受 (3) 相应项控制。最后一项在 $s_i\ge\tau$ 时同样成立，因为 $q_i/s_i\le2$。在 $0<s_i<\tau$ 时只需控制
$$
                       c_i^2 b_i^2/\tau .                            \tag{5}
$$

## 在最后一小段用二阶项

给出其余所有自旋及 $z_i$ 的方向 $e$。在 $0<s_i<2\tau$ 上，$s_i$ 的条件密度与常数可比，比例只读 $N$ 及入射边强度上界。确实未加权前为常数乘 $(1-s_i)^{(N-4)/2}$，再积掉本点隐角的因子上下有界。$N=3$ 时方向为一个符号，仍成立。

对 $v(s)=e\cdot w_i(\sqrt{1-s}\,e,z_{\ne i})$，
$$
  \int_0^\tau v(s)^2\,ds
        \le C\int_\tau^{2\tau}v(s)^2\,ds
                     +C\int_0^{2\tau}s^2 |v'(s)|^2\,ds .
$$
由 $\int_0^t v^2=t v(t)^2-2\int_0^t s v v'$，吸收一半后对 $t\in[\tau,2\tau]$ 平均即可。$|v'|\le C\|\partial_i w_i\|_{\rm HS}$，且 $v^2\asymp b_i^2$。乘 $c_i^2/\tau$，按 (4)，右端两项分别受 (3) 的 $b_i^2/q_i$ 及同点二阶项控制。故 (5) 在平均后也足够，没有留下 $s_i^{-1}$ 的积分。

这证明
$$
              E\sum_i (c_i/H_i)|R_i|^2\le C E R^2.
$$
在 $E R^2=E[F R]=E\sum_i (F-F_i)R_i$ 上用 Cauchy 得 (1)。$\tau$ 不出现在结论中。在固定有限图上按均方逼近即可去掉光滑性，因为 $H_i/c_i$ 有确定上界。最后将 $S$ 外的 $F_i$ 取为 $F$，相应 $c_i$ 送零，得到一般版本。
