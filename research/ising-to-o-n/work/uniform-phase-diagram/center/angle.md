# 只给定一个平面内的长度和盒外方向

取三维最近邻单位球面铁磁，固定 $3\le N<\infty$，$\beta>0$，零场最大磁化为零。取一内部平面，在这个平面作时间化学势偏移。以下为研究证明，待复核。

令 $M$ 为环面尺度，允许[随机反射](../../continuity/fold-spectrum.md#结论)使用的斜周期。体积记为 $V$，$\mu_M$ 为环面零场 Gibbs 律，$\pi$ 为唯一零场平移不变 Gibbs 态。用平面投影 $u_i=(X_i,Y_i)$、长度 $r_i=|u_i|$ 和角 $\vartheta_i$。每个正向边 $b=(i,j)$ 记
$$
       c_b=\beta u_i\cdot u_j,\qquad
       j_b=\beta (X_iY_j-Y_iX_j).
$$
设 $a$ 为任意确定实边表，$|a|\le1$。把边作用中该平面上的角差增加 $-\mathrm i t a_b$，记配分为 $Z_M(ta)$，$0<t<1$。

## 结论

设 $0<\alpha\le1$，在正场有 $M_\beta(h)\le C h^\alpha,\ 0<h\le1$，置 $\theta=\alpha/(1+\alpha)$。可取[统一指数](../ordering/bubble.md#结论) $\alpha=1/125$。任取
$$
                    0<p<\theta/3,\qquad l=\lceil t^{-p}\rceil .
$$
以 $D$ 表示边长 $l$ 的立方格块。在各坐标按间距 $l+1$ 放置不相邻的这些块，略去靠近周期缝的块。设
$$
       J_D^+=\sum_{b:\ b\cap D\ne\varnothing} a_b j_b,\qquad
       V_D^+=\operatorname{Var}(J_D^+\mid (r_i)_{i\in D},(u_i)_{i\notin D}).
$$
该条件方差只用 $D$ 内长度和外邻的平面投影，是在给定耦合的圆周图上计算。以 $s$ 表全自旋表，记
$$
     H_l(a,s)=\sum_b a_b^2 c_b-\sum_D V_D^+ .
$$
存在 $\delta>0$ 使得
$$
 \boxed{\quad
   \limsup_{M\to\infty}\sup_{|a|\le1}
     \left\{\frac{2}{Vt^2}\log\frac{Z_M(ta)}{Z_M(0)}
                         -\frac1V\mu_M H_l(a,s)\right\}
                        \le C t^\delta .
       \quad}                                                       \tag{1}
$$
与[固定盒压强比较 (3)](../../continuity/pressure-stiffness.md#一有限盒的代价)相比，这里令预测盒随偏移按幂次增大，并在 (1) 中保留未倾斜的期望。为此必须在改变边缘律时控制整批盒子。只积分两根轴的角，所有待比较的项就只读同一个平面。下一步[控制给定长度带来的预测](predict.md)也要利用这个选择。

## 一　角积分和熵

给定全部长度和各块外全部平面投影后，各块内的角独立。事实上先给定其余分量，角方向的作用只有
$\sum_b \beta r_i r_j\cos(\vartheta_i-\vartheta_j)$，保留边界角后，各块角核不读其余资料。$V_D^+$ 即以此定义，零半径点也用圆周先验。偏移的单块复增量在上确界范数下为
$$
      \pm\mathrm i t J_D^+ +\frac{t^2}2
           \sum_{b:\ b\cap D\ne\varnothing}a_b^2c_b+O(t^3 l^3).
$$
$t l^3$ 充分小时，对单块条件指数矩取对数，实部等于二次接触项的条件均值减去 $t^2 V_D^+/2$，误差至多 $C t^3 l^9$，直接由有界量的级数展开。各块外的边直接取模。用 Jensen 将接触项换回原自旋再积分，得
$$
       0\le\log\frac{Z_M(ta)}{Z_M(0)}
             \le\log\mu_M e^{t^2 H_l/2}+C V t^3 l^6 .              \tag{2}
$$
左边因圆周整数流的正展开和整体反向而成立。

令 $\lambda$ 为按 $e^{t^2H_l/2}$ 倾斜的概率。由熵恒等式及 $H_l\le C V$，
$$
                D(\lambda\Vert\mu_M)\le C V t^2 .                   \tag{3}
$$
这里没有将条件方差的上确界乘回熵的估计。

## 二　按一个平面比较全部盒子

取垂直于此平面的一根轴 $T$，写 $S=\sum_i T_i$。有
$$
       V^{-1}\log\mu_M e^{hS}\le C(h^{1+\alpha}+M^{-1})
                                                \qquad(0<h\le1).
$$
确实有限图压强相对体压强的误差由边界切割和平铺至多 $C/M$，对斜周期也可切开后按周期格基平铺，改变边数为 $O(M^2)$。等价地直接把普通周期接缝改为斜周期接缝，取公用细分后的基本区域。体增压用正场幂界。按[投影耦合 (3)](hamming.md#一沿被略去的轴加场)取
$h=(t^2+M^{-1})^{1/(1+\alpha)}$，由 (3) 及[投影二次输运](transport.md)有 $\lambda,\mu_M$ 的耦合 $s',s$，满足
$$
           \frac1V\sum_i\mathbb E|u_i'-u_i|^2
                           \le C(t^2+M^{-1})^\theta .                \tag{4}
$$
这里与前述耦合一样，先通过正场环面的投影作两次输运。全图形状不进入输运常数。只须处理 $t$ 小、$M$ 大。

写 $D^+$ 为格块连同外邻，$U_D=\sum_{i\in D^+}|u_i'-u_i|$。按格块等权平均记为 $\operatorname{av}_D$，则
$$
       \limsup_M \operatorname{av}_D\mathbb E U_D\le C l^3 t^\theta .
$$
固定 $0<\epsilon\le1$。若 $U_D\le\epsilon$，将两份条件角使用同一个积分变量。内部边用 $|r_i'-r_i|\le|u_i'-u_i|$，接触外邻的边直接用外邻的投影向量。因此两作用之差及两 $J_D^+$ 之差逐点至多 $C\epsilon$，不必除以小半径。用方差是到常数的最小均方距离，若 $V_D^+(s)=v$，则
$$
       V_D^+(s')\ge e^{-C\epsilon}(\sqrt v-C\epsilon)_+^2
                         \ge v-C'\epsilon(1+v).                      \tag{5}
$$

未扰动环面有 $\mu_M[(V_D^+)^2]\le C l^6$。事实上条件 Jensen 上界为 $\mu_M[(J_D^+)^4]$。给定平面外坐标后，对单块的实角偏移，角配分至多为原值，由 Fourier 展开取绝对值即可。按 Taylor 公式，一次项为实角流，余项由边表平方和控制，故
$\log\mu_M e^{v J_D^+}\le C v^2 l^3$ 对实 $v$ 成立，推出所需四次矩。

于是 (5) 在坏块上用非负下界，Cauchy 和 Markov 给
$$
 \limsup_M V^{-1}\sum_D
       (\mu_M V_D^+-\lambda V_D^+)
        \le C\left[\epsilon+(l^3t^\theta/\epsilon)^{1/2}\right].
$$
取 $\epsilon=(l^3t^\theta)^{1/3}$。接触项的每点误差由 (4) 至多 $C t^\theta+o_M(1)$。最后用
$\log\mu_M e^{t^2 H_l/2}\le(t^2/2)\lambda H_l$ 代回 (2)，因 $3p<\theta,\ 6p<1$ 即得 (1)。所有估计对 $a$ 一致。
