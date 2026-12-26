# 两条物理流共用一个汇点时的局部换色和外部连接

研究推导，待复核。三维最近邻零场 XY。这里把[温度导数的单位流](../../../ising-to-o-n/work/infrared/sharpness/flow.md)用于另一种有源图。远端为 $x,y$ 的两份独立物理流都通往同一个 $i$。向观察者提供**整张并图中每支箭头的方向**，只忘掉红蓝来源。在中间区域读部分颜色时，交换全部颜色的误差可由 $x-y$ 的热响应控制。没有指定其中某一条开迹充当连接。

## 结论

假设 $\beta_\chi<\beta_c$，在其中几乎每个 $\beta$，取
$$
          x=-R e_1,\qquad y=R e_1,\qquad i\in Q_{\lfloor R/8\rfloor}.
$$
$R$ 为充分大的整数。先在大自由盒内独立抽两份有向 Taylor 箭头，一份红色，散度 $x-i$，另一份蓝色，散度 $y-i$。每条无向底边的全部副本均匀编号后保留箭头方向。取自由穷竭极限。以 $\mathcal U$ 表示全体箭头的底边、编号与方向，$C_W$ 为键集 $W$ 上的颜色记录。到一个点的距离及 $Q_l$ 均用最大范数。

* 对每个 $\epsilon>0$，有 $c_\epsilon>0$，对任一预定的 $W\subset E(Q_{\lfloor R/2\rfloor})$，$|W|\le c_\epsilon\log R$，
$$
 \boxed{\qquad
      \mathbb E\,\big\|\mathcal L(C_W\mid\mathcal U)-
                     \mathcal L(-C_W\mid\mathcal U)\big\|_{\rm TV}
                   \le C_{\beta,\epsilon}R^{-3/4+\epsilon}.
        \qquad}                                                      \tag{1}
$$
这里两色以 $\pm1$ 编码。等价地，在看到整个无色有向并图以后，再在 $W$ 给出全部颜色，仍很难分辨红源在左还是在右。若改看一条键的逐支**条件均值**，还可以逐键相加，无须对共同窗口的大小付指数代价。

* 在并图中只按无向连通性考察路径。对任意 $1\le L\le R/4$，
$$
 \boxed{\qquad
      \Pr\{x,y\text{ 在 }(i+Q_L)^c\text{ 内不连通}\}
               \le C_\beta L^2 R^{-3/4}\log^C(2R).
       \qquad}                                                       \tag{2}
$$
在充分大的有限自由盒上也成立。$L\le R^\alpha$、$\alpha<3/8$ 时，以趋一概率有外部连接。若在中心半径 $L$ 的盒内均匀选汇点，在一组正下密度尺度上可以取任意 $\alpha<3/5$，见 (10)。并图中所有闭迹均保留。

## 交换一列的散度

取任意有限连通铁磁图，所有相关键的强度为正。记 $c(a)$ 为荷 $a$ 的 Fourier 矩，用点名代表单位荷。置
$$
       a=x-i,\qquad b=y-i,\qquad h=a-b,\qquad h'=a+b .
$$
在两份箭头的总表 $k$ 上，逐支给出两列方向 $\sigma,\tau$。$\tau$ 是实际箭头方向，$\sigma$ 在蓝色副本上把方向反过来。因而 $\partial\sigma=h$、$\partial\tau=h'$，颜色号是两方向之积。记 $N_d(k)$ 为有编号副本上散度为 $d$ 的定向数。两列的联合权在相容赋值上为
$$
      w(k)=(Z^2)^{-1}\prod_e(J_e/2)^{k_e}/k_e! ,
$$
还须除以 $c(a)c(b)$ 才是概率。给定 $k$ 后两列独立且各自均匀。以下恒等式来自[双角方向](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，
$$
   \sum_k w(k)N_h(k)^2=c(h),\qquad
   \sum_k w(k)N_{h'}(k)^2=c(h'),\qquad
   \sum_k w(k) N_h(k)N_{h'}(k)=c(a)c(b).
$$
用 $\mathbb E_h$ 表示两列均取 $h$ 时的平均，此时对应的物理流是 $h$ 和真空。用 $\mathbb E_{a,b}$ 表示本页两份流。对只读第一列及 $k$ 的函数 $f$，写 $m_f(k)$ 为散度 $h$ 的均匀定向下 $f$ 的均值。Cauchy 给
$$
   \mathbb E_{a,b}|m_f(k)|
       \le \sqrt{\Gamma\,\mathbb E_h m_f(k)^2},\qquad
          \Gamma=\frac{c(h)c(h')}{c(a)^2c(b)^2}.                    \tag{3}
$$
反号交换颜色时 $\tau$ 不动，$\sigma$ 整列反号。这一步对任意总表上的非负读数也适用。

## 一组键的全部颜色

取 $f$ 为第一列在 $W$ 中各底边的有向净数的实奇函数，$|f|\le1$。对有向箭头的净数 $n$ 记 $n_W$ 为其限制。则
$$
           \boxed{\quad
            \mathbb E_h m_f(k)^2\le
                   1-\frac{c_{\mathrm{del}\, W}(h)}{c(h)} .
                 \quad}                                             \tag{4}
$$
事实上两列均取 $h$ 时，若两份物理流的净数为 $n$ 和 $m$，则左边为
$$
                \mathbb E[f(n_W+m_W)f(n_W-m_W)] .
$$
在 $n_W,m_W$ 独立同取真空律时，由奇性与交换对称，期望为零。被积函数对 $n_W$ 整体反号不变。取 $h$ 源律和 $-h$ 源律的等权混合，在 $W$ 上给定各方向的指定次数时，以 $d$ 记其散度。去掉 $W$ 后，在未归一的权中，源律混合留下因子
$$
       \tfrac12[c_{\rm del}(h+d)+c_{\rm del}(h-d)]
                      \ge c_{\rm del}(h)c_{\rm del}(d),
$$
由 Ginibre 即得，真空只留下 $c_{\rm del}(d)$。所以归一后的混合律至少含有 $c_{\rm del}(h)/c(h)$ 倍真空律，余下总质量给 (4)。

对每个整数表 $s\in\mathbb Z^W$ 用
$$
                f_s(l)=\mathbf1_{l=s}-\mathbf1_{l=-s}.
$$
给定 $k$ 和 $\tau$ 时，第一列再给定净数后，各底边的方向在相应编号中均匀放置，反号也保持此规则。故条件颜色的总变差等于第一列净数和反号后净数的总变差。截断到 $\sum_{e\in W} k_e\le M$，由 (3)、(4) 相加，得到
$$
   \mathbb E_{a,b}\big\|\mathcal L(C_W\mid k,\tau)
                       -\mathcal L(-C_W\mid k,\tau)\big\|_{\rm TV}
     \le \Pr_{a,b}\big\{\textstyle\sum_W k_e>M\big\}
        +2^{|W|}\binom{M+|W|}{|W|}
              \sqrt{\Gamma(1-c_{\rm del}(h)/c(h))}.                \tag{5}
$$
这里用全体 $\ell^1$ 长度至多 $M$ 的整数表数的粗界。还有一个不截断的单边版本。写 $j_e(k)$ 为第一列在 $e$ 上的有向净数条件均值，则颜色号逐支的条件均值绝对值之和正是 $|j_e(k)|$，由 (3) 及[一键平方公式 (1)](../../../ising-to-o-n/work/infrared/sharpness/flow.md#问题与结果)有
$$
            \mathbb E_{a,b}|j_e(k)|\le
        \sqrt{\Gamma\,\mathbb E_{h'} k_e\,
                           J_e\partial_{J_e}\log c(h)}.             \tag{6}
$$
此处先在 $N_h N_{h'}$ 的和中作 Cauchy，将 $k_e^{1/2}$ 放在 $N_{h'}$ 一侧。按 $k_e=0$ 时取零的约定，另一侧平方正是 $\mathbb E_h[j_e(k)^2/k_e]$。由[任意背景的单边均值](../xy/coin.md#只在两个点不配对)，$\mathbb E_{h'} k_e$ 有一致常数上界。

## 中部的逐边费用

以下回到三维全格。按[全方向温度预算 (1)](../xy/direction.md#结论)，对几乎每个 $\beta$，
$$
      \sup_{e\subset Q_{\lfloor R/2\rfloor}}
                 \frac{\operatorname{Cov}(C_h,C_e)}{c(h)}
                    \le C_\beta R^{-3}\log^C(2R) .                  \tag{7}
$$
这里说明从有限区域的和到逐点所需的一步。将 $e$ 在其周围半径 $c R$ 的小盒内平移，$x,y$ 固定。用[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)，把一条键看作一个局部插入，协方差按平移变量有次数至多 $C\log R$、误差至多 $R^{-12}$ 的多项式逼近。再按[非负格点的插值 (3)](../xy/direction.md#在多项式小的量级上插值)用盒内的和乘 $C R^{-3}\log^6 R$ 控制中心值。该和至多 $C c(h)\log^C R$，且 $c(h)\gtrsim R^{-3/2}$，得到 (7)。

另一项费用由[普通四点配对](../../../ising-to-o-n/work/loop/overlap.md)和位置比较给出。记 $g(l)=G_\beta(le_1)$，则
$$
     c(h')\le 2c(a)c(b),\qquad
     c(a),c(b)\ge g(2R)=c(h),\qquad
             \Gamma\le 2/g(2R)\le C_\beta R^{3/2}.                 \tag{8}
$$
两个点到 $i$ 的一范数均不超过 $2R$。这里及 (7) 都用[开温带内的下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)。对固定 $R$，只要盒子充分大，(7)、(8) 增大常数后也对盒内相同的量成立。

令 $m=|W|$。沿 $W$ 中所有键同时从原强度降到零，由[配分平方乘导数的非负展开](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，有
$$
   1-c_{\rm del}(h)/c(h)\le
      e^{2\beta m}\sum_{e\in W}\beta\partial_{J_e}\log c(h)
                   \le C_\beta e^{2\beta m} m R^{-3}\log^C(2R).
$$
同时 $M=C_0\log R$ 取整，$C_0$ 固定足够大，$m\le \log R$ 时 (5) 中的尾概率至多 $R^{-10}$。确实在两份流中同时把这些键乘 $\exp(1)$，配分费至多 $e^{C_\beta m}$，原有源矩的倒数至多 $C_\beta R^3$。若 $m\le c_\epsilon\log R$，先固定 $C_0$ 再取 $c_\epsilon$ 足够小，(5) 中整数表的计数因子与 $e^{\beta m}$ 相乘至多 $R^{\epsilon/2}$。结合 (8) 即得 (1)。

## 不读颜色的外部路

在有限图上，$j(k)$ 是散度 $x-y$ 的单位流。若删去 $i+Q_L$ 后 $x,y$ 不通，在 $x$ 的外部分支求散度，所有有效出口都属于 $i+Q_L$ 的边界割 $\partial_E(i+Q_L)$，因而
$$
       1\le \sum_{e\in\partial_E(i+Q_L)} |j_e(k)| .
$$
由 (6)–(8) 逐边取期望，至多 $C L^2$ 项，得 (2) 的有限盒式。这里测试的分支允许依赖整张表。若只在预定割上选择几条确有非零流的边，(6) 也适用。

(1) 还有一个带方向的换色推论。把蓝色箭头反向，红色不动，恰为 $\sigma$。对 $W$ 外的有向路，在有限盒有
$$
     \Pr_{a,b}\{x\text{ 不能沿 }\sigma\text{ 在 }W^c
                                \text{ 通到 }y\}
                   \le C_{\beta,\epsilon}R^{-3/4+\epsilon}
                         \qquad(|W|\le c_\epsilon\log R).           \tag{9}
$$
事实上若给定 $k,\tau$ 后，颜色在 $W$ 上的取值也出现在反号律的支持中，就存在另一列 $\widetilde\sigma$，散度 $-h$，且在 $W$ 与原 $\sigma$ 相同。取 $(\sigma-\widetilde\sigma)/2$，得到沿原 $\sigma$ 的一份整数流，从 $x$ 到 $y$，不使用 $W$。支持不重叠的概率至多为总变差。反过来沿这样的路换色，确实实现了交换远端且不动 $W$。特别取 $W$ 为 $i+Q_L$ 的边界割，(9) 允许 $L=c'_\epsilon\sqrt{\log R}$。也能对触及 $i$ 的任意连通 $W$ 同时使用 (9)，只须再缩小 $c_\epsilon$，把 $R$ 的损失幂先取一半，再对至多 $6^{2m}$ 份大小 $m$ 的图取并。计数时可将各边复制两次，沿闭迹编码。

## 路在无穷远的情形

为把以上结论转到全格，先说明双真空在删去任何固定有限组边后，支撑图几乎必然至多有一个无穷无向分支。未删时用[只增边的计数](../interface/defect.md#至多一个无穷簇)。该证明只要求平移混合及强制打开有限组边后的绝对连续。这里两份自由流独立，任一有限箭头模式的概率是消去所读边的指数后带入规定方向所得的有界局部角矩乘常数，故混合由自由态的混合得到。每条指定边加正反箭头各一支即能强制开边，且推前律绝对连续，见[有限修改](../../../ising-to-o-n/work/infrared/sharpness/orbit.md#极限局部修改与电流)。因此同一计数适用。

再在各份真空上分别均匀入出配对。由[自由轨道有限性](../../../ising-to-o-n/work/infrared/sharpness/orbit.md#结果)，几乎处处全部轨道为有限有向圈。把经过待删边的所有圈一并删去，只改变有限多箭头，余图计数律仍对双真空绝对连续。具体地可枚举被减去的两份有限非负平衡表。对每一份固定减法，在原计数足够时，推前律由逐边阶乘比对原律绝对连续，这在有限图对其它任意柱事件成立，传入全格后再按可数种局部计数取并集即可。依赖配对选择减法也无碍，因为每种选择的分测度由原计数律支配。若只删指定边后曾有两个无穷分支，再多删这有限些圈只会留下至少两个无穷分支，矛盾。该证明同时说明删圈后的唯一可能的无穷分支内各点可沿有向路互达，每条余箭头仍在有限有向圈中。

对本页两份有源流，各加一份从汇点返回源点的固定有限路，所得分布对双真空绝对连续。事实上相对于无源的密度，只需读路径上的计数，取相应下降阶乘除以各支强度和原有源矩。由[有源有限修改](../../../ising-to-o-n/work/embedding/association/alpha-prefix.md#有向流的记号)也可直接得到。在反转蓝色的版本中同理。故可以先补路，再擦去所有触及补路支撑及待删边的有限圈。所得图是实际删边图的子图，只少有限支，而且至多有一个无穷分支，其中任意两点沿箭头互达。

于是当 (2) 的外部路不存在时，$x,y$ 至少一个在删边后的有限分支中。对 (9)，若从 $x$ 正向可达的集合与从 $y$ 逆向可达的集合都无穷，它们都能接到上述删圈子图的无穷分支。确实在有界度数的支撑图上可取一条无限自避路，删去的有限组边只能用有限次。这便给出从 $x$ 到 $y$ 的有向路。因此无路事件几乎必然都可以用一端的有限可达集作证。将有限证据限制到越来越大的固定盒内，就能把有限盒概率上界传入全格。

最后，(1) 左端是 $(\mathcal U,C_W)$ 的联合律与换色后联合律的总变差。先在 $\mathcal U$ 中只读有限窗，有限盒上界对较少信息仍成立，离散有限窗分布在穷竭时按总变差收敛。再用递增信息的鞅收敛即给全格的 (1)。

## 将汇点放在小盒内平均

固定 $0<\zeta<1/2$，取[重抽根闭迹所用的尺度 (4)](renewal.md#取尺度和根数)，其中 $\eta=\zeta$。在这些正下密度的二进尺度上，令 $1\le L\le R/8$。在 $Q_L$ 均匀独立选 $i$ 后按上述方式抽两份物理流，则
$$
     \boxed{\quad
     \Pr\{x,y\text{ 在 }Q_{2L}^c\text{ 内无无向路}\}
            \le C_{\beta,\zeta} L^2 R^{-3/2}
                     (R/L)^{3/4+\zeta/2}\log^C(2R).
         \quad}                                                       \tag{10}
$$
因此任取 $\alpha<3/5$，再固定足够小的 $\zeta$，在 $L\le R^\alpha$ 时有趋一的连接概率。所得到的路也避开 $i+Q_L$。

确实在充分大的有限自由盒内，$k$ 的混合律相对两列都取 $h$ 的律有密度
$$
         Z(k)=\frac1{|Q_L|}\sum_{i\in Q_L}\frac{r_i(k)}{\mathbb E_h r_i},
          \qquad r_i(k)=\frac{N_{x+y-2i}(k)}{N_h(k)} .
$$
凡分子非零，$x,y$ 是唯一的两处奇度，必在同一分支，故分母也非零。由[单点和两点访问 (4)](../../../ising-to-o-n/work/infrared/sharpness/flow.md#通行点及其矩)及所选尺度的普通比较，
$$
       \mathbb E_h r_i\asymp g(R),\qquad
       \mathbb E_h r_i r_j\le C_\beta g(R)G_\beta(i-j).
$$
又 $g(l)\le C(R/l)^{3/2+\zeta}g(R)$，所以
$$
       \mathbb E_h Z^2\le C_\beta (R/L)^{3/2+\zeta}.
$$
对 $Q_{2L}$ 的边界割上每条边，用 Cauchy 估计 $\mathbb E_h Z|j_e|$。由 $\mathbb E_h j_e^2/k_e=\beta\partial_{J_e}\log c(h)$，只在 $k_e\le C_0\log R$ 上用 (7) 即可，余下按 (5) 同样的单边指数尾估计直接在混合律上舍去。对 $O(L^2)$ 条边相加，得到 (10)。送到全格用上一节的同一论证。

(2)、(10) 的幂次半径还没有用于 (9) 的有向路。这些路也不必属于两条预先抽好的开迹，不能把 (2) 直接解释成两条普通开迹在大半径外相交。
