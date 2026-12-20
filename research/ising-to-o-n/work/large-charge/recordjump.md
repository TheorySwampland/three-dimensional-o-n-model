# 跨过普通二点增长停滞的区间

三维最近邻零场铁磁 XY，取磁化率阈值 $\beta_\chi$ 的全空间自由态。记 $z_x=e^{\mathrm i\theta_x}$，
$$
 G_{xy}=\langle z_x\bar z_y\rangle,\qquad
 K_{xy}=\langle z_x^2\bar z_y^2\rangle,\qquad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle .
$$
距离为最大范数，$Q_R=[-R,R]^3\cap\mathbb Z^3$。记 $g(R),k(R)$ 为 $G,K$ 在 $0,Re_1$ 间的值，$X_R=\sum_{x\in Q_R}G_{0x}$，$a_R=X_R/R^3$。定义二进量
$$
 A_i=2^{-3i/2}X_{2^i},\qquad w_i=2^{3i} k(2^i),\qquad i\ge0 .
$$

## 结论

记 $Y_R=\sum_{x\in Q_R} K_{0x}$。如果规范方差下各磁场子列极限的四点都满足 Wick 分解，则对每个固定 $\sigma>0$，
$$
 \boxed{\qquad
 X_R\ge R^{3/2+\sigma}
 \quad\Longrightarrow\quad
 \frac{Y_R}{\log R}\longrightarrow\infty
 \quad\text{沿所有满足左式且趋于无穷的半径} .\qquad}                  \tag{1}
$$
特别，若仅有 $Y_R=O(\log R)$，则高斯假设迫使
$$
 \boxed{\qquad X_R=R^{3/2+o(1)},\qquad
 g(R)=R^{-3/2+o(1)},\qquad k(R)=R^{-3+o(1)} .\qquad}                \tag{2}
$$

因此，$Y_R\le C\log(2R)$ 与 $X_R\ge R^{3/2+\sigma}$ 在同一无穷列上成立就能推出非高斯重构子列。允许 $X$ 有任意长的停滞区间，$k$ 也无须在两个半径间有下降速度的下限或上限。与[三标记 (1)](threemark.md)相比，普通平方泡图有正幂增长的尺度上，高斯假设把荷二和的对数下界提高到严格超过任意固定倍对数。与[远端传递](outerleg.md)相比，(2) 去掉了普通二点和的统一下增长假设，改用荷二和的上界。

证明分两类步长。短步靠高斯四点，长步则在相邻两个普通二点纪录之间合并两根起点已分离的普通开迹。对数损失按它们的重叠计。[平滑荷比](chargeratio.md)使整段内的代价按离开第一个纪录的距离几何递减。即使壳质量高度集中在纪录附近，也可以先用高斯四点移动起点，再合并开迹，使对数损失只占任意小比例。

## 纪录和壳质量

固定 $\eta=1/4$，置
$$
 \widehat A_i=\max_{0\le l\le i} 2^{-\eta(i-l)} A_l,\qquad
 V_i=\max_{0\le l\le i} 2^{-\eta(i-l)}\sqrt{w_l},\qquad
 W_i=\sum_{l\ge0}2^{-\eta|i-l|/2} V_l^2 .
$$
称 $A_i=\widehat A_i$ 时 $i$ 为纪录。此时 $r=2^i$ 满足
$X_l/X_r\le C(l/r)^{3/2-\eta}$ 对全部整数 $1\le l\le r$ 成立，先对二进半径使用纪录定义，再向上取整。由[单尺度位置比较 (3)](localcost.md)中普通腿的证明，对固定 $0<c<C_1<\infty$，
$$
 G_{uv}\asymp_{c,C_1} a_r\qquad(cr\le |u-v|\le C_1 r).            \tag{3}
$$
临界[滑动红外估计](../infrared/scale.md)还给 $a_d\le C(r/d)a_r$ 对 $d\ge r$ 成立，$a_l$ 在固定倍率可比。以下无下标的常数只依赖模型和固定参数，与纪录间距无关。

取[平滑荷比 (1)](chargeratio.md)的二进形式，$\alpha=3/2+\eta$。若 $i<j$ 是相邻纪录，则
$$
 V_l\le C V_i 2^{-\eta(l-i)}\qquad(i\le l<j).                        \tag{4}
$$
确实 $V_l/\widehat A_l\le C V_i/A_i$，区间内 $\widehat A_l=2^{-\eta(l-i)}A_i$。这一步没有使用高斯性。

由[荷二增长判据](chargecriterion.md)，高斯假设给 $Y_R=R^{o(1)}$，故对每个 $\epsilon>0$ 有 $w_i\le C_\epsilon 2^{\epsilon i}$。因此 $W_i$ 有限。对每个固定 $0<\delta<1$，
$$
 \sum_{i\le(1-\delta)N} W_i\le C Y_{2^N}+o_\delta(1)
 \qquad(N\to\infty).                                                \tag{5}
$$
将 $V^2$ 的最大值放大为和，两次几何卷积的核至多为 $C2^{-\eta|i-l|/2}$，这里 $V^2$ 中的衰减率是 $2\eta$。对 $l>N$ 取 $\epsilon<\eta\delta/4$ 处理尾部即可。其余用 $\sum_{l\le N}w_l\le C Y_{2^N}$，这是将一范数二进壳上的 $K$ 用外轴值从下估计。

## 两根分离开迹

固定末纪录 $n$，$D=2^n$，$98D\le |y|\le102D$。取两个相邻纪录 $i<j\le n$，取固定整数 $T\ge1$，要求 $j-i\ge 32T$。记 $r=2^{i+T}$，$s=2^j$，
$$
 S_r=\{u:r\le |u|<5r/4\},\qquad
 D^y_{uv}=\frac{\langle z_0z_u\bar z_y\bar z_v\rangle}{G_{0y}} .
$$
对任意 $u\in S_r,v\in S_s$，有与 $T$ 无关的 $c,C,\kappa>0$ 使
$$
                 D^y_{uv}\ge c\,a_s e^{-C 2^{-\kappa T} (W_i+W_j)} .       \tag{6}
$$

用[两条普通开迹 (5)、(6)](twotrail.md)，保留终点指派 $0\to y,\ u\to v$。这两条独立开迹合并为同一份流时，若它们在 $x$ 的接合次数为 $h_x,h'_x$，则相对权至少为 $2^{-\sum_x h_x h'_x}$。对归一化独立开迹用 Jensen 不等式，且每条的平均接合次数至多为相应一访概率的常数倍，得到
$$
 D^y_{uv}\ge G_{uv}
     \exp\left(-C\sum_{x\in\mathbb Z^3}p_{0y}(x)p_{uv}(x)\right),
 \qquad p_{ab}(x)=H_{ab}(x)/G_{ab}.                                  \tag{7}
$$
有限图上先以该图二点归一。固定 $D,y,u,v$ 后，两个分子由 Ginibre 单调性放大到全空间，再将分母取自由穷竭极限即可。没有要求路径本身收敛。

对 $a,b$ 为两对端点之一，令 $L=D$ 或 $s$ 分别对应两对，$d=\max(1,\min(|x-a|,|x-b|))$，$m=\lfloor\log_2 d\rfloor$。由[近腿估计 (1)](nearleg.md)和 (3) 得
$$
 p_{ab}(x)\le C\,2^{-3m/2}V_m\min(1,L/2^m).
$$
确实远腿长度至少为 $cL$ 且至少为 $d$（取整到一），其二点平均除以 $G_{ab}$ 可用滑动红外界控制。按离 $x$ 最近的两个端点分组，设它们分别为 $a\in\{0,y\}$、$b\in\{u,v\}$，相应壳指标分别为 $l,m$。交集体积至多 $C2^{3\min(l,m)}$，而 $|a-b|\ge c r$，所以 $\max(l,m)\ge i+T-C_0$。于是 (7) 的和至多为
$$
 C\sum_{\max(l,m)\ge i+T-C_0}
   2^{-3|l-m|/2} V_l V_m \min(1,2^{j-m})
 \le C\sum_{l\ge0}2^{-\eta[(i+T-l)_++(l-j)_+]} V_l^2 .                \tag{8}
$$
这里 $x_+=\max(x,0)$。末步用 $2V_lV_m\le V_l^2+V_m^2$，对两个指标中任一个 $h$ 都有
$(i+T-h)_++(h-j)_+\le C_0+2|l-m|+(m-j)_+$，余下的几何核可和。

在 (8) 中对 $l<i$ 直接付 $C2^{-\eta T}W_i$。对 $i\le l<j$ 用 (4)，给出
$$
 C V_i^2\sum_{h\ge0}2^{-2\eta h-\eta(T-h)_+}\le C2^{-\eta T}W_i .
$$
对 $j\le l\le j+T$，由 $k$ 不增有 $V_{h+1}\le 2^{3/2} V_h$，从 (4) 中的 $j-1$ 项得到
$$
 V_l^2\le C2^{3(T+1)-2\eta(j-1-i)}V_i^2 .
$$
因 $j-i\ge32T$，这段之和至多 $C2^{-\eta T} W_i$。对 $l>j+T$ 直接付 $2^{-\eta T/2}W_j$。又 $G_{uv}\asymp a_s$，故得 (6)，其中 $\kappa=\eta/2$。这里没有用 $r=2^{i+T}$ 处的普通二点比较，因此小系数没有被随 $T$ 增长的常数抵消。

## 两种步长都用同一背景二访

令 $\mathcal Y=\{y:98D\le |y|\le102D\}$，$B_D=\sqrt{k(\lfloor D/8\rfloor)}/a_D$。按[远端传递](outerleg.md)置
$$
 h_y(u)=D^y_{0u}/G_{0u},\qquad
 p_r=\max\{p:\#\{u\in S_r:\min_{y\in\mathcal Y}h_y(u)\ge p\}
                       \ge |S_r|/2\}.
$$
这里 $p_r$ 随末纪录改变。由[同号三角式 (3)](collisionlimit.md)、[逐腿反射 (1)](pointmirror.md)和末纪录的 (3)，
$$
 h_y(u)\ge\frac{K_{0u}}{2G_{0u}^2},\qquad
 |h_y(u)-h_{y'}(u)|\le C B_D,\qquad p_D\le C B_D .                  \tag{9}
$$
第一式在每个固定 $r$ 给与末纪录无关的正常数下界。

取任意固定整数 $M\ge32T$。若纪录 $i<j$ 满足 $j-i\le M$，则当 $i$ 足够大后有
$$
                        p_{2^j}\ge c p_{2^i}-C B_D .                \tag{10}
$$
常数与 $M$ 无关，门槛允许依赖 $M$。若 $i,j$ 相邻且 $j-i>M$，则当 $i$ 足够大后有
$$
 p_{2^j}\ge c_T e^{-C 2^{-\kappa T}(W_i+W_j)}p_{2^i}-C B_D .        \tag{11}
$$
常数 $c_T>0$ 可以依赖 $T$，指数中的 $C$ 与 $T$ 无关。

先证明 (10)，取 $r=2^i$，$s=2^j$，$y_0=100D e_1$。由[一个远端的相对 Wick 误差 (5)](outerleg.md)，
$$
 \sum_{x,u',v'\in Q_{4s}}
  \left(G_{x,y_0}G_{u'v'}+G_{xv'}G_{u',y_0}
               -\langle z_x z_{u'}\bar z_{y_0}\bar z_{v'}\rangle\right)
            =o(s^9 a_D a_s).
$$
该式只用 (3) 在 $D,s$ 两个半径的比较。具体地，在 $Q_{4s}$ 上用支撑于 $Q_{5s}$ 的非负光滑窗覆盖，以方差一归一后窗权下界为 $c s^{-3}a_s^{-1/2}$，它与远端的二点至多 $Ca_D a_s^{-1/2}$。按[同号插入 (1)](uniformtilt.md)，加权亏损至多为后者乘以 $2\sqrt d$，其中 $d$ 为窗四阶亏损。该亏损由[临界磁场矩紧性](../os/field.md)和高斯假设趋零，逐项非负即得上式。取 $x\in Q_s,u'=x+u,v'=x+v$，其中 $u\in S_r,v\in S_s$。因 $s/r\le2^M$，这些三元组占固定正比例，丢弃 $o_M(1)$ 比例后平移便有 $D^{y_0-x}_{uv}\ge c a_s$。故可固定一个 $x$，使至少半数 $v$ 各有至少四分之三的 $u$ 合格。这里 $c$ 与 $M$ 无关，两个壳即使半径只差两倍也相距至少 $3s/8$。

以下先对 $r<s\le D$ 作一次统一的计算。设 $G\asymp_{C_1} a_r$ 于 $S_r$，$G\asymp a_s$ 于 $S_s$，$G_{uv}\le C a_s$ 对两个壳间点对成立。固定 $y$。对至少半数 $v\in S_s$，设有至少四分之三的 $u\in S_r$ 使 $D^y_{uv}\ge d a_s$，$0<d\le1$。对每个这样的 $v$，取合格的 $u$ 与定义 $p_r$ 的好点集的交集 $S$，有 $|S|\ge c r^3$。简写 $D'=D^y$。由[窗口二访 (3)](../switch/window.md)取 $\omega_u=\mathbf1_S(u)/D'_{0u}$ 得
$$
  c d^2 r^6 a_s^2
   \le \left(\sum_{u\in S}D'_{uv}\right)^2
   \le 4D'_{0v}\sum_{u,w\in S} \frac{D'_{uw}D'_{wv}}{D'_{0w}}
   \le C(C_1) D'_{0v}\frac{r^6 a_s}{p_r}.
$$
末步用 $D'_{0w}\ge c(C_1) p_r a_r$，复 Wick 上界给 $D'_{wv}\le C a_s$ 及
$\sum_{u\in S}D'_{uw}\le X_{4r}+Cr^3 a_r\le Cr^3a_r$。于是 $h_y(v)\ge c(C_1)d^2 p_r$。在 (10) 中 $C_1$ 为固定常数，用 (9) 换回所有远端即得结论。

对 (11) 先把 $2^i$ 推到 $2^{i+T}$。虽然后者未必是纪录，但由 (3) 对任意固定倍率成立，在这个新尺度的同样比较仍可用依赖 $T$ 的常数。因此 (10) 的证明给 $p_{2^{i+T}}\ge c_T p_{2^i}-C B_D$。再对 $r=2^{i+T},s=2^j$ 直接用 (6)，此时所有 $u,v$ 对任一 $y\in\mathcal Y$ 都合格，$C_1$ 可依赖 $T$。代入统一计算，得到 (11)，且可取加性项的系数与 $T$ 无关，因为每次下界的乘法系数均可减小到至多一。

## 控制全部跳跃

若 (1) 不成立，则存在固定 $\sigma>0$、$C_0<\infty$ 和一列 $N\to\infty$，使
$A_N\ge 2^{\sigma N}$ 且 $Y_{2^N}\le C_0 N$。此处先把原半径向上取整到二进半径，用 $X_R$ 不减、$Y_{2R}\le C Y_R$，必要时减小 $\sigma$。后一个倍增界直接由位置比较和轴值不增得到。取固定 $0<\delta<\min(1/2,\sigma)$。由滑动红外界，
$$
 A_{\lfloor(1-\delta)N\rfloor}\ge c\,2^{(\sigma-\delta/2)N}.
$$
故取该指标以前（含该指标）实现 $\widehat A$ 的纪录 $n$，则 $n\to\infty$，$n\le(1-\delta)N$ 且 $A_n\ge c\,2^{\sigma N/2}$。

固定 $T$，再固定 $M\ge32T$，从超过 (10)、(11) 门槛的某个固定纪录开始，一直走到末纪录 $n$。每次从当前指标向前至多 $M$ 步内取最远的纪录，若没有则跳至下一个纪录。前者用 (10)，后者用 (11)。任意连续两次前进的总步长大于 $M$，故使用不等式的次数不超过 $2n/M+2$。

各步中固定的乘法系数均可取在 $(0,1/2]$。迭代 (10)、(11)，加性误差的和由几何级数控制，每个指标作为跳跃首尾至多出现两次。用 (9) 的首尾界后得到
$$
 C B_D\ge c(T,M)\exp\left(-C(T)n/M-C 2^{-\kappa T}
                    \sum_{i\le n}W_i\right).                         \tag{12}
$$
其中 $c(T,M)>0$ 吸收固定起点，$C(T)<\infty$ 与 $M$ 无关。另一方面 $B_D=2^{9/2}\sqrt{w_{n-3}}/A_n$。由 $w_{n-3}\le C Y_{2^N}\le C C_0 N$ 和 (5)，先沿所选列令 $N\to\infty$ 得
$$
 \tfrac12\sigma\log 2\le C(T)/M+C C_0\,2^{-\kappa T}.
$$
先令 $M\to\infty$，再令 $T\to\infty$，矛盾。这证明 (1)。

在 $Y_R=O(\log R)$ 下，(1) 给 $X_R\le R^{3/2+o(1)}$，于是 $g(R)\le R^{-3/2+o(1)}$。由[临界反射下界 (2)](../os/reflection.md)
$1\le C R g(R)\sum_{l\le R} l g(l)$ 得 $g(R)\ge R^{-3/2-o(1)}$，进而 $X_R\ge R^{3/2-o(1)}$。[折叠荷二 (1)](foldcharge.md)给 $k$ 的结论。临界性通过磁化率发散、滑动红外界和磁场矩紧性使用。若 (1) 失败，则由[磁场重构](../os/field.md)和[四点判别](../os/gaussian.md)得到非高斯重构子列。

同样可在 (1) 中把左式换成 $\sum_{x\in Q_R}G_{0x}^2\ge R^\sigma$。事实上向上取二进半径 $2^N$ 后，分壳上界为 $C(1+\sum_{i\le N}A_i^2)$，故某个 $i\le N$ 满足 $A_i\ge 2^{\sigma N/4}$。这样的 $i$ 必须趋于无穷，应用 (1) 后得到 $Y_{2^i}/i\to\infty$。又 $A_i\le C2^{i/2}$，故 $i\ge c_\sigma N$。最后用 $Y_{2^i}\le Y_{2R}\le C Y_R$ 即可。

本文仍然容许 $Y_R=R^{o(1)}$ 且 $Y_R/\log R\to\infty$，也没有排除 (2) 的端点。

