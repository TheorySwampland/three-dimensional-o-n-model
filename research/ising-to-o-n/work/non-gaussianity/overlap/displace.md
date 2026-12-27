# 在实际时间标记上用小磁窗改动一根行

**研究推导，待复核。** 沿用[真实时间的两根活动腿](palm.md#三种接法)及[后验鞅](gate.md#三份表的后验)的三维最近邻零场单位球面、固定有限整数 $N\ge5$、偶周期磁化率端点和该温度的周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录及首达候选列。本文不假设后验归约中的零后验估计。写 $q$ 为主桥从负开侧向正开侧 $H$ 首达真面时的图，$b$ 为原入点除以到终窗 $h$ 的响应，$a>0$ 为首根上冲，$\ell(h)=1$。从 $q$ 读完 $m$ 条旧桥，再从 $f$ 读一段 $\chi$ 至 $H$ 内紧盒 $K$ 中的真实时间标记，当前位置 $x$，当前图 $Q$。在含实际半径的磁单位上用 $V_Q$ 读二点。

## 结论

用[三份接法](palm.md#三种接法)的 $A_g,C,D_g,M$ 与底测度 $M\,d\Lambda$。非负罩窗 $F$ 在 $K$ 的邻域及 $h$ 的支撑上有正底。令
$$
       \mathcal A_g=A_g/M,\qquad c=C/M,\qquad
       d=D_F/(M p_F(x)),\qquad p_g=G*g .
$$
在共同极限中，几乎处处有
$$
   \boxed{\quad
      \mathcal A_g=\gamma p_g(x)+e\ell(g),\qquad
      \gamma\ge0,\qquad
      d>0\ \Longrightarrow\ \gamma>0,\ e=a c .
           \quad}                                                   \tag{1}
$$
这次也给出 $d=0$ 的线性表示。对 $\gamma>0$ 的全部历史，记 $z_*=d/\gamma$。则
$$
 \boxed{\begin{aligned}
       \langle e^{t X_g}\rangle_Q
           &\ \longrightarrow\ e^{sG(g,g)}
                      (1+s a z_* \ell(g)^2),\\
       \langle X_b e^{t X_g}\rangle_Q/t
           &\ \longrightarrow\ e^{sG(g,g)}z_*\ell(g),\qquad s=t^2/2 .
 \end{aligned}}                                                     \tag{2}
$$
$X$ 为任一实轴。尤其在正后验部分，$z_*$ 正是从 $f$ 走到此次时间标记时的实际倍率 $V_Q(b,h)$ 的极限。在零后验但 $\gamma>0$ 部分，普通磁配分已经恢复高斯，实际倍率为零。式中箭头按任意共同聚点中的等式读，允许保留任意固定的紧值已读资料。实窗 $g$ 可在给定的有限表中取有号组合，配分式在复紧集上一致。

## 后验的两根行

在[三表之和](gate.md#三份表的后验)的路径测度 $\mathcal L$ 中，给出截至 $t$ 的全部历史，$\mathcal A_g(t)$ 是对第一份标签指示乘终端 $g/F$ 的条件期望。选在 $|g|\le C F$ 的有限窗表内。这是有界鞅，在最后仍保持终值。其余两份标签的终端测试取零。

对 $\ell(g)=\ell(k)=0$，令 $u$ 为非负光滑内窗。在[五分量有号换端](../fock/align.md#只留两维末块)中分别取终窗 $g,k$，末标记空间窗取 $u p_k,u p_g$。右边相同，故
$$
      \int H(t)\,u(x)\,
             \{\mathcal A_g p_k(x)-\mathcal A_k p_g(x)\}\,
                                              M\,d\Lambda=o(1)
                                                                    \tag{3}
$$
对从零起步、导数受固定光滑速率 $\rho$ 常数倍控制的适应累积量 $H$ 成立。可把 $u$ 限在略大于 $K$ 的盒中，$\rho$ 在该盒上大于一。此处可用任一 $H=\mathcal A_l(t)$。确实按 $\rho$ 钟向后作长度 $\delta$ 的平滑平均，起步前补零，则导数受 $C_\delta\rho$ 控制。用[短时的二次费用 (4)](gate.md#三份表的后验)及紧区时间高矩，先送格距再送 $\delta\downarrow0$ 即得，因 $\mathcal A_l$ 本身为有界鞅。分别以 $l=g,k$，将 $u$ 乘相应光滑系数，得到 (3) 中花括号的平方积分趋零。

于是 $\mathcal A$ 限在 $\ker\ell$ 是 $p_\cdot(x)$ 的倍数。有限张窗可先安排这根行不为零。具体在每个 $x$ 附近取小球概率窗，减去它的 $\ell$ 倍 $h$，由于 $G$ 在零处发散而 $\ell$ 局部有界，所得势在 $x$ 附近有正底，紧性只需有限张窗。故得 (1) 的表示式。取缩到 $x$ 的概率窗知 $\gamma\ge0$。这些窗可用下节的可数表。$d>0$ 时 $e=a c$ 由[两根活动腿 (1)](palm.md#三种接法)给出。

还有常数 $C_0<\infty$ 使对一切所用的非负固定窗，
$$
                             d p_g(x)\le C_0\mathcal A_g .           \tag{4}
$$
确实[整批余图的倍率](vanish.md#一组候选图)在给定大窗的规范下有统一极限上界，换回 $h$ 用 $h\le F$。在相应整桥表上可按紧区时间作一次标记再用此上界，因超标部分的激活质量也趋零，带时间用激活测度下高矩即可。于是 $D_g/M\le C_0\mathcal A_g$ 在聚点成立，左端按[激活预报](palm.md#已激活的终点预测)为 $d p_g(x)$。所有缩到 $x$ 的窗都可被同一 $F$ 的不同固定倍数控制，所以 $C_0$ 无需改变。代入 (1) 的表示式并令 $p_g(x)/\ell(g)$ 趋于无穷，知 $\gamma\ge d/C_0$。

## 一枚范数消失的窗

以下始终在 $\gamma>0$ 的部分工作。把 $x$ 处的磁点腿除以 $M$，记为 $X_{\tilde x}$。由[完整余表](vanish.md#一组候选图)及[激活预报](palm.md#已激活的终点预测)，沿有限组非负窗以及它们的有号组合，
$$
 \begin{aligned}
       \langle X_{\tilde x}e^{t X_g}\rangle_Q/t
          &\longrightarrow e^{sG(g,g)}
                  \{\mathcal A_g+s a d\,p_g(x)\ell(g)^2\}.
 \end{aligned}                                                      \tag{5}
$$
确实挑出与 $X_{\tilde x}$ 相接的源腿，剩下配分在整条新增桥以后读，额外项乘 $Z_{m+1}$ 正给 $D_g$。按[两份插入 (3)](palm.md#两个插入的母式)的同一系数和尾部证明，允许终窗 $g$ 有号。

若 $g\ge0$ 且 $\mathcal A_g>0$，则 $V_Q(g,g)$ 有界。事实上在 $Q$ 上从 $x$ 接到 $g$ 后，末图的 $g$ 自方差均值 $B_g$ 用 (5) 的前两项得极限
$$
                     G(g,g)+a d\,p_g(x)\ell(g)^2/\mathcal A_g .
$$
由[单弱端的方差差](../spur/single.md#证明)中的根交错，$V_Q(g,g)-B_g$ 至多为首倒根，又由球面对称至多为 $\sqrt{2/(N+2)}\,V_Q(g,g)$。这给所需界。特别 $\mathcal A_F>0$，因 $F$ 在 $x$ 邻域有正底，且 $\gamma>0$ 使某个小窗上的 $\mathcal A$ 为正。故普通配分可在任意受 $F$ 控制的有限窗表上取局部一致聚点，按非负权放大后只用单磁窗的 Wick 上界。

可以从可数的窗表中取非负 $j_n$ 使
$$
            p_{j_n}(x)=1,\qquad
        \ell(j_n)\to0,\qquad G(j_n,j_n)\to0 .                       \tag{6}
$$
具体对趋零的二进半径 $r$ 取距 $x$ 至多 $r$ 的网格中心，用支在其 $r$ 球内、高度 $O(r^{-3})$ 的光滑概率窗 $l$。则 $p_l(x)\ge G(2r)\gtrsim1/r$，最后一个下界只取任一有正质量的有界 Yukawa 谱段。另有 $G(l,l)\lesssim r^{-\sigma}$，取 $\rho<\sigma<2$，用[普通增长](../twoplane/regular.md#结论)的局部幂界。除以 $p_l(x)$ 即得 (6)，先取窗表的共同极限再作倍数调整即可。因 $\mathcal A_{j_n}\to\gamma$，上一段的估计还给
$$
                        \lim_{n\to\infty}\limsup V_Q(j_n,j_n)=0
                                                                    \tag{7}
$$
在所选候选列上成立。

## 改动点行而不改变普通配分

取任一有号实窗 $u$，沿非零非负窗 $k$ 的导数记为撇。写
$$
      P(u)=e^{G(u,u)/2}\langle e^{-\mathrm i X_u}\rangle_Q,\qquad
      R(u)=\mathrm i e^{G(u,u)/2}
                         \langle X_{\tilde x} e^{-\mathrm i X_u}\rangle_Q .
$$
逐图由[实锥源的稳定性](../../continuity/cone-source.md#实铁磁图)及两枚导数的 Rayleigh 比较，
$$
                                P R'-R P'\ge0 .
$$
这里可以把 $u$ 写成对每一格点的实参数，$k$ 和 $\tilde x$ 都沿非负方向取导数，$R$ 含相对导数所需的负号。共同指数的导数抵消。

将 $u$ 改为 $u+t j_n$，$t$ 任意实数。按 (6)、(7)，先取候选极限再送 $n\to\infty$，$P,P'$ 均不受影响。特征函数的差由 $|t|\langle X_{j_n}^2\rangle_Q^{1/2}$ 控制，导数多付 $X_k$ 的二阶范数即可。由 (5)，$R$ 的增量却为
$$
                  t\,B(u),\qquad
                  B(u)=\gamma-\tfrac12 a d\,\ell(u)^2,
$$
$R'$ 的增量为 $t B'(u)$。于是 $P B'-B P'=0$，否则取 $t$ 的某个符号且充分大即矛盾。所有非负方向都可作 $k$，所以在零附近 $P/B$ 恒为 $1/\gamma$。整函数延拓即得 (2) 首行。

## 读回原入点

取非负 $g$，先要求 $g$ 支配 $F$ 的一个正倍数，故 $\mathcal A_g>0$。在 $Q$ 中加同轴实场 $\sqrt{2s}X_g$。写 $W_{\tilde x}(s), W_b(s)$ 为两根腿各自向 $g$ 的横向二点，$D(s)$ 为两条合开的指定配对质量，$C(s)$ 为两根直接相接的质量，均给末图保留实场再按 $Q$ 的场配分归一。由[带场的同号及反号比较 (3)](meeting.md#反号腿与有限图比较)，
$$
             0\le W_{\tilde x}(s)W_b(s)-D(s)\le C(s)/s .
                                                                    \tag{8}
$$
用 (2) 首行、(5) 以及激活和直接两类接完后余下普通磁配分恢复高斯，得到
$$
 \begin{aligned}
       H_s&=1+a z_*\ell(g)^2s,\\
       W_{\tilde x}(s)&\longrightarrow
                     \frac{\mathcal A_g+s a d p_g(x)\ell(g)^2}{H_s},\\
       D(s)&\longrightarrow d\,p_g(x)\ell(g)/H_s,\qquad
       C(s)\longrightarrow c/H_s .
 \end{aligned}                                                      \tag{9}
$$
这里 $D(s)$ 用[追加窗的读法](hot.md#一侧二次源)中两份线性源都取 $g$ 而 $\lambda=0$。等价地在新增整桥以后将末图的 $b\to g$ 响应换为 $Z_{m+1}\ell(g)$，再接完主桥。$C(s)$ 用原图上一条标记桥的末图。逐图所需单位正是 $\tilde x=x/M$。

由 (8) 在 $s=1$ 给 $W_b(1)$ 有界。[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)给 $V_Q(b,g)\le(1+V_Q(g,g))W_b(1)$，因而可以取局部一致聚点。在 (2) 首行的单根极限下，同一交错使
$$
                       H_s W_b(s)\longrightarrow U+s U_1 ,
                         \qquad U,U_1\ge0 .
$$
若 $d>0$，则 $W_{\tilde x}(s)$ 的极限随后在 $s\to\infty$ 趋于 $\gamma p_g(x)>0$。若 $d=0$，则 $H_s=1$，其极限为 $\mathcal A_g>0$。将 (8) 乘 $H_s$，在 (9) 下送 $s\to\infty$，故 $U_1=0$，两种情形均得 $U=z_*\ell(g)$。这证明 (2) 第二行。取 $F$ 加各固定非负窗的小倍数得到一份实开集。正项按公共罩窗放大及整函数延拓给全部有号组合。

整个论证可在固定有限参数表和 (6) 的可数网格窗上取共同聚点。固定阶误差在 $M\,d\Lambda$ 下趋零，任一可能的违例集合截到 $\gamma$ 和 $\mathcal A_F$ 有正下界处后可选择确定性候选列，再逐个要求消失误差及所用的正规性界。这给 (1)、(2) 所述的逐报告意义。
