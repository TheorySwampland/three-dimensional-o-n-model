# 从补集得到局部增压与周期分层增压

本页取三维最近邻铁磁 XY 模型的零场自由极限，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$P(f)=\log\langle\exp\sum_i f_iX_i\rangle_0$。使用[压强合并](../../continuity/join.md)的思想，但只把给定源集和其补集合并一次。所得比较以实际横向核度量跨界损失，适用于散点、薄层和一般形状，不要求二阶矩长度控制一阶尾部。

## 同一正背景的两种读数

有限图上取非负源 $a,b$，$h=a+b$。记 $m(h)=\langle X\rangle_h$，$K_h(i,j)=\langle Y_iY_j\rangle_h$。直接用[两源压强](angle.md)及[横向响应](../response.md)有
$$
\begin{aligned}
 0&\le P(h)-P(a)-P(b)\le 2\log(2)\,a^\mathsf T K_h b,\\
 0&\le a^\mathsf T(m(h)-m(a))\le a^\mathsf T K_h b.
\end{aligned}                                                        \tag{1}
$$
第二行用 $m(h)=K_h h$ 和 $K_h\le K_a$ 逐项成立。

若把 $h$ 分成任意有限组 $h^1,\ldots,h^k\ge0$，令
$$
 T_{ij}=(h^i)^\mathsf T K_h h^j,\qquad T_i=\sum_{j\ne i}T_{ij}.
$$
有双向估计
$$
 \boxed{\quad
 \tfrac14\sum_i\log(1+2T_i)
 \le P(h)-\sum_i P(h^i)
 \le 2\log(2)\sum_i T_i .\quad}                                    \tag{2}
$$
对任意排列，按此序逐组加入。第 $i$ 组相对于先前诸组的混合增压不超过它对全补集的混合增压，由 Ginibre 同向增场单调性即可。下界则用[反向控制](angle.md#反向控制与等价判据)及横向核下降，得到至少
$\frac12\log(1+2\sum_{j\text{ 在 }i\text{ 之前}}T_{ij})$。把排列倒过来再做一次，利用 $(1+x)(1+y)\ge1+x+y$ 得 (2)。尤其每组只发出有界总权时，上下界相差有界倍数。

## 有限源窗与全格

令 $h>0$ 为齐次场，$p(h)$ 是单位体积增压，$M(h)$ 是齐次场磁化，$K_h(x)=\langle Y_0Y_x\rangle_h$。有 $\sum_x K_h(x)=M(h)/h$，见[正场统一衰减](../screen.md#正场统一衰减)。取随机位移 $Z$，其分布为 $\Pr(Z=z)=hK_h(z)/M(h)$。任意有限非空集 $U\subset\mathbb Z^3$ 满足
$$
 \boxed{\quad
 0\le p(h)-\frac{P(h\mathbf1_U)}{|U|}
 \le 2\log(2)\,hM(h)\,\mathbb E\frac{|U\setminus(U-Z)|}{|U|}.\quad}     \tag{3}
$$
若左侧改成 $hM(h)-h\sum_{i\in U}m_i(h\mathbf1_U)/|U|$，则式中 $2\log(2)$ 可改成 $1$。

先取 $D\supset U$ 有限。对 $U$ 上的场从 $0$ 到 $h$ 积分，分别令 $D\setminus U$ 上的场为 $0$、相同的积分参数、$h$，得到
$$
 P(h\mathbf1_U)\le
 \int_0^h\sum_{i\in U}m_i(t\mathbf1_D)\,dt\le
 P(h\mathbf1_D)-P(h\mathbf1_{D\setminus U}).
$$
两端差由 (1) 控制。$D$ 穷竭，固定 $i$ 时有 $m_i(t\mathbf1_D)\to M(t)$，因为加边加场比较同时给出自由小盒下界和齐次大盒上界。$K_{h\mathbf1_D}(i,j)$ 在固定点对上也收敛到 $K_h(i-j)$。一种直接证明是正场下任意整数谐波的余弦期望在增场和增边时不减，故同样夹逼，$Y_iY_j$ 取两种谐波之差。对全补集的二次型勿直接对无穷和使用逐项极限，而写为
$$
 h^2\sum_{i\in U,j\in D\setminus U}K_{h\mathbf1_D}(i,j)
 =h\sum_{i\in U} m_i(h\mathbf1_D)-h^2\sum_{i,j\in U}K_{h\mathbf1_D}(i,j).
$$
右侧仅含有限项，传到极限后再用 Ward。$p(h)=\int_0^h M(t)dt$ 同样由自由盒内点夹逼和有界收敛得到。这证明 (3)。

对边长 $R$ 的立方体，右端期望恰为
$$
 \mathbb E\left[1-\prod_{k=1}^3(1-|Z_k|/R)_+\right]
 \asymp \mathbb E\min(1,|Z|_\infty/R).
$$
上界可用 $\mathbb E|Z|_1/R$，甚至仅需截断一阶矩。用 $\mathbb E|Z|_2^2=6\xi(h)^2$ 时，由 $\rho=hM\xi^2$ 得误差至多 $C\sqrt{hM\rho}/R$。此处 $hM$ 以齐次正场实际值读取。

还可给出一个非线性反向界。取 $R$ 方块平铺格子，用 (2) 逐组处理大方块中边长 $R$ 的小立方体，余条忽略，得
$$
 p(h)-\frac{P(h\mathbf1_U)}{R^3}
 \ge \frac1{4R^3}\log\left(1+2R^3 h M\,
                  \mathbb E\frac{|U\setminus(U-Z)|}{R^3}\right).        \tag{4}
$$
固定 $R$ 令大方块增大，去掉距大盒边界任意固定距离以内的项，剩余每个 $T_i$ 由上面的有限和表达式及夹逼一致收敛，随后再取消到边界的距离限制。故当 $R^3h M$ 有界时，(3) 右边是准确到常数因子的跨界压强损失。

## 正场位移的紧性判据

取 $\beta_\chi\le\beta\le\beta_m$。令 $A(h)=hM(h)$。如下条件中的任一个都足以排除协方差不全为接触项的高斯子列，并给出非高斯子列的存在。

* 对某个 $q>0$，$\limsup_{h\downarrow0} A(h)^{q/3}\mathbb E |Z|_\infty^q<\infty$。特别可取一阶矩。
* $A(h)^{1/3}Z$ 在 $h\downarrow0$ 时紧。等价地，
  $$
  \lim_{L\to\infty}\limsup_{h\downarrow0}
       \mathbb E\min(1,A(h)^{1/3}|Z|_\infty/L)=0.                         \tag{5}
  $$

第一条由 Markov 推出第二条。紧性推出 (5) 可把期望分为有界集和尾部，反向直接取阈值 $L$。一阶矩条件还可写为 $\sup_{h\downarrow0}A(h)(\mathbb E|Z|_\infty)^3<\infty$。这些条件均不要求小概率长位移在二阶矩中可忽略。

证明沿用[有限尺度判据](../volume.md#有限尺度的不等式)。若有这种高斯子列，可取方差归一化的四阶缺口 $d_R\to0$ 以及固定 $0<\epsilon,\delta<1$ 使 $X_{\lfloor\epsilon R\rfloor}\le(1-\delta)X_R$，其中 $X_R$ 是半边长 $R$ 立方体的零场点积和。取 $h=t/\sqrt{R^3 X_R}$，$a=1+C t^2\sqrt{d_R}$。则
$$
 R^3 A(h)\ge\frac{t^2}{2a},\qquad
 \Pr(|Z|_\infty>\epsilon R)
 \ge 1-a\frac{X_{\lfloor\epsilon R\rfloor}}{X_R}.
$$
固定 $t$ 送 $R\to\infty$，得到
$$
 \limsup_{h\downarrow0}
 \Pr\left(A(h)^{1/3}|Z|_\infty>\epsilon(t^2/3)^{1/3}\right)\ge\delta .
$$
再令 $t\to\infty$ 即矛盾。非高斯子列的存在沿用同页的纪录尺度重构。

若只要求**存在**协方差不全为接触项的非高斯子列，则只需某固定 $L<\infty$ 满足
$$
 \liminf_{h\downarrow0}
 \Pr(A(h)^{1/3}|Z|_\infty\le L)>0.                                      \tag{6}
$$
取[纪录尺度](../../infrared/scale.md)使 $X_{\lfloor\epsilon R\rfloor}/X_R\le C\epsilon^\alpha$，其中 $\alpha>0$。沿此列的任意高斯极限都使上式的 $\delta$ 可任意逼近一，先取 $\epsilon$ 小再取 $t$ 大即可排除。条件 (6) 还给出 $M(h_R)\asymp\sqrt{X_R/R^3}$，因为[自然场的磁化下界](../equation.md)使 $A(h_R)^{1/3}R\gtrsim1$，于是半径 $C_L R$ 内保留正比例横向行和，从而 $M(h_R)/h_R\lesssim X_{\lfloor C_L R\rfloor}\lesssim X_R$。此处 $h_R=(R^3 X_R)^{-1/2}$。

(5) 和 (6) 在临界点均仍待证。若仅知 $\liminf$ 为正而未证紧性，上述方法不能排除同时含有足够大接触分量的高斯极限。
