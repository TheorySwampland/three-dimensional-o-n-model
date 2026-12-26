# 齐次 GG 中磁源增大与磁通大偏差

**研究推导，待复核。** 固定[原配平的齐次 GG](../gauge/unique.md#结论)及物理电荷 $e>0$，写 $C=e^2/(4\pi^2)$。单位磁通流是 $J=*F_a/(2\pi)$，时间坐标为 $2$。质量平方增量 $t$ 在任意给定的实紧区间。两类概率都包括在内。

* 真空可取任意周期聚点，先逐层热力学、再去格距，允许常数质量趋零误差。
* 也可取[带荷归一律](../current/unique.md#结论)。整数荷中性，个数和总变差有上界，位于一固定物理紧盒。允许原格合并。采用该页共同容许周期、逐层单侧律，或可微点的唯一极限。这里考察带荷概率，单点自能、行列式及归一配分不再乘入。

## 结论

取 $F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$，$F_L=F(\cdot/L)$，$L\ge1$。对连续律，
$$
 \boxed{\quad
 \lim_{s\to+\infty}\ s^{-2}L^{-3}
      \log E_{t,q}\exp\{sJ(F_L)\}
                      =\tfrac12 C\,\|P_T F\|_2^2
             \quad\text{对全部 }L\ge1\text{ 一致}.\quad}            \tag{1}
$$
也允许在每层先取无限体积后，沿 $N\to\infty,\ s\to\infty$ 的**任意联合列**使用 $J_N$。无须假定有隙、无隙或长波压强存在。固定 $N$ 时若先送 $L\to\infty$，还有[完整压强和固定剂量结论](induction.md)。

相应地，任意 $s\to\infty,\ L=L(s)\ge1$，
$$
        F\longmapsto \frac{J(F_L)}{s L^3}
$$
在分布的强、弱拓扑都满足速度 $s^2 L^3$ 的好大偏差原理，率为
$$
        \mathcal I_\infty(v)=
          \begin{cases}
              \|v\|_2^2/(2C),& v\in L^2,\quad\operatorname{div} v=0,\\
              +\infty,&\text{其它}.
          \end{cases}                                             \tag{2}
$$
同样允许上述格距联合列。若 $P_TF\ne0$，则对每个 $b>0$，
$$
  \lim\frac{-\log\Pr_{t,q}\{J(F_L)>b s L^3\}}{s^2 L^3}
                =\frac{b^2}{2C\|P_TF\|_2^2}.
                                                                    \tag{3}
$$
这给大流密度而非大点荷的代价。$q$ 的总变差不能随 $s,L$ 发散。

## 通过点荷时的锐上界

无荷时由[Maxwell 支配](../gauge/order.md#有限环面)即可。下面把相同的二次首项传至点荷概率。对任意 $\eta>0$，支在 $O_F(L)$ 物理盒内且逐分量有界的实表 $u$，用 $J_N(u)=c_e\sum_p\epsilon^{3/2} (*u)_p\mathfrak f_p$ 记读数，其中 $c_e=e/(2\pi)$，$\mathfrak f$ 为动能归一真面。可以取
$$
   \log E_{t,q}e^{sJ_N(u)}
      \le \tfrac12(1+\eta)Cs^2 \|u\|_{2,\epsilon}^2
                +\eta s^2\|u\|_\infty^2
                +K_\eta(1+|s|\|u\|_\infty).
                                                                    \tag{4}
$$
$\|u\|_{2,\epsilon}^2$ 以 $\epsilon^3$ 乘全表平方和。常数及层门槛与 $L,s$ 无关。

先用[带源质量序 (5)](../current/unique.md#真实磁通倾斜的质量序)将右端要估的未扣真空带荷积分之比提至同一固定较大正质量，更准确地说，所比较的量是 $[q;e^{sJ_N(u)}]$，分母为各自的无荷真空配分。换回概率时用[紧质量段夹逼](../guard/plate.md#负质量与逐站夹逼)支付常数。因而可用[镜像配分 (2) 与棋盘 (3)](../bound/chess.md#结论)，胞宽取固定很小的 $r=d5^{-j}$。沿三轴平移胞壁，使每荷距壁至少 $c_m r$，$m$ 为总变差上界，格步充分细即可逐轴避开至多 $m$ 个短区间。

将碰到带荷胞闭包的面源归为 $u_{\rm near}$，其余为 $u_{\rm far}$。对后者棋盘各带荷胞没有源。设某带荷胞内的表为 $p$。其重复配分的每胞因子由该页 (2) 上界为
$$
                  K_{r,m}\exp[-E(p)/(2c)-\mathcal D_{\le1}(p)],
           \qquad c=\epsilon C .
$$
确实八份镜像间的距离至少 $2c_mr$，不同份的 Coulomb 交叉项除以 $c$ 后有界，行列式按该页的[局部分拆](../bound/chess.md)读到固定停止长度，余量有界。不同带荷胞合并回原表时同样如此。故所有带荷胞因子乘积除以 $z_q$ 至多 $K_{r,m}$，由同一紧盒两面比较，允许每胞内任意合并。此处全过程在固定 $r$ 先送周期，常数允许随 $r\downarrow0$ 增大。

无荷胞按真空高斯界。若原面属于两胞，各分配半份源，复制时两份在镜面取向相同，恰好合回。每个胞字母的重复平方和除以胞数，是该胞内面平方和加公共面原分配值平方和的两倍。再对所有胞求和，公共面总系数恰为一。因此
$$
     \log E_{t,q} e^{sJ_N(u_{\rm far})}
        \le \tfrac12 C s^2\|u_{\rm far}\|_{2,\epsilon}^2
                              +\log K_{r,m}.
$$
近项支在至多 $m$ 个边长 $O(r)$ 的盒上，位置紧。按[小支撑实源界 (1)](../guard/source.md)，其对数矩母函数至多
$C_m(r|s|\|u\|_\infty+r^2 s^2\|u\|_\infty^2)$，常数与 $r$ 无关。用 Hölder，远项指数 $1+\eta$，再取 $r$ 足够小即得 (4)。

令 $u$ 取 $F_L+\nabla(L\phi(\cdot/L))$ 的线平均，$\phi$ 固定光滑紧支。梯度贡献由 Ward 恰是 $-L\sum d_i\phi(y_i/L)$，取绝对值至多 $C_\phi mL$。面心版本可直接用 $F_L$ 的采样加梯度线平均。计数平方范数除以 $L^3$ 趋于 $\|F+\nabla\phi\|_2^2$，误差 $O_{F,\phi}(\epsilon/L)$。在 (4) 先送 $s,N\to\infty$，再送 $\eta\downarrow0$ 并优化 $\phi$，得到 (1) 的上界。连续律也可在 (4) 先逐个 $s,L$ 去格距。无荷连续版由 $L^2$ 逼近还对任意 $F\in L^2$ 成立。

## 加大局部质量的费用

用[局部 Maxwell 下界 (1)](island.md#结论)，选 $T_*$、$R$，将原齐次 $t$ 加一份光滑紧支增量 $v_L$，在 $|\epsilon x|_\infty\le R L$ 达到 $T_*$，外部不超过 $T_*$，支在半径 $2RL$ 内。带荷概率的相对密度为
$$
        D=\exp[-T_N(v_L)/(2e)]\big/E_{t,q}\exp[-T_N(v_L)/(2e)]
$$
其中热读数 $T_N$ 用共同中心。对任意固定实 $\gamma$，
$$
           \log E_{t,q}D^\gamma\le K_{\gamma,F,\delta} L^3 .
                                                                    \tag{5}
$$
无荷部分直接用[热窗 (3)–(4)](../gauge/thermal.md#从压强到全部紧支窗)，分母下界用反号和 Cauchy。带荷时每项热矩多出的比例为
$H_q(t+\gamma v_L)/H_q(t)$，被逐站常质量端点夹在两个常数之间。点荷所在的紧盒没有扩大，勿把热窗支撑半径当成荷表直径。故 (5) 对一切 $L$ 一致，且未使用未重整的热均值。

记改权后概率为 $\widetilde P_q$，$A=J_N(F_L)$。由 (4)、(5) 和 Cauchy，
$|\widetilde E_q A|\le K_{F,\delta}L^3$，只需用 $\pm A$ 的单位指数矩。固定非齐次质量后，[和差核](../gauge/duplicate.md#和差核)及[实倾斜协方差下界 (3)](../current/gram.md#同一正型的三个读法)仍成立，两份站权相同即可。于是对所有 $z\in\mathbb R$，
$$
 \begin{aligned}
   \log\widetilde E_q e^{zA}
     &\ge z\widetilde E_q A+\tfrac12 z^2\operatorname{Var}_{\widetilde P_0} A\\
     &\ge -K_{F,\delta}|z|L^3+
           \tfrac12 Cz^2L^3(\|P_TF\|^2-\delta).
 \end{aligned}                                                     \tag{6}
$$
第二步只在**无荷**局部改权中使用下界。没有在带荷概率上假设独立的低频定理。无荷时第一项可取零。

对 $0<\alpha<1$，取 $z=(1-\alpha)s$，由 Hölder
$$
   (1-\alpha)\log E_{t,q}e^{sA}
        \ge \log\widetilde E_q e^{(1-\alpha)sA}
                         -\alpha\log E_{t,q}D^{1/\alpha}.
$$
代入 (5)–(6)，先送 $s\to\infty$，再取 $\alpha,\delta$ 任意小即得 (1)。各项均可先逐个 $L,s$ 取连续律。等价地，对每一固定非纵向 $F$ 及任意小 $\nu>0$，所有足够细的层和所有 $L\ge1$，有
$$
   L^{-3}\log E_{t,q}e^{sJ_N(F_L)}
              \ge \tfrac12 (C\|P_TF\|^2-\nu)s^2-K_{\nu,F}.
                                                                    \tag{7}
$$
对真空任意 $L^2$ 测试的延拓，用 Maxwell 上界及 Hölder 在 $s^2 L^3$ 归一上直接近似 $F$。带荷时可用 (4) 以有界紧支阶梯逼近分片连续窗，其不连续集须为零测，格点读取取胞平均或原有界采样。具体地先固定 Hölder 指数及 $\eta$，让 $L^2$ 误差小，送大源极限后再令 $\eta\downarrow0$ 和 Hölder 指数趋一。格点版本只需相同的 Riemann 和误差趋零。

## 大偏差

对有限测试组，极限对数矩是横向二次型。指数倾斜 $e^{sJ(F_L)}$ 下，归一读数集中到 $C P_T F$，由 (1) 用 $F\pm uG$ 取小固定 $u>0$ 和指数 Markov 即得。换回概率给这些点的弱开集下界。横向投影后的光滑紧支向量在 $L^2$ 闭场中稠密，故逼近代价给全部有限率点。局部上界对所有测试取上确界，正是 (2)。任一固定立方中，带截断的实 Fourier 基上确界有共同界，由 (4) 固定 $\eta=1$，指数紧性照[逐盒系数控制](induction.md#指数紧性和率上界)，速度替换为 $s^2L^3$，因线性和常数项可以统一吸收。由此取得全部闭集和强开集结论，(3) 也随之成立。

特别，归一后的外荷散度在 (2) 的速度上没有额外有限代价点。外荷对未放大的流仍保留[精确 Ward](../current/puncture.md#结论)及确定的磁通跃变。这里的高剂量二次主项与有限磁质量 XY 的[固定窗三次主项](dilation.md)不同，结论限于固定 $e$ 及固定单位荷口径。
