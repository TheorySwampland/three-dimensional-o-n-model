# 异迹重复相遇与二次谐波的横向平方和

**研究推导，待复核。** 沿用[同终点与全部交点](contact.md)的两份配对。将差角的一次四腿插入与和角的一次四腿插入相减，在远距部分只须支付第二谐波的**横向**平方和，免去正场同号项。近距则用多枚相遇点恢复真二荷单位。

## 有限图

任意有限铁磁单位圆图，非负纵场。记
$$
 \begin{aligned}
   H_{xy}&=\langle z_x^2\bar z_y^2\rangle_h,
   &D_{xy}&=\langle z_x^2 z_y^2\rangle_h,\\
   L_{xy}&=\langle\sin2\theta_x\sin2\theta_y\rangle_h
                 =(H_{xy}-D_{xy})/2,\\
   S_x&=\sum_{\gamma\ne\eta} R_{\gamma,x}R_{\eta,x},
   &s_x&=E(S_x\mid n),\\
   Q_{xy}&=E\sum_{\gamma\ne\eta}
              R_{\gamma,x}R_{\eta,x}R_{\gamma,y}R_{\eta,y}.
 \end{aligned}
$$
$z_x=\exp(\mathrm i\theta_x)$，$n$ 只含无向重数与标号，开迹对有序。对不同的点 $x,y$ 有
$$
 \boxed{\quad
        2Q_{xy}+E[(S_x-s_x)(S_y-s_y)]\le 2L_{xy}^2 .
       \quad}                                                      \tag{1}
$$

用和差角 $\alpha,\delta$。一次插入 $\cos 4\delta_x$ 的[四腿拆法](contact.md#二次谐波的场强导数)在给定 $n$ 后给 $s_x$，所以
$$
       E s_x s_y=\langle\cos4\delta_x\cos4\alpha_y\rangle=H_{xy}D_{xy}.
$$
另一方面断言
$$
         \frac{H_{xy}^2+D_{xy}^2}2
           =\langle\cos4\delta_x\cos4\delta_y\rangle
                 \ge E S_x S_y+2Q_{xy}.                            \tag{2}
$$
两处先各选不同的两个配对段，插入 $\Re(1,\mathrm i)^{\otimes4}$。沿用原无标记配对权时，每处对有序的段支付两份额的条件乘积均值，另有下述收缩因子。只要有一段路将某处的两枚标腿相连，收缩即为零。否则取实部时在每个位置把四枚标腿同时选成 $(1,\mathrm i)$ 或同时选成 $(1,-\mathrm i)$，再平均。连到场的腿给一，两处间相连的腿在符号相反时给二，同号时给零。原有触标闭圈各须除以二，未触标闭圈不动。故各结果都非负。

只保留在 $x,y$ 各自选了两条不同开迹的情形，没有选中闭圈。若两对开迹无公共者，收缩为一。若有一条公共者，两处之间有一条连接，收缩仍为一。若是同一对，两处之间有两条连接，收缩为二。相对 $E S_x S_y$ 的额外一份，恰对应于 $x$ 处的有序对在 $y$ 处正序或逆序出现，给出 $2Q_{xy}$。由 (2) 减去 $E s_x s_y$ 即得 (1)。

任选含对角线的点对集 $\mathcal N$，记 $S=\sum_x w_x S_x$，$Q=\sum_{x,y}w_xw_y Q_{xy}$，权表 $w\ge0$。则
$$
 \boxed{\quad
    2Q+ E\operatorname{Var}(S\mid n)
       \le 3\sum_{(x,y)\in\mathcal N}w_xw_y E S_x S_y
          +2\sum_{(x,y)\notin\mathcal N}w_xw_y L_{xy}^2.
       \quad}                                                      \tag{3}
$$
在 $\mathcal N$ 中只用 $Q_{xy}\le E S_xS_y$ 和 $s_x s_y\ge0$。因此不必对角线上支付 $L_{xx}^2$，也未把 (1) 中的协方差逐项当作非负。

## 小盒内的相遇质量

三维最近邻 XY，取 $\beta_\chi$ 的自由态，假设[非零全格距磁极限](../normalization.md)。记
$$
  a_r^2=\langle z_0\bar z_{r e_1}\rangle_0,\qquad
  b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle_0,\qquad
  Y(r)=r^3 b_r^2 .
$$
用[二荷指数和正则变化](../pole/harmonic.md)及[严格小于三半](../endpoint/coincidence.md)，即 $b_r$ 的指数为 $-D_2$，$2\Delta<D_2<3/2$。$Y$ 是与二荷盒和可比的单位。场取齐次 $h>0$，$M=M(h)$。取整数 $s$ 使 $M\le\epsilon_0 a_s$，常数同[整层中性矩](../amplitude/layer.md#分离二荷的固定阶上界)及[外场净荷](../pressure/net.md#结论)。前者在齐次场下允许三维位置，反射和辅助点均在三维中取。

在边长 $r\le s$ 的任意格盒 $F$ 中，对任意固定实数 $p\ge1$ 有
$$
      \boxed{\qquad
        \limsup_{\rm vol} E\left(\sum_{x\in F} S_x\right)^p
                                  \le C_p Y(r)^p .
             \qquad}                                             \tag{4}
$$
可用大自由盒或等边大环面穷竭，先固定 $s,h,F$。只对物理磁矩取极限，见[齐次正场的周期极限](frequency.md#扣除场端的电阻)。

取任意固定整数 $m$，在 $m$ 个互异点 $x_1,\ldots,x_m$ 上考察 $\prod_j S_{x_j}$ 的某项，每点选了不同两条开迹的各一个段。规定这些标记可同时按正负号赋值，要求在每条开迹上，按接合的次序看所选标记，符号交替。则在这个条件下的期望至多
$$
                 \sum_{\sigma\in\{\pm1\}^m}
                  \left\langle\prod_{j=1}^m z_{x_j}^{2\sigma_j}
                                                  \right\rangle_h^2.     \tag{5}
$$
这里对满足条件的全部段选择求和。固定符号时，在 $x_j$ 插入 $e^{4\mathrm i\sigma_j\delta_{x_j}}$，仍是两段的拆法。各段间的收缩在交替时是二，接场给一。只保留所选段全在开迹上的项，丢掉的项非负。物理两份期望相乘即右侧的一个平方。此为[两条指定开迹的交替](../../large-charge/jointgate.md#奇数个标记同时转向)在所有开迹上的使用。

下面说明从大量标记中以固定概率选到 (5) 所需的次序。固定配对及各段实际份额，在 $F$ 内按 $S_x$ 及其段分解归一，独立抽 $m$ 枚标记，总量为零时略去。对某个仅依赖 $m$ 的 $c_m>0$，以至少 $c_m$ 的概率能赋予交替符号，此处暂允许点重复，重合的段任意打破次序上的平手。

确实，先独立抽取 $P=P(m)$ 枚。每枚给出一对开迹，允许开迹对重复。总能从中选到下列三种情形之一。

* $m$ 对两两不交。
* $m$ 对共用同一条开迹，其余开迹互异。
* $m$ 对都是同一对，并且两条开迹上各自的次序相同或相反。

若无第一种，极大不交族的端点至多 $2m$ 条开迹，覆盖所有对，故有一条开迹出现至少 $P/(2m)$ 次。若无第二种，与它同对的其它开迹至多 $m-1$ 条。取 $P$ 足够大便有某对出现至少 $m^2$ 次，按两条开迹上的次序用单调子列引理得第三种。三种都能赋号，故在 $\binom Pm$ 个子集均匀取一个即可，取 $c_m=\binom Pm^{-1}$。若有平手可事先给每个样本独立排序号。后面只使用点都互异的部分。

将 $F$ 按各坐标分成 $L$ 份，$L$ 是稍后取定的大常数，先设 $r\ge2L$。若有两次抽到的点距离小于 $r/(2L)$ 的概率至少 $c_m/2$，则有一个子盒带有至少 $c'_m$ 比例的相遇质量。确实固定第一个点后，所问近邻只在有界多个子盒内，再对点对用并界。否则以至少 $c_m/2$ 的概率出现两两分离且能赋号的 $m$ 枚。取 $m>1$ 并用 (5)，分离点上每项物理磁矩在热力学极限中至多为 $C_{m,L} b_r^m$。中性情形用所引整层中性矩，非中性用所引净荷估计。故记 $A_m(r)$ 为边长 $r$ 的立方盒在 (4) 左端的上确界，有
$$
    A_m(r)\le C_m L^3 A_m(\lceil r/L\rceil)
                        +C_{m,L}Y(r)^m .
$$
子盒容许补齐。取 $D_2<\rho<3/2$，$m$ 足够大使 $m(3-2\rho)>3$。由 $Y(l)/Y(r)\lesssim(l/r)^{3-2\rho}$，可选 $L$ 使递推在 $Y(r)^m$ 单位的系数至多 $1/2$。较小半径用 $S_x\le1$，归纳再用 Hölder 即得 (4)。

## 只留远距离的平方和

取大环面，$w_x=1$，$V$ 是点数。在 (3) 中取 $|x-y|_\infty\le s$ 为近对，按边长与 $s$ 同阶的盒划分，每盒只配有界多个邻盒，用 (4) 和 Cauchy。于是
$$
       \boxed{\quad
          \limsup_{\rm vol}\frac{Q+E\operatorname{Var}(S\mid n)}V
          \lesssim s^3 b_s^4+\sum_{|x|_\infty>s} L_{0x}^2 .
              \quad}                                              \tag{6}
$$
右侧在齐次正场的无限格读取。确实给定两色绝对值，两套符号独立，第一色符号二点在 $[0,1]$，故 $0\le L_{xy}\le4K_h(x,y)$。固定 $h$ 下这有[一致的指数尾](../../lee/screen.md#正场统一衰减)，可用来过环面极限。

特别沿 $s\to\infty$，若 $U=\langle z_0^2\rangle_h\gtrsim b_s$、$s^3 hM\to0$，且
$$
             \frac{hM}{b_s^4}\sum_{|x|_\infty>s}L_{0x}^2\to0 ,
$$
则[同终点检验 (4)](contact.md#齐次场的检验)的中间项趋于零。实际尚需证明远距离估计和控制该检验中的协方差。特别地，若直接对所有距离用 $L_{xy}^2$，短距离会留下不趋零的项，不能代替 (6)。
