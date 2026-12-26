# 真实前缀中二次谐波的整行平方和

研究推导，待复核。沿用[二值记录](binary.md)的 $R,w,T$ 和[真实场路](contact.md)的 $\mathbb E_{\rm path}$。下面所有有限差均指在当前表处把第 $l$ 个位置再施加一次 $T$，
$$
        \Delta_l F(w)=F(w)-F(w^{+l}).
$$
对一条真实路径 $\sigma=(x_0,\ldots,x_n)$，用上标 $q$ 表示已在 $x_0,\ldots,x_{q-1}$ 施加 $T$，尚未处理第 $q$ 次访问。故 $A_{x_q}^q=A_q^-$。表不对称，读响应时须区分被削弱处和测量处。

## 结论

三维齐次最近邻偶周期图，$N\ge3$，$0<h\le1$，逆温在正紧区间。则
$$
   \boxed{\quad
     \mathbb E_{\rm path}\sum_{q=0}^n\sum_l
       \left[(\Delta_l A_{x_q}^q)^2+
                 (m_{x_q}^q)^6(\Delta_l m_{x_q}^q)^2\right]
                \le C\frac{M^4}{hM}.
             \quad}                                                 \tag{1}
$$
右端在[同阶序列](shell.md#从热力学弱场取样)上是 $O(u^4)$。特别，按[实际径向响应](binary.md#原幂同阶时的必要分离)选择前缀末点 $i$，在这个带标记的概率下，
$$
      \sum_l\left[
         \left(\frac{\Delta_l A_i^\gamma}{A_i^\gamma}\right)^2+
         \left(\frac{\Delta_l m_i^\gamma}{m_i^\gamma}\right)^2
                       \right]\quad\text{紧}.                        \tag{2}
$$
和式包括过去已经走过的全部位置，未对重访次数加权。

对照之下，同一条路径在同一列图上有固定正概率满足
$$
      \boxed{\qquad
           \sum_{0\le q<p\le n}
               \frac{(\Delta_{x_q} A_{x_p}^q)^2}
                           {A_{x_p}^q A_{x_q}^q}
                        \ge c\log(1/u).
                  \qquad}                                          \tag{3}
$$
(1) 在第 $q$ 步以 $x_q$ 为测点，(3) 则以 $x_q$ 为削弱处。尚未把这一方向差异和 (3) 的分母一起控制住。

## 记录的条件分布随前缀一起改变

先固定位置 $i$、正交补次数 $L$ 和一条抵达 $i$ 的前缀 $\gamma$，在各点已有出发次数 $v_l$。用带帽的 $\widehat w$ 表示未读任何位时的先验，故 $\widehat w_l(a)=(1-a)^{k_l-1}$，忽略常数。对未读出的位有
$$
  T^{v_l}\left(\widehat w_l(a)\frac{1+e\delta a}{2}\right)=
        (T^{v_l}\widehat w_l)(a)
               \frac{1+e\delta\,(v_l+k_l a)/(v_l+k_l)}2 ,
               \qquad e=\pm1 .                                     \tag{4}
$$
这是[反复积分的显式式](contact.md#给定记录的场路)。在 $\mathbb E_R P_i^R$ 中，给定记录的原配分正被前缀的分母消去。因此固定 $i,L,\gamma$ 后，可以先用 $(\widehat w)^\gamma$ 抽取软圆周，再按 (4) 的右端给每点独立产生一个位，最后照常按独立时钟揭示。前缀的总权中，步列因子不含位，总配分取 $(\widehat w)^\gamma$。这说明时钟仍然相互独立且均匀，而读出后所得的真正条件先验仍为 $w^\gamma$。其中已经访问过的点，不能直接使用原来的记录均值 $\delta a_l$。

任取一个这样的后验，写
$$
       C_l(F)=\operatorname{Cov}_{w^\gamma}(Z,a_l),
                   \qquad F=\langle Z\rangle_{w^\gamma},
                 \qquad Z=z_i\ \text{或}\ z_i^2 .
$$
取实部不改这些量。由角平均的单调性和半径 FKG，$C_l(F)\ge0$。按[单点比值的导数](binary.md#单点比较)对 $a_l$ 使用独立副本公式，
$$
                      \Delta_l F\asymp C_l(F).                       \tag{5}
$$
这里单点 $k$ 已增为 $k_l+v_l$。比值导数中的一次倒数与归一化时的倒数相消。

## 同向的两份鞅

按时钟顺序读完各个位，在过程中记 $m=m_i^\gamma, A=A_i^\gamma$。两者都是鞅，且每一步的增量 $d m,d A$ 同号，因一位的更新量正比于相应的 $C_l$，比例因子相同。令 $\mathbb E_-$ 只平均该步。于是
$$
 \begin{aligned}
   \mathbb E_-\big[(m+d m)(A+d A)^2-m A^2\big]
       &\ge m\,\mathbb E_-(d A)^2,\\
   \mathbb E_-\big[(m+d m)^9-m^9\big]
       &\ge c m^7\mathbb E_-(d m)^2.
 \end{aligned}
$$
第一式把 $d m\big((A+d A)^2-A^2\big)$ 留成非负项，第二式用 $1+d m/m\ge0$ 及九次幂的凸余项。按 (4)，任一读数的条件增量二阶矩至少为
$$
         \delta^2\left(\frac{k_l}{k_l+v_l}\right)^2 C_l(F)^2.
$$
两个终值都至多为当时的 $D_i^\gamma$，由[角荷比较 (3)](binary.md#单点比较)。这个三次读数也是鞅。按[未削弱表的时钟平均](binary.md#未削弱表的平方和)只保留时钟在 $[1/4,3/4]$ 的步骤。在第 $l$ 个时钟恰为 $p$ 和先按概率 $p$ 预读所有点之间，仅相差是否预读本点。后者使 $C_l(F)$ 改变至多有界倍，$m$ 也一样，前者用单坐标协方差公式，后者用非负角均值。

令
$$
        F_{il}=m_i^\gamma C_l(A_i^\gamma)^2+
                    (m_i^\gamma)^7 C_l(m_i^\gamma)^2 .
$$
按原先权重平均 $L,\gamma$，用三次读数的[反向前缀和度数界 (4)–(5)](binary.md#真实的软前缀损失)，得到
$$
          \mathbb E_R P_i^R\left(
                    \sum_l\left(\frac{k_l}{k_l+v_l}\right)^2 F_{il}
                               \right)\le C M^4 .                   \tag{6}
$$

## 消去高重访的损失

固定 $R,i,l$。在带 $F_{il}$ 的前缀和中，按 $v_l=r$ 分组，记为 $b_r$。存在统一的 $r_0$，使
$$
                   r^2 b_r\le C b_{r-1}\qquad(r\ge r_0).            \tag{7}
$$
先说明协方差在局部改权下保留。固定整张表，仅在位置 $y$ 将已施加的 $T$ 少取一次。新单点先验相对旧先验的比有下界 $c(k_y+v_y)$，整张配分的比至多为 $C(k_y+v_y)$，均由单点比较。因此新 $a_y$ 边缘相对旧边缘的密度有统一的正下界。给定 $a_y$ 的其余条件分布未动，$m_i^\gamma$ 至少保持固定倍。把 $C_l$ 中的 $Z$ 先换成给定半径后的角均值。给定 $a_y$ 时的协方差非负，而两份条件均值随 $a_y$ 递增。全协方差公式的第一项至少保持固定倍，第二项用 $a_y$ 的两份独立副本也至少保持固定倍。此处 $l=y$ 仍适用。故减少一次 $T$ 后，$F_{il}$ 至少保持原值的固定倍。

在点 $l$ 有 $r$ 次出发时，至少 $c r^2$ 对出发走同一有向步 $l\to d$，用的是度数上界。删去选中的两步，反转它们之间的段，仍为同起终点的前缀，$v_l,v_d$ 各减少一，其余不动。原权相对新权至多为
$$
               \frac{C}{(k_l+v_l)(k_d+v_d)},
$$
由两次单点配分比和两份键强上界得到，$F_{il}$ 只付常数。给定新前缀和 $d$，复原只须在 $l,d$ 各选一次访问作为反转段的两个端点，选择数至多为 $C(1+v_l)(1+v_d)$。求和即得 (7)。这与[固定连接下的减去两份键](../disorder/ratio.md#两枚强制外腿)使用的方向相同。

由 (7) 把 (6) 中高于固定 $r_0$ 的组吸收到有界重访的组。$k_l\ge1/2$，故可去掉 (6) 中平方括号外的权。再按[实际访问式 (2)](contact.md#给定记录的场路)在访问处切开，用 (5)，就得到 (1)。在带标记概率上先按[二值记录的同阶限制 (6)](binary.md#原幂同阶时的必要分离)保留 $m_i^\gamma\asymp u,\ A_i^\gamma\asymp u^4,\ \kappa_i^\gamma\lesssim u^4$ 的部分。将 (1) 中相应和式乘 $\kappa_i^\gamma$ 并除以 $u^8$，均值有统一上界。余下概率任意小，得到 (2)。

## 线性望远镜

逐条路径对每个 $p$ 写 $i=x_p$。按顺序把 $A_i-A_i^p$ 展成各步下降量之和。由 $A_i^q\le A_i$，
$$
     \sqrt{A_i}\le\sqrt{A_i^p}+
                 \sum_{q<p}
                \frac{\Delta_{x_q} A_i^q}{\sqrt{A_i^q A_{x_q}^q}}
                                    \sqrt{A_{x_q}^q} .
$$
取向量二范数，第二项的算子范数用矩阵平方和的平方根上估。由[同一路上的分离 (4)](contact.md#同一路上的三种读数)，以固定正概率左侧的二范数平方至少是 $c\log(1/u)$ 而输入的二范数平方有界。这证明 (3)。事实上 (3) 的第一个分母因子可以直接换成未削弱的 $A_i$。
