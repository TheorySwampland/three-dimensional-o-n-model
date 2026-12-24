# 多桥中心标记的精确信号与高阶质量保留

**研究推导，待复核。** 有限零场铁磁单位球面图，固定整数 $N\ge3$。用 $z=s^1+\mathrm i s^2$ 和 $X=\sqrt2 s^1$。给非负窗 $f$，归一 $\langle X_f^2\rangle=1$。记
$$
    m_j=\frac{\langle X_f^{2j}\rangle}{(2j-1)!!},\qquad
    m_0=m_1=1,\qquad d=1-m_2,\qquad \theta=N/2 .
$$
在一张图上开 $j$ 条有编号的 $f\to f$ 普通桥，每条用 $X$ 的单位，只除一次原图真空配分，所得测度 $\Pi_j$ 的总质量是 $m_j$，因为各配对等权。$T_i^a$ 表第 $a$ 条在点 $i$ 的实际时间，编号从零开始。

## 有限图不等式

取任意非负点权 $v_i$，定义
$$
 \begin{aligned}
  h(t)&=t-\tfrac{\theta+2}2 t^2,\qquad
  S=\sum_i v_i h(T_i^0),\qquad C=\sum_i v_i T_i^0T_i^1,\\
  w_i&=\langle z_i\bar z_f\rangle,\qquad
  B_i=w_i-\tfrac12\langle z_i z_f\bar z_f^2\rangle,\qquad
  L=\sum_i v_i w_i^3 B_i,\qquad A=\int C\,d\Pi_2 .
 \end{aligned}
$$
则 $B_i\ge0$，$\sum_i f_i B_i=d$，$\int S\,d\Pi_1=0$。任意整数 $k\ge1$，
$$
 \boxed{\begin{aligned}
   \frac{m_{k+1}}{m_k}&\in[1-kd,1],\\
   \int S\,d\Pi_{k+1}&=k\int C\,d\Pi_{k+1},\\
   0\le m_{k-1}A-\int C\,d\Pi_{k+1}
                       &\le 4(k-1)m_{k-2} L .
 \end{aligned}}                                                     \tag{1}
$$
$k=1$ 时末行右端按零读。特别地，当 $kd\le1/2$ 时，
$$
           \frac1{m_{k+1}}\int S\,d\Pi_{k+1}
                          \ \ge\ k(A-8kL)_+ .                       \tag{2}
$$
这些式子允许 $k$ 随图增长。虽然 $m_{k+1}$ 本身可能很小，相邻阶的质量比与共同访问的一次矩仍有控制。

由[两点消去 (2)](../paint/contact.md#有限图结论)的单桥情形，
$$
          \int S^2\,d\Pi_1
                 \le C_N\sum_{i,j} v_i v_j w_i w_j G_{ij}^3,
                   \qquad G_{ij}=\langle z_i\bar z_j\rangle .       \tag{3}
$$
该文每条桥用 $s^1$ 计量，在此将质量乘二。函数 $h$ 有界且按 $\mathrm{Beta}(1,\theta)$ 中心化，除以固定常数即可引用。

## 同点的等式

在 $i$ 外配好线，判断哪些桥到访。若第零条桥到访且另有 $r$ 条桥到访，按[钉点时间律 (4)](../reconnect/pin.md#真实时间在钉点的分配)，这 $r+1$ 条桥的时间和余量服从 $\operatorname{Dirichlet}(1,\ldots,1,\theta)$。因此
$$
  \mathbb E[h(T_i^0)\mid\text{外线}]
     =\frac{r}{(\theta+r+1)(\theta+r+2)}
     =\mathbb E\left[T_i^0\sum_{a=1}^k T_i^a\ \middle|\ \text{外线}\right].
$$
第零条未到访时两端都是零。对 $i$ 求和，再用编号对称性，得到 (1) 的第二行及 $k=0$ 时的中心化。

## 同号导数的损失

下面用一个带两个变量的实稳定多项式 $F(x,s)$，系数非负，$F(0,0)=1$。写
$$
   P(s)=F(0,s),\quad Q_l(s)=\partial_x^l F(0,s),\quad
   a_l(s)=Q_l(s)/P(s),\quad p_j=j![s^j]P,\quad b=-a_1'(0).
$$
则 $b\ge0$，对 $l,j\ge1$，
$$
   \boxed{\quad
    0\le Q_l(0)p_j-j![s^j]Q_l
       \le j p_{j-1}(-a_l'(0))
       \le j l p_{j-1}a_1(0)^{l-1} b .
   \quad}                                                          \tag{4}
$$

先固定 $s=0$，按 $x$ 的负根写 $F(x,0)=\prod_\nu(1+\lambda_\nu x)$，$\lambda_\nu>0$。在 $\Im x>0$ 时，$\partial_s F(x,0)/F(x,0)$ 的虚部非正，因沿 $s$ 作对数导数，根都在闭下半平面。故该有理函数只有实的一阶极点，留数非负，多项式部分至多一次且斜率非正。它在 $x>0$ 非负，故斜率为零。按极点分解并扣去常数项，
$$
    \partial_s F(x,0)-P'(0)F(x,0)
              =-x\sum_\nu b_\nu\prod_{\mu\ne\nu}(1+\lambda_\mu x),
              \qquad b_\nu\ge0 .
$$
重根可任选一份分配留数。一次项给 $\sum b_\nu=b$，一般 $l$ 次项给 (4) 末个不等式，因 $(l-1)!$ 倍第 $l-1$ 个初等对称多项式至多为和的 $l-1$ 次幂。

若 $Q_l(0)>0$，则各 $Q_u(0)>0$，$0\le u\le l$。对 $\partial_x^u F$ 交换 $x,s$ 作相同的极点分解，$Q_{u+1}/Q_u$ 是非负常数加正留数的一阶分式之和。除去公共负根后，在相邻极点间有一根零点，最右极点右侧没有零点，在最左极点左侧至多一根。因而把 $P(s)$ 与 $Q_l(s)/Q_l(0)$ 的负根绝对值倒数分别降序记作 $\alpha_\nu,\beta_\nu$，短表补零，有 $\alpha_\nu\ge\beta_\nu$。逐个因子将 $1+s\alpha_\nu$ 换成 $1+s\beta_\nu$，乘积差逐系数至多为
$$
                 sP(s)\sum_\nu(\alpha_\nu-\beta_\nu)
                  =sP(s)\frac{-a_l'(0)}{Q_l(0)} .
$$
这给 (4) 其余部分。若 $Q_l(0)=0$，可先将 $s$ 换成 $s+\epsilon$ 再归一，最后送 $\epsilon\downarrow0$，恒零情形直接成立。所有比较只用固定阶系数，也适用于上述多项式的局部一致极限。

## 用于四个同点切口

取
$$
            F_i(x,s)=\left\langle
                  \exp(xz_i+s z_f+\bar z_f)\right\rangle .
$$
由[平面荷的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)，固定非负反号源后，同号源的生成式是 (4) 所需的极限，亦见[钉点后的同号源](../reconnect/pin.md#钉点后的同号源)。旋转和同窗配对给
$$
  P(s)=\sum_{j\ge0}m_j\frac{s^j}{j!},\qquad
     Q_l(s)=\sum_{j\ge0}
       \frac{\langle z_i^l z_f^j\bar z_f^{j+l}\rangle}{(j+l)!}
             \frac{s^j}{j!}.
$$
所以 $a_1(0)=w_i$，$b=B_i$。用 $f_i$ 求和 $Q_1$ 得 $P'$，故 $\sum f_i B_i=d$。

要得 (1) 首行，用 $P$ 自身的根即可。对有限乘积并把一次项归一到一，写 $P=\prod_\nu(1+s\alpha_\nu)$，$\sum\alpha_\nu=1$，$\sum\alpha_\nu^2=d$。$m_j$ 是按 $\alpha$ 抽取 $j$ 次没有重复的概率。给定无重复后，任一位置的边缘是 $\alpha_\nu$ 按其余 $j-1$ 次互异且避开 $\nu$ 的概率再加权。后者随 $\alpha_\nu$ 的排序反向，因为比较两枚只相差将其中一枚换为另一枚。故单个已抽位置的平均 $\alpha$ 至多为 $d$，下一抽撞上旧值的概率至多 $jd$。一般 $P$ 用归一的一次项逼近，再按固定 $j$ 取限。

对 $l=4$，有
$$
                j![s^j]Q_4=\int T_i^0 T_i^1\,d\Pi_{j+2} .
$$
确实在前两条分别按 $i$ 处实际时间切一次，得四条从 $i$ 到 $f$ 的路径，另有 $j$ 条从 $f$ 到 $f$。每条切后路径仍用裸路的单位，见[实际时间切口](../traceaxis/active.md#普通链的绝对时间)。让 $j+4$ 条路径各从正腿接到反腿，方向内积二恰对应 $X$ 的规范。各接法的时间质量相同，故除以 $(j+4)!$。切在同一停留内时仍积两段时间的单纯形，含零步情形。对 $l=4,j=k-1$ 用 (4) 即得 (1) 末行。

## 只需一条旧桥的似然二阶矩

回到三维最近邻的[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，先送偶周期盒的热力学极限。在 $R g_R$ 有正下界的尺度取固定非负光滑紧支窗，按方差一确定上面的 $f$，即窗值为 $R^{-5/2}$ 乘固定形状和两面有界的因子。取 $v$ 为窗形状严格正的内部闭盒的指示。在盒内有 $w_i\lesssim R^{-1/2}$，由红外点值界 $G_{ij}\lesssim (1+|i-j|)^{-1}$ 直接求和。因此
$$
        L\lesssim R d,\qquad
        \int S^2\,d\Pi_1\lesssim R^2\log(2R).                       \tag{5}
$$
第一式只用 $v_i w_i^3\lesssim R f_i$ 和 $B_i\ge0$。

若 $A\gtrsim R$，例如[同图接触](../paint/density.md#结论)的牛顿平台上 $R b_R$ 与 $\vartheta$ 均有正下界，取 $d\to0$，$k=\lfloor c/d\rfloor$，$c>0$ 为足够小的固定常数。设 $q$ 是第零条桥读完的剩余平方半径，$m_k(q)$ 仍按初始窗读余图实际实色的归一磁矩，不在余图重定方差。定义
$$
             W_k=\frac{m_k(q)}{m_{k+1}} .
$$
这是第零条桥在 $\Pi_{k+1}/m_{k+1}$ 下的边缘相对 $\Pi_1$ 的密度。由 (2)、(5) 和 Cauchy，
$$
          \boxed{\quad
              d^2\int (W_k-1)^2\,d\Pi_1
                              \gtrsim \frac1{\log(2R)} .
          \quad}                                                    \tag{6}
$$
各有限图结论中的 $k$ 在固定 $R$ 时确定，可用极限 $d$ 选取，在足够大的周期盒上一致应用，(6) 左边可取热力学下极限。特别地，若一族二进尺度 $R=2^j$ 上 $\sum 1/j=\infty$ 且满足前提，则 $W_k$ 在这族尺度上不能有一致二阶矩界，因[四阶累积量平方可和 (2)](../summable/four.md#结论)。$k=1$ 的同样推导给 $\int(m_1(q)-1)^2d\Pi_1\gtrsim 1/\log(2R)$。本页没有假设缩小半径后磁矩单调，亦未取得上述似然的二阶矩上界。
