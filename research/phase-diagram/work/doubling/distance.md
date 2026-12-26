# 横向纯态冻结符号的无序侧有限尺度

研究推导，待复核。三维最近邻单位球面，固定任意有限 $N\ge2$ 和有序点 $\beta$。$\nu$ 是零场磁化沿单位轴 $T$ 的最大磁化纯态。取横轴 $Y\perp T$，令 $a_i=|Y\cdot s_i|$。给定此表后，考虑普通最近邻 Ising
$$
                  \exp\left(\gamma\sum_{i\sim j} a_i a_j
                                                      \sigma_i\sigma_j\right).
$$
这里 $\gamma$ 只改变符号耦合。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$m_R^+(\gamma,a)$ 为此盒内全正外符号下的 $\langle\sigma_0\rangle$，允许把外振幅全改成一。记 $G_\gamma^a(i,j)$ 为零场自由极限的符号二点。

## 结论

任取 $0<\epsilon<1/2$、$D>0$，有
$$
 \boxed{\qquad
         0\le\gamma\le\beta-R^{-1/2+\epsilon}
             \quad\Longrightarrow\quad
                 \nu m_R^+(\gamma,a)
                        +\sup_{|x|_\infty>R}\nu G_\gamma^a(0,x)
                            \le C_{\epsilon,D}R^{-D} .
       \qquad}                                                        \tag{1}
$$
因此在几乎每张这一温度的真实振幅表上，对所有 $\gamma<\beta$ 同时有冻结符号 Gibbs 唯一性，且固定点的任意外符号对中心的影响比任意负幂小。另对每个 $\eta>0$，
$$
 \boxed{\qquad
         \sum_x\nu G_\gamma^a(0,x)
              \le C_\eta(\beta-\gamma)^{-4-\eta}
                               \qquad(0\le\gamma<\beta).
       \qquad}                                                        \tag{2}
$$
若 $Y$ 与横向超平面的夹角至多 $c(\beta-\gamma)$，取 $c>0$ 充分小，(1)–(2) 也成立，常数可改变。这里正边界是**冻结符号**的外边界。没有给原球面模型指定外自旋，也没有将选向纯态替换成所有 Gibbs 态。结合[真实横向记录中的有序侧](../../../ising-to-o-n/work/phase-diagram/trim.md)，在该文适用范围内同一份记录的两侧均有尺度信息。

## 从无限纯态回到小正场周期

写 $\mu_{L,h}$ 为沿 $T$ 加场的真实周期律，$L$ 为二次幂。取[纵场比较 (1)](sprinkle.md#结论)中 $\epsilon/2$ 所允许的固定 $\delta>0$，置 $h_L=L^{-2+\delta}$。任意支在边长至多 $L/4$ 的格立方体内、模至多一的自旋测试 $B$ 均有
$$
          \big|\mu_{2L,h_L} B-\mu_{L,h_L} B\big|
                             \le C_D L^{-D}.                         \tag{3}
$$
为说明这一点，固定场依次把三个方向加倍。在任一中间长方体，把要加倍的边作为时间，取真空首值归一的一步转移 $P$。有
$\operatorname{Tr}P^L-1\le C_D L^{-D}$，由[有场热迹 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#二从远端到有场压强)。正核及正谱给唯一真空。把 $B$ 放在 $L/2$ 步的桥中，其带测试的核 $K_B$ 逐点满足 $|K_B|\le P^{L/2}$。因而 $(\operatorname{Tr}P^L)^{1/2}$ 控制其 Hilbert–Schmidt 范数。剩余 $L/2$ 或 $3L/2$ 步的转移幂都能以任意负幂误差在同一范数下换成真空投影。再除以相应总迹，得到 (3)。这里没有按 $B$ 的支撑体积损失指数因子。

令 $G$ 是 $Q_R$ 上的有限子图，$P_\gamma$ 是给定 $a$ 后任意 $[0,1]$ 值递增 FK 边测试的期望，见[单点比较](sprinkle.md#对任意递增边测试的单点比较)。取最小的二次幂 $L_0\ge 16R$，令 $L_j=2^j L_0$。对 $j\ge1$ 置
$$
                v_j=L_j^{-1/2+\epsilon/2},\qquad
                a_*=\sum_{j\ge1}v_j=O(R^{-1/2+\epsilon/2}).
$$
当 $R$ 充分大，$a_*\le \tfrac12 R^{-1/2+\epsilon}$。两场 $h_{L_j},h_{L_{j-1}}$ 都在边长 $L_j$ 的 $[L_j^{-2},L_j^{-2+\delta'}]$ 中，这里 $\delta'$ 取略大于 $\delta$ 且仍在允许范围内。故在 $L_j$ 上把 $h_{L_j}$ 换为 $h_{L_{j-1}}$ 时，将冻结逆温升高 $v_j$ 可用纵场比较，再按 (3) 回到 $L_{j-1}$。从 $j=J$ 递推至一，各乘子 $1+C_D L_j^{-c}$ 的积为 $1+O_D(L_0^{-c})$，各加性误差的总和为 $O_D(L_0^{-D})$。只需考虑 $\gamma\ge\beta/2$，更小的由单调性覆盖。在 $[\beta/2,\beta]$ 内操作，当 $\gamma\le\beta-R^{-1/2+\epsilon}$ 时始终不会越过 $\beta$。

固定 $R$ 再送 $J\to\infty$。由[全图选向 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)，$h_{L_J}L_J^3\to\infty$ 且场趋零，这些平移不变周期律的每个局部聚点都为零场沿 $T$ 的最大磁化态 $\nu$。给定表的有限图测试是连续局部函数。因此
$$
           \nu P_\gamma
                \le (1+C_D L_0^{-c})\,\mu_{L_0,h_{L_0}}P_\beta
                                            +C_D L_0^{-D}.          \tag{4}
$$
可在 $\beta-\gamma$ 前乘任何固定正数放宽 (1) 的起始差值，只须相应增大充分大半径的阈值。

## 从自由二点控制任意冻结外符号

在 $Q_R$ 上取全部内边，测试 $0$ 到 $y\in\partial_{\mathrm{in}}Q_R$ 连通。右端用全周期 FK 给上界，条件连通概率为真实给定 $a$ 的 $\sigma_0\sigma_y$ 期望，因为 $h_{L_0}$ 垂直于 $Y$。这是 $a$ 的逐点不减函数。两端点的振幅各有一致正的条件概率至少为 $1/2$，故两次单点条件化可知
$$
     \mu_{L_0,h_{L_0}}P_\beta
            \le C\,\mu_{L_0,h_{L_0}}(Y_0Y_y)\le C_D R^{-D} .
$$
末步由[正场位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)，因为 $\sqrt{h_{L_0}}R\asymp R^{\delta/2}$。由 (4)，在 $\nu$ 下有限盒自由符号二点仍有同样的退火界。

固定振幅，把全正外边界化为内表面非负场 $b_i$。沿 $t b$ 从 $t=0$ 积到一，Ising 的 GHS 不等式给出
$$
               m_R^+(\gamma,a)
                 \le\sum_{i\in\partial_{\mathrm{in}}Q_R}b_i
                            \langle\sigma_0\sigma_i\rangle_{Q_R,\gamma,a}^{\rm free}.
$$
这里 $b_i\le6\beta$，包括把外振幅改为一的情形。表面因子由任意负幂吸收。任意外符号给出的条件均值介于正负两端，故盒外 $x$ 的二点也由 $m_R^+$ 控制。这样得到 (1)。对任意固定正的温差和任意整数幂次，用 Markov 不等式和 Borel–Cantelli，再取可数个温差、中心和平移以及单调性，得到同时的逐环境结论。

## 磁化率和轴的余量

同一张表上，$\gamma\le\beta$ 时自由二点递增至多为 $\beta$ 处的二点。在 $\beta$ 处由[每根横轴的符号唯一](../../../ising-to-o-n/work/continuity/resample.md#每根横轴的符号唯一)，冻结自由极限就是 $\nu$ 的条件符号律。再按上面两端的单点比较，
$$
               \nu G_\gamma^a(0,x)\le C\nu(Y_0Y_x)
                                       \le C/(1+|x|_\infty),
$$
末步见[全温区横向二点的说明](../../../ising-to-o-n/work/uniform-phase-diagram/arm/transverse.md#避免预先指定相关长度)。在 $R_0=\lceil(\beta-\gamma)^{-1/(1/2-\epsilon)}\rceil+2$ 以内求和至多 $C R_0^2$，外面逐点用 (1)，半径取 $|x|_\infty-1$。让 $\epsilon$ 足够小即得 (2)。

最后对任一有限图递增 FK 测试，沿单位速率转轴 $Y(\theta)$，由[单点导数 (2)](sprinkle.md#对任意递增边测试的单点比较)和原始纯态的单点条件密度上下界，
$$
   \left|\partial_\theta\nu P_\gamma(a(Y(\theta)))\right|
       \le C \nu\sum_i a_i\partial_i P_\gamma
       =2C\gamma\,\partial_\gamma \nu P_\gamma .
$$
可同[方向比较 (2)](frozen.md#有限图上的方向比较)沿路径同时升高 $\log\gamma$，回到真正横轴时至多用掉一半温差。放大 $R$ 的阈值后前述自由二点估计仍然成立，GHS 和求和亦同。小于 $\beta/2$ 的 $\gamma$ 可先放大至 $\beta/2$ 并缩小 $c$。这证明所说的角度余量。
