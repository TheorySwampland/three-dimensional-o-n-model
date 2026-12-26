# 冻结横向符号的几乎处处指数质量下界

研究推导，待复核。沿用[无序侧有限尺度](distance.md)的任意固定 $N\ge2$、任意给定有序点 $\beta$、零场选向纯态 $\nu$ 和横向记录 $a_i=|Y_i|$。$\gamma$ 只用于记录上重抽的 Ising 符号。取 $\Delta=\beta-\gamma>0$。

## 结论

任意给定 $\zeta>0$，有常数 $c_\zeta>0$，使 $\nu$ 几乎处处，所有 $0\le\gamma<\beta$ 同时满足
$$
 \boxed{\qquad
  \liminf_{R\to\infty}\frac{-\log m_R^+(\gamma,a)}{R}
                                      \ge c_\zeta\Delta^{2+\zeta}.
        \qquad}                                                       \tag{1}
$$
约定 $-\log0=+\infty$。因此对同一张表，到任一方向的二点都有同样的指数质量下界。还有如下有限尺度版本，对任意 $D>0$，若 $R\ge C_{\zeta,D}\Delta^{-2-\zeta}$，则
$$
          \nu\{m_R^+(\gamma,a)>
                    \exp(-c_{\zeta,D}\Delta^{2+\zeta}R)\}
                                            \le C_{\zeta,D}R^{-D}.
                                                                    \tag{2}
$$
固定 $\gamma$ 时允许 $Y$ 离开横向超平面一个至多 $c\Delta$ 的角度，常数 $c$ 充分小。上述指数是抽样后的衰减下界，(2) 的退火例外没有给出相同指数的上界。与[发散点的零质量](../resample/mass.md#平移不变态中的轴向距离)对照，在有序温度抽取横向绝对值时，冻结符号的零指数质量临界点恰为 $\beta$。

## 预留振幅

只须处理 $\beta/2\le\gamma<\beta$，更小的 $\gamma$ 用单调性。对 $s\in[0,1]$，令 $C_{B,s}(x,y)$ 为有限盒 $B$ 上的零场自由符号二点，耦合为
$\gamma(a_i+s)(a_j+s)$。它是一个逐点递增的连续函数。取 $c_0>0$ 充分小，若 $s\le c_0\Delta$，则
$$
              \nu C_{B,s}(x,y)\le
                \nu\langle\sigma_x\sigma_y\rangle^{\rm free}_{B,\gamma+\Delta/2,a}.
                                                                    \tag{3}
$$
确实按[任意 FK 测试的单点导数 (2)](sprinkle.md#对任意递增边测试的单点比较)，在 $a_i+s\le2$ 时仍有同样的单点比较。若 $a_i<1/2$，将该点移到 $a_i'\ge1/2$ 后平均，用原始自旋的有界条件密度比，可在振幅导数前乘 $a_i+s$ 而只损失固定常数。故
$$
             \partial_s \nu C_{B,s}(x,y)
                            \le C\gamma\,\partial_\gamma \nu C_{B,s}(x,y)
$$
在 $\gamma$ 的固定紧区间上一致成立，积分得 (3)。若轴有小偏角，先用[轴的余量](distance.md#磁化率和轴的余量)的同一单点比较转回横轴，在 (3) 中与 $s$ 的代价合计不超过 $\Delta/2$。以下对横轴应用[区域分离 (1)](record.md#结论)。有偏角时，关于事件概率还需一个轴的比较，见末节。

固定 $b=2+\zeta/3$，选 $0<\epsilon<1/2$ 使 $b(1/2-\epsilon)>1$。取
$$
                 r=\left\lceil C_* \Delta^{-b}\right\rceil .
$$
常数 $C_*$ 将充分大。由 (3) 和[有限盒自由二点的任意负幂界](distance.md#从自由二点控制任意冻结外符号)，当 $l\ge r$、$s\le c_0\Delta$ 时，
$$
             \nu\max_{y\in\partial_{\rm in}Q_l} C_{Q_l,s}(0,y)
                                       \le C_P l^{-P}               \tag{4}
$$
对每个 $P$ 成立。确实 $l^{-1/2+\epsilon}\le\Delta/2$，表面点数可吸收。

## 穿过一串方壳

对盒 $x+Q_l$ 和阈值 $m>0$ 定义坏事件
$$
 E_{l,s}(x,m)=
  \left\{\max_{y\in x+\partial_{\rm in}Q_l}
          C_{x+Q_l,s}(x,y)>e^{-ml}\right\}.
$$
它只读所示盒，随记录逐点递增。对任意 $D\subset B$，$x\in D$、$y$ 在 $D$ 外或内表面，自由二点满足
$$
       C_{B,s}(x,y)\le
          \sum_{z\in\partial_{\rm in}D}C_{D,s}(x,z)\,C_{B,s}(z,y).
                                                                    \tag{5}
$$
这里取完整内表面即可。一个证明是取 $B$ 上有 $x,y$ 源的流和 $D$ 上无源的流。第一流给出到 $y$ 的路，必先在 $D$ 内连到某个表面点 $z$。对这些 $z$ 作上界求和，对固定 $z$ 保留两流之和在 $D$ 内有 $x$ 到 $z$ 的路这一条件。沿该路交换两色副本，第一流的源变为 $z,y$，第二流变为 $x,z$。固定总副本表，路只由总表选定，逐边标号后交换保持求和权。丢去连通条件再除两份配分得到 (5)，重合的源按奇偶抵消。

在 $B=Q_L$ 中固定一个内表面终点 $y$，写
$$
          M_j=\max_{|x|_\infty=jl} C_{B,s}(x,y),\qquad
                           j=0,\ldots,k,\qquad k=\lfloor L/l\rfloor .
$$
在每个 $j<k$，(5) 先给 $M_j\le C L^2 M_{j+1}$，取 $D=Q_{(j+1)l}$ 即可。若该层每个 $x$ 都没有 $E_{l,s}(x,m)$，先在 $D=x+Q_l$ 作一次 (5)，所得各点都在 $Q_{(j+1)l}$，再对各点作刚才的外推，得
$$
                           M_j\le C L^4 e^{-ml} M_{j+1}.
$$
这一步允许局部路走回更内的壳。若有坏中心的壳至多七层，迭代并用 $M_k\le1$ 得
$$
        C_{B,s}(0,y)\le \exp\{-m(L-8l)+ C_1(L/l)\log L\}.
$$
所以令
$$
                 m'=(1-8l/L)m-C_1(\log L)/l,                       \tag{6}
$$
当 $E_{L,s}(0,m')$ 发生时至少有八个坏壳。取第一和最后一个的坏中心 $x,x'$，得到两个子盒的距离至少为 $5l$。这里不要求坏中心之间有一条预选的路。

## 尺度递推

取[区域分离 (1)](record.md#结论)对应于 $\epsilon$ 的 $\eta>0$。再取小的 $0<d<1/4$，满足
$$
                  (1+d)(1-\eta)<1,\qquad b(1+d)<2+\zeta .
$$
给定 $R\ge r$，从 $R$ 反复取整数部分 $\lfloor L^{1/(1+d)}\rfloor$，至再取一次将低于 $r$ 时停止。反序记为 $L_0,\ldots,L_J=R$，故
$$
       r\le L_0<(r+1)^{1+d},\qquad
          L_{j-1}^{1+d}\le L_j<(L_{j-1}+1)^{1+d}.
$$
从 $s_J=0$ 往下置 $s_{j-1}=s_j+L_j^{-1/2+\epsilon}$，则所有 $s_j\le c_0\Delta$，因为和至多 $C r^{-1/2+\epsilon}$，且 $C_*$ 可充分大。在最小尺度取 $m_0=K\log L_0/L_0$，向上按 (6) 取 $m_j$，其中 $l=L_{j-1}$，$L=L_j$。选择充分大的固定 $K$ 和 $C_*$，则
$$
                        m_j\ge m_0/2 .
$$
确实 $\sum l/L=O(r^{-d})$，而 $\sum(\log L)/l\le C\log L_0/L_0$，两个和均按 $j\ge1$，后一项先相对 $K$ 留足余量。

令 $p_j=\nu E_{L_j,s_j}(0,m_j)$。两个坏子盒相隔至少 $5l\ge L^{1-\eta}$，可用 (1) 的振幅平移。按两中心作并集，平移不变性给
$$
              p_j\le C L^6\left(p_{j-1}^2+C_P L^{-P}\right).         \tag{7}
$$
取 $D'$ 充分大使 $D'\ge D$、$2D'/(1+d)>D'+7$，再取 $P>D'+7$。由 (4) 和 Markov 不等式，$p_0\le L_0^{-D'}$，只须在 (4) 多用 $K+1$ 次幂。增大 $C_*$，(7) 归纳给出 $p_J\le R^{-D'}$。在其补集，按[正边界与自由二点](distance.md#从自由二点控制任意冻结外符号)有
$$
             m_R^+(\gamma,a)\le C R^2 e^{-m_0 R/2}
                              \le e^{-m_0 R/4}.
$$
最后一步因 $R\ge L_0$ 且 $K$ 足够大。由 $m_0\ge c\Delta^{b(1+d)}$ 即得 (2)。用 $D=2$ 和 Borel–Cantelli 得到 (1)，先在可数稠密的 $\gamma$ 上同时使用，再从上方逼近即可。

## 小偏角的处理

对偏角情形，直接在[整张表平移](record.md#对整张表平移)之前，把所读升事件从 $Y$ 换成真正的横轴 $Y'$。任意构形都有
$$
             |Y\cdot s_i|\le |Y'\cdot s_i|+|Y-Y'|.
$$
故只需对真正横轴从 $s_J=|Y-Y'|$ 开始递推。取偏角上界及 $C_*^{-1}$ 充分小，仍有 $s_0\le c_0\Delta$。用同一个逐点界控制所有允许偏角，亦可得到 (1) 的同时版本。
