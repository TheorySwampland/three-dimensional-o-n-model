# 四分量的真实平面可传递固定温差

研究推导，待复核。三维最近邻四分量，$P=(X,Y)$，$Q=(Z,W)$。置
$$
       M(\gamma,\kappa,0)
             =\partial_h^+ p(\gamma,\kappa,0),
$$
这里 $p$ 是实际指数 $\sum_e(\gamma P_i\cdot P_j+\kappa Q_i\cdot Q_j)+h\sum_i X_i$ 的每点体压强。最后一项参数零指无单点易轴，按[真实平面的升温问题](../enhancement/real.md)使用。只考虑固定正紧参数段，$\gamma\ge\kappa$。

## 结论

存在有限 $C$，对段中两点，$\gamma_1>\gamma_0$、$\kappa_1-\kappa_0\ge C(\gamma_1-\gamma_0)$，有
$$
 \boxed{\qquad
      M(\gamma_1,\kappa_1,0)
             \le e^{C(\gamma_1-\gamma_0)} M(\gamma_0,\kappa_0,0).
       \qquad}                                                     \tag{1}
$$
特别若 $0<q_*<\beta$ 且 $M(\beta,\beta-q_*,0)=0$，则对充分小的固定 $c>0$，
$$
            M(\beta+s,\beta,0)=0,\qquad
                  m_*(\beta+s)=0\qquad(0\le s\le c).
$$
最后一步由加大被动键时活动场响应不增。这里得到的是实际两张平面上的零磁化传递，不需要先识别各向同性有序态的周期修正。

## 先在零场积分

在边长 $L$ 的偶周期、体积 $V$ 上置
$$
                 g_L=V^{-1} E_0\left|\sum_i P_i\right|^2 .
$$
[真实活动键比较 (1)](step.md)对 $x,y$ 求和除以 $V$，再用[另一平面的支付 (2)](../enhancement/passive.md#不动活动平面的上尾比较)，有
$$
                      \partial_\gamma g_L
                        \le C_0(-\partial_\kappa g_L+g_L).
$$
确实给定半径表后两块独立，$T_{xy}$ 的条件读数递增，因而每条被动边 $ij$ 对其负响应至少为常数乘 $\operatorname{Cov}(T_{xy},a_i)$。取 $C>2C_0$，写 $\Delta=\gamma_1-\gamma_0$，$I=[\kappa_0+C_0\Delta,\kappa_1]$。沿 $\gamma$ 与 $\kappa$ 的斜率 $C_0$ 积分，再用被动方向单调性，
$$
        g_L(\gamma_1,\kappa)\le e^{C_0\Delta}g_L(\gamma_0,\kappa_0)
                                    \qquad(\kappa\in I).            \tag{2}
$$
整个线段上活动不弱于被动。

任意参数下
$$
             \limsup_L g_L/V\le M(\gamma,\kappa,0)^2 .              \tag{3}
$$
因为任一单位方向的平均投影超过 $M+\eta$ 的概率由固定小正场的压强割线指数控制。对圆周取有限方向网，再令 $\eta\downarrow0$ 即得。

## 另一方向只需在一小段被动键上平均

固定 $\gamma_1$。对每个有限格点立方体 $D$ 及其中任意 $i,j$，写 $\Delta_h E U=E_h U-E_0 U$。有
$$
      \lim_{h\downarrow0}\ \limsup_{L\to\infty}
                 \int_I \Delta_h E T_{ij}\,d\kappa=0 .               \tag{4}
$$
证明先对 $a_o$，$o\in D$。用与 (2) 相同的被动支付，给定半径后用场配分比作递增读数，得
$$
       0\le \Delta_h E a_o
           \le -C'\partial_\kappa[p_L(\gamma_1,\kappa,h)
                                      -p_L(\gamma_1,\kappa,0)] .
$$
其中有限每点压强差在 $[0,h]$，故积分至多 $C'h$。

对 $T_{ij}$，先令 $H=\exp(h\sum_{x\notin D}X_x)$，用无场测度乘 $H/E_0H$ 表示只在 $D$ 外加场。对任意整数 $k\ge2$ 有
$$
    0\le\frac{\operatorname{Cov}_0(H,T_{ij})}{E_0 H}
        \le C_D k^{C_D}
                   \frac{\operatorname{Cov}_0(H,a_o)}{E_0 H}
                       +C_D 2^{-k}.                                \tag{5}
$$
具体沿[局部中性替换](../enhancement/word.md#在同一棵树上处理角和号)，将接触 $D$ 的普通键在两副本合计次数不超过 $k$ 时作树上改路。$H$ 是 $D$ 外活动余弦词的非负级数，由实场的 Taylor 展开及余弦乘积公式。各个词在 $D$ 上无任何幂，故低次数部分的替换常数逐词一致。只对这一部分使用逐词相加，右侧保留完整的半径协方差。高次数部分先将接触 $D$ 的普通作用加倍，正展开给 $2^{-k}$。此时将 $H$ 整体留在真实积分中，$T_{ij}$ 有界，加倍只改动有限键，故未归一上界为 $C_D 2^{-k} Z^2 E_0 H$。这证明 (5)，没有用 $H$ 的上确界。

加回 $D$ 内的场对有界读数至多改动 $C_D h$（$0<h\le1$）。故 (5) 对 $\kappa$ 积分，先送 $h\downarrow0$ 再送 $k\to\infty$ 得 (4)。

## 用局部平方读出体磁化

取 $D$ 边长 $l$，$\bar P_D=|D|^{-1}\sum_{i\in D}P_i$。零场的两活动坐标各有[非零频率红外上界](../enhancement/shelf.md#无场的空间平均)，结论对两种普通键强不等的情形同样成立。于是
$$
                    E_0|\bar P_D|^2\le g_L/V+C/l
                               \qquad(L\ge 2l).
$$
具体地，频率 $0<|p|\le l^{-1}$ 对 $C/|p|^2$ 直接求和除以体积，更高频用上界 $C l^2$ 与块平均的 Parseval 和 $l^{-3}$。而对所有 $\kappa\in I$，
$$
     E_h|\bar P_D|^2\ge (E_h X_o)^2\ge
     \left[\frac{p_L(\gamma_1,\kappa_1,h)-p_L(\gamma_1,\kappa_1,0)}
                    h\right]^2
$$
由平移、被动方向单调性及场凸性。对 $I$ 平均，先送 $L\to\infty$，再送 $h\downarrow0$。由 (4)、(2)、(3)，得
$$
       M(\gamma_1,\kappa_1,0)^2
                \le e^{C_0\Delta} M(\gamma_0,\kappa_0,0)^2 + C/l .
$$
最后送 $l\to\infty$ 证得 (1)。这一步不要求在指定的被动参数处对压强或半径律另作唯一性假设。
