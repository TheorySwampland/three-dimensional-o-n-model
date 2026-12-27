# 任意改权下高阶球谐报告的逐点熵预算，六阶开始线性可和

**研究推导，待复核。** 取[双副本估计](overlaprank.md#三阶到五阶的起始幂)、[再添一份独立读数](../doubling/power.md#再添一份独立读数)、[高阶反号](uppermode.md#高阶反号)和[逐色热浴](single.md#先平滑每一个单点)。三维最近邻，$N\ge4$，$m_*(\beta)=0$。从本机先前已得的易平面强幂出发，改进[弱轴势的无向密度](axisdensity.md)，也允许读奇阶部分。

## 指数

取 $b<62/321$ 充分接近端点，$e=5b/2-3b^2$，取 $0<f<7/142$ 充分接近上端。给整数 $d$ 选如下 $a_d$。
$$
 \begin{array}{c|ccccc}
      d&2&3&4&5&\ge6\\ \hline
      a_d& b & b+f & e & e+f & 1/2
 \end{array}
$$
先设 $2\le d<N$。若每个单点报告 $Y_i$ 都满足有界中心化测试的条件均值只有至少 $d$ 次球谐，令 $D_i=D(\nu_{Y_i}\Vert\mu_{Y_i})$，则对任意输入改权 $\nu$，
$$
 \boxed{\qquad
       \sum_{i\in\mathbb Z^3}\min\{D_i^{1/(2a_d)},D_i\}
                                            \le C D(\nu\Vert\mu).
       \qquad}                                                      \tag{1}
$$
只比较各处边缘，报告核间的联合随机性无关。$d=2$ 时适用于无向轴、平面长度。$N\ge7$ 时可取 $d=6$，即全格各报告的相对熵**之和**至多为整体相对熵的固定倍。这一项没有幂损失。$d\ge N$ 的任意报告先用 $d=N-1$ 的结论，还可用下文的光滑测试上界。

## 实色单项式的压强

令 $z=X+\mathrm i W$，以 $F_k=\operatorname{Re}z^k$。对 $k=2,3,4$，其齐次增压上界的指数为 $1/(1-a_k)$，取[三到五阶的起始幂](overlaprank.md#三阶到五阶的起始幂)的证明，把单轴幂换成[原磁化幂](../anisotropy/combine.md)给出的 $f$ 即可。对 $k=5$，在[整倍复制](../centerstep/repeat.md#有限图的标签)中将同一标签读到五次的矩 $c_5$ 分为 $c_5^{4/5}$ 和 $c_5^{1/5}$，付标签数的指数后上界为 $c_4 c_1$。给 $F_4$ 和单轴分量的独立副本应用[添一份 (5)](../doubling/power.md#再添一份独立读数)，得 $a_5=e+f$。六阶以上用[二次增压](../centerlift/six.md#体增压)。

特别当 $d\le N$，实色单项式 $P(s)=\prod_{\alpha=1}^d s^\alpha$ 是 $d$ 次球谐，按不可约性可写为有限个旋转后 $F_d$ 的固定线性组合。由[逐点棋盘](../centerstep/repeat.md#三维中两个独立副本)及 Hölder，任意有限实表 $u_i$ 有
$$
                  \log\mu e^{\sum_i u_i P(s_i)}
                            \le C\sum_i |u_i|^{1/(1-a_d)} .          \tag{2}
$$
也说明任意单点光滑测试的情形。对 $k\ge6$ 本身，$c_k\le c_k^{6/k}\le [(k+1)\binom k6]^m c_6$，$m$ 为标签数，故 $F_k$ 的二次增压常数至多为 $C k^{14}$。任意归一 $k$ 次实球谐是旋转后 $F_k$ 的加权平均，权的总变差至多是 $k$ 的固定幂。确实相应的球谐空间上
$$
    \int (O F_k)\otimes(O F_k)\,dO
                         =\|F_k\|_2^2 I/\dim\mathcal H_k ,
$$
维数为多项式量级，且 $\|F_k\|_2^2=\sigma|z|^{2k}/2$ 也只按负幂趋零，因 $|z|^2$ 是 Beta 变量。于是对任意 $d$，存在 $m=m(N)$，使单点函数 $h_i=P_{\ge d}h_i$ 有
$$
              \log\mu e^{\sum_i h_i(s_i)}
                      \le C\sum_i\|h_i\|_{H^m}^{1/(1-a_d)} .
$$
逐点展开球谐，用足够高阶 Sobolev 范数支付全部系数的上述多项式加权绝对和，再先对单点用 Jensen、后对位置用棋盘即可。将高次谐波的指数降低时，大参数另用有界性。

## 重抽后的密度

回到 $d<N$。取 $\|h_i\|_2\le1$，$h_i=P_{\ge d}h_i$。令 $L_i=\mu[h_i(s_i)\mid s_{\ne i}]$。则
$$
               \log\mu e^{\sum_i u_i L_i}
                                \le C\sum_i |u_i|^{1/(1-a_d)} .      \tag{3}
$$
按[高阶反号](uppermode.md#高阶反号)，各点同时取共同 Haar 方向，把 $h_i$ 写成对前 $d$ 根轴分别为奇的读数的平均，二阶范数只损失固定倍数。对指数先用 Jensen 固定这一套方向。此时每个奇数阶联合矩为零，偶数阶按该文 (3) 由 $\prod P(s_i)$ 的相应矩乘固定常数的次数幂上估，允许重复。因此按级数以 $C|u_i|$ 代入 (2) 即得。

记 $p_i$ 为 $\nu$ 抽表后只把第 $i$ 个位置按原条件核重采的密度，相对单球面。用 $h_i$ 为 $P_{\ge d}p_i$ 归一后的读数，$\nu L_i=\|P_{\ge d}p_i\|_2$。在 (3) 用有限表作熵对偶，得
$$
                         \sum_i\|P_{\ge d}p_i\|_2^{1/a_d}
                                                  \le C D(\nu\Vert\mu).
                                                                    \tag{4}
$$
该式和[小概率事件的二次预算](uppermode.md#结论)可取较优者，不要求密度比有上界。

令 $\gamma_i=\mu_{Y_i}$，$\bar p_i$ 为从 $p_i$ 报告后的密度，相对 $\gamma_i$。由假设和条件 Jensen，
$\|\bar p_i-1\|_{L^2(\gamma_i)}\le\|P_{\ge d}p_i\|_2$。记 $E_i=D(\nu_{Y_i}\Vert\bar p_i\gamma_i)$，则
$$
     \sum_i E_i\le2D(\nu\Vert\mu),\qquad
             D_i\le2E_i+\|\bar p_i-1\|_2^2 .
$$
首式由两种点色分别重采时的条件熵及数据处理，次式用熵变分。$\|p_i\|_\infty$ 有统一上界。$E_i\le1$ 时把次式取 $1/(2a_d)$ 次幂，$E_i>1$ 时用原式，合计用 (4) 即证。
