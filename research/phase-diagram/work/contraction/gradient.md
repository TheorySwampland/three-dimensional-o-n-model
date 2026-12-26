# 全表温标的正梯度与一致指数矩

研究推导，待复核。给定所有点的一根轴的平方表 $q_i=X_i^2$，仅用冻结符号图的光滑读数。它有一个逐表精确的梯度归一式。虽然每点都有可能很靠近 $q_i=0$，消去归一式中的全部 $q_i$ 后，梯度和仍有一致指数矩。此估计还能用于按温差同时截去所有点的平方模。

## 读数

取有限盒 $B=Q_R$，$V=|B|$，固定正紧区间 $I=[b_0,b_1]$。每点取独立公平号 $\sigma_i$，令 $S_i=\sqrt{t q_i}\,\sigma_i$，用作用 $\sum_{ij\subset B} S_i S_j$。定义
$$
 \begin{aligned}
     h&=R^{-1/2},\qquad
     P(t,q)=V^{-1}\log\left\langle e^{h\sum_i S_i}\right\rangle,\qquad
     G(t,q)=\frac{P(t,q)}{P(t,q)+h^{3/2}},\\
     f_R(q)&=\log b_1-\int_{b_0}^{b_1}G(t,q)\,\frac{dt}{t},
           \qquad w_i(q)=-\partial_{q_i} f_R(q),\qquad W=\sum_i w_i .
 \end{aligned}
$$
$P$ 对 $q$ 在整个闭立方体上光滑，包括各面。按符号求和，两项配分只出现各点 $\sqrt{q_i}$ 的偶次幂，且在实表上严格正。由 Griffiths 比较和 $t,q$ 只以乘积出现，
$$
    \boxed{\qquad
       w_i\ge0,\qquad U:=\sum_i q_i w_i
               =G(b_1,q)-G(b_0,q)\in[0,1].
           \qquad}                                                   \tag{1}
$$
下列结果中原自旋可按任意固定 $N\ge2$ 的零场 Gibbs 态抽取，也可取任意外自旋的有限盒或偶周期。原逆温只需有固定上界，不必在 $I$ 内。存在 $c,C>0$ 使
$$
            \boxed{\quad
              \mathbb E(e^{cW}-1)\le C\,\mathbb E U .
                 \quad}                                              \tag{2}
$$
特别地，将 $f_R$ 看作原自旋的函数，有
$$
    \left(\sum_i |\nabla_{s_i}f_R|\right)^2
           =4\left(\sum_i\sqrt{q_i(1-q_i)}w_i\right)^2
           \le4 U W .
$$
因此单点球面梯度范数的和有统一的高斯尾。若 $\mathbb E U>0$，以 $w_i\,d\Pr/\mathbb E W$ 在点和表上联合抽样，$W$ 仍有一致指数矩，即使 $\mathbb E U$ 很小也一样。

## 抬高任意一个数字

在任一点 $j$ 只将 $q_j$ 提高 $d\ge0$ 得 $\widetilde q$，仍在单位区间内。则对全部 $i$，包括 $i=j$，
$$
             \boxed{\quad w_i(\widetilde q)
                         \ge e^{-C d} w_i(q).\quad}                  \tag{3}
$$
取 $0\le v\le h$，令 $Z_v$ 为加场 $v$ 后的配分，$m_v=V^{-1}\sum_i\langle S_i\rangle_v$。有
$$
          P=\int_0^h m_v\,dv,\qquad
                 Z_v^2\partial_{q_i}m_v
               \ \text{对所有 }q_j\text{ 的幂级数系数非负}.
$$
事实上先对尺度 $\sqrt{q_i}$ 求导，微分测试前因子产生的项由普通符号求和非负。微分作用的项乘回配分平方后，用两份测试之差乘两份相应作用之差的公式。将相同先验的两份单位符号写成和差变量，逐项展开只有非负系数，符号平均后的每个矩非负。各 $\sqrt{q_j}$ 的次数均可单独保留，反号给所需偶次性，见[半格图中的系数比较](offset.md#在单个偶点付费)。

先积掉点 $j$ 的符号，所得因子为 $\cosh(\sqrt{q_j} A)$，其中 $|A|\le6b_1+\sqrt{b_1}$。所以 $|\partial_{q_j}\log Z_v|\le C$ 及 $|\partial_{q_j}P|\le C/V$。从而抬高时 $\partial_{q_i}m_v$ 至少为原来 $e^{-C d}$ 倍，$\partial_{q_i}P$ 也如此。最后 $\partial_{q_i}G$ 中的额外因子 $h^{3/2}/(P+h^{3/2})^2$ 之比至少为 $e^{-C d/(Vh^{3/2})}$。因 $Vh^{3/2}\ge1$，对 $t$ 积分即得 (3)。

## 指数矩

给定其余原自旋，$q_i$ 的密度与 $\operatorname{Beta}(1/2,(N-1)/2)$ 在两个固定倍数之间，来自单点场有界。取 $n\ge1,\ r=1/(8n)$，则区间 $[0,r]$ 的条件概率至多为 $[r,2r]$ 的常数倍。若 $q_i<r$，将它改为 $[r,2r]$ 内任一值，$w_i W^{n-1}$ 至少为原来 $e^{-2Cnr}$ 倍，由 (3) 同时用于所有点。对两段分别取条件平均，在其它取值直接用 $q_i\ge r$，可得
$$
   \mathbb E[w_i W^{n-1}]\le C_1 n\,\mathbb E[q_i w_i W^{n-1}].
$$
对 $i$ 求和并用 (1)，
$$
       \mathbb E W^n\le C_1 n\,\mathbb E[U W^{n-1}]
                         \le C_1^n n!\,\mathbb E U .
$$
幂级数求和得 (2)，加一份 $W$ 同理。特别对固定 $i$，$\mathbb E w_i\le C_1\mathbb E q_i w_i$，这是不随盒长变化的比较。

## 确定或任意依赖的误差

令 $q^-_i(s)=(q_i-s)_+$，$q^+_i(s)=\min(q_i+s,1)$。在 $0\le s\le1/4$，设
$$
     W_-(s)=\sum_{q_i>s} w_i(q^-(s)),\qquad
     W_+(s)=\sum_{q_i+s<1} w_i(q^+(s)).
$$
有 $\mathbb E\exp(c W_\pm(s))\le C$ 一致成立。对 $W_-$ 的证明只把上节两段平移成 $[s,s+r]$ 和 $[s+r,s+2r]$。第一段仍只有第二段固定倍数的条件概率，$q_i\le s$ 的原子不计入求和。对 $W_+$，若 $s\ge r$ 则所有新数字已经至少为 $r$。若 $s<r$，将 $q_i<r-s$ 的数字改到 $[r-s,2r-s]$ 即可。对两个方向，抬高操作都保持该项仍在求和内，归一式改用所求和的子集不超过一。

故若第二张表 $q'$ 以任意方式由原表和新随机量构造，只要求几乎处处 $\max_i(q_i-q_i')_+\le s$，则
$$
         \mathbb E\exp\left(\frac{c}{s}
                        (f_R(q')-f_R(q))_+\right)\le C
                        \qquad(0<s\le1/4).                           \tag{4}
$$
确实由单调性，分子中的正部至多 $\int_0^s W_-(u)\,du$，再用 Jensen。反方向用 $W_+$。两张表在某个事件上才满足距离限制时，也可在左侧乘该事件的指示量，右边不变。未要求移位后的表有条件密度下界。

## 温度导数与正权

取 $N=3$，原表来自 $b\in(b_0,b_1)$ 无磁化平移不变态。若 $b\in\mathcal D_3$，则
$$
              f_R\to\log b,\qquad U\to1
                             \quad\text{依概率}.                     \tag{5}
$$
若只知无磁化，则 $\Pr(f_R<\log b-\tau)\to0$，$\tau>0$ 任意。事实上对固定 $t<b$，由[弱侧符号衰减](../resample/decay.md#结论)和 Ising 的 GHS，$\mathbb E P(t,q)\le C_t h^2$。对 $t>b$ 从发散点出发，由[强侧符号磁化](../resample/order.md#结论)及遍历定理，几乎处处最终有 $P(t,q)\ge c_t h$，只需在正边界用 Jensen 再去边。故 $G(t,q)$ 在两侧分别趋于零和一。用有界收敛及 (1) 即得 (5)。

对其它只读一轴的读数也可用上述推导。特别地，假如 $J\subset (b_0,b_1)$ 是无磁化发散开区间，令 $H_L=\sum_{ij}s_i\cdot s_j$ 为偶周期的总边能，对光滑紧支测试 $\psi$ 于 $J$，有
$$
      \lim_{R\to\infty}\lim_{L\to\infty}\int_J
           b\psi(b)\operatorname{Cov}_{b,L}(f_R,H_L)\,db
                                      =\int_J\psi(b)\,db.             \tag{6}
$$
这是将有限周期均值导数分部，先取周期局部极限，再用 (5)。这里的记录既不用邻域和也不含原温度。

在任意有限偶周期还可直接用[全局旋转分部 (1)](../resample/rotation.md#二阶式)。记
$K_{ij}=\mathbb E[X_i X_j\mid q]$，$D_{ij}=\mathbb E[Y_iY_j\mid q]$，$Y$ 为另一根轴，$T_{ij}=K_{ij}D_{ij}$，盒外点的 $w_i$ 置零。则
$$
  \begin{aligned}
       -\operatorname{Cov}(f_R,q_i)
          &=\tfrac43\mathbb E\sum_j T_{ij}w_j,\\
       -\operatorname{Cov}(f_R,X_i X_j-Y_iY_j)
          &=\mathbb E\sum_v w_v(K_{iv}D_{jv}+K_{jv}D_{iv}),\\
       \mathbb E\sum_{ij}T_{ij}\partial_jw_i
          &=\tfrac34\mathbb E(U-W/3).
  \end{aligned}
$$
各式均用真实等向温度。所有 $w_i$ 非负，且由 (3) 有 $\partial_j w_i\ge-C\min(w_i,w_j)$。最后一式的右端一致有界，但没有将左侧正负部分分别估计，也未由此排除 (6)。
