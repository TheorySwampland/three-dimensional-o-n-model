# 普通桥的小盒命中与任意孔的计费

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。用全格复二点 $g_r=a_r^2$、二荷平方根 $b_r$ 及 $d_r=b_r/g_r$，同[开边增量](rejoin.md)。这里不要求标准柱曲率有界或 $W_R\lesssim a_R$。采用[真空普通桥](../../../ising-to-o-n/work/xy-cft/pressure/mass.md)的复单位：$\mu_{ab}$ 的质量为 $G(a,b)$，是未归一实色路质量的两倍。先固定全部位置在充分大自由盒上计算，再取自由穷竭，路径事件可只取质量上极限。

## 两端都在窗外

点 $a,b$ 到 $o$ 的最大范数距离为 $R_a,R_b$，置
$$
       L=\min(R_a,R_b),\qquad V=g_{R_a}g_{R_b}d_L .
$$
允许两端重合，距离比无上界。取
$$
       \frac{2}{2+D_2-2\Delta}<p<1,\qquad
       D=\max(2,\lfloor r^\eta\rfloor),\qquad
       A(r)=(r^2 b_r)^p D b_D^p
$$
其中 $\eta>0$ 固定充分小，使 $A(r)=r^{\lambda+o(1)}$，
$$
           0<\lambda=p(2-D_2)-\eta(pD_2-1)<2-D_2 .
$$
令 $S$ 为普通桥的实际支撑，在 $L\ge 100r$ 时有
$$
 \boxed{\begin{aligned}
   \int_{S\cap Q_r(o)\ne\varnothing}
       \exp\!\left[-C (D b_D/r)|S\cap Q_{4r}(o)|\right]d\mu_{ab}
                   &\le C V/b_r,\\
   \mu_{ab}\{S\cap Q_r(o)\ne\varnothing\}
                   &\le C_p (V/b_r) A(r).
 \end{aligned}}                                                     \tag{1}
$$
因此归一概率至多 $C A(r)b_L/b_r$，在任一固定小盒上保留远距的真二荷幂次。第二行也可与[任意端距比的尺度界](../../../ising-to-o-n/work/xy-cft/pressure/touch.md#任意端距比的小盒命中幂次与中间标记下尾)取较小值。$A(r)$ 仍会增长。若另有适当的环带检验，[硬端替换 (3)](../../../ising-to-o-n/work/xy-cft/winding/replace.md#结论)才可在其几何下去掉这个因子。

**证明。** 所需的两个有号误差都已有普通桥公式。给定桥及余振幅，置 $E_\omega=G-G^q$ 为初图复二点减去余图复二点，$J_\omega$ 为[横向开边增量](../../../ising-to-o-n/work/xy-cft/row/join.md#有限图)。在 $Q_{6r}(o)$ 中，
$$
      \int(E_\omega+J_\omega)(i,j)d\mu_{ab}
              \le C\langle z_a z_b\bar z_i\bar z_j\rangle
              \le C V/d_r,\qquad
          \mu_{ab}\{i\in S\}\le C V .
$$
前两项逐记录非负。第一项用[普通桥的损失 (2)](../../../ising-to-o-n/work/xy-cft/pressure/mass.md#在原测度保留一条配对)，第二项用所引开边增量 (1)，两者均按[一端裂腿](../../../ising-to-o-n/work/xy-cft/pole/history.md#结论)求上界，有限盒的整荷余弦可增至全格。同点用[一枚远腿 (2)](../../../ising-to-o-n/work/large-charge/onefar.md#结论)和[一访公式](../../../ising-to-o-n/work/large-charge/universalwire.md#记号与结论)。

这就是[有场局部短路 (4)](rejoin.md#两个确定的误差)的全部积分输入，$U_*$ 换成 $V$。局部重抽及选小窗时，直接在当前自由耗尽图上取 $H_0=0$；不作外钉。各固定内点之间的初图二点与全格二点之差可在开始时取任意小，因而好记录上的体窗假设成立。所引证明的其余部分只用有限图的补开、给定支撑的重数控制、留在小窗内的测试桥和全格零场的上界，均不需要实际场端。命中 $Q_r$ 必给 $\mathcal H_{2r}$，故按[支撑后的低势比较](rejoin.md#只在支撑给定后平均余振幅)得第一行。用 $2r$ 时 $D b_D$ 只差常数。

再用[三根轴同时读层](rejoin.md#三根轴同时读层)。三方向每个格面补上[分数矩 (1)](../../../ising-to-o-n/work/xy-cft/pressure/mass.md#窗与端距)的 $k=2$ 估计，必要时将每张格面分成有界多份，各份的两端距离与 $R_a,R_b$ 分别可比。所得 (10) 的系数是 $V/b_r$，面内点数的 $p$ 次幂积分至多 $C(V/b_r)(r^2b_r)^p$。代入层势求和，得到第二行。

## 按覆盖盒而非外沿点相加

取边长 $s$ 的体窗均匀概率 $f$，格点 $y$ 距体窗至多 $C_0s$。对于 $Q_r(o)$，$o$ 也在相同固定倍邻域内，$1\le r\le s$，有
$$
    \boxed{\quad
     \frac{\mu_{fy}\{S\cap Q_r(o)\ne\varnothing\}}{g_s}
           \le C A(r)\,
          \frac{b_{\min(s,\max(r,|y-o|_\infty))}}{b_r}.
             \quad}                                                \tag{2}
$$
若 $|y-o|_\infty\le100r$，用 $G(f,y)\lesssim g_s$ 即可。否则先去掉 $f$ 端距 $o$ 不超过 $100r$ 的部分，付 $C(r/s)^3g_r$，用小盒内的二点行和。其在 $g_s$ 单位下至多 $C b_s/b_r$，因为 $3-2\Delta>D_2$。其余对 $f$ 求和的 $V$ 至多 $C g_s b_{\min(s,|y-o|_\infty)}$，由[体窗一枚线点的求和 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/potential.md#一枚线点)的两段计算。再用 (1)。

在[二荷外沿接合](../../../ising-to-o-n/work/xy-cft/amplitude/potential.md)中，给定待接入的实际路径，选连续 $s$ 层各一枚路径点，记 $Z$ 为所选点集。$D_s=\lfloor s^\eta\rfloor$。对一批覆盖孔 $Q_{r_j}(o_j)$ 设
$$
     \rho_j=\min\{s,\max(r_j,D_s,\operatorname{dist}_\infty(o_j,Z))\}.
$$
可在[原外沿条件 (1)](../../../ising-to-o-n/work/xy-cft/channel/surface.md#几何条件与结论)中额外容许这批孔，只须把
$$
            \sum_j \frac{A(r_j)}{s b_{r_j}}\,\rho_j b_{\rho_j}        \tag{3}
$$
加到几何代价中，全部代价仍要求充分小。只收取与测试大盒相交的孔。确实对平移检测线，按层差及横向位移对 (2) 求平均。平移后的平均线测度在半径 $t$ 的盒内至多为 $C(t/s)\min(1,t^2/D_s^2)$。距原点列至少 $2D_s$ 时，求和可从一半该距离开始。按壳用 $1<D_2<3$ 得 (3)；体窗与体窗的探针只付 $C A(r_j)b_s/b_{r_j}$，也在此界内。现在按[保留探针](../../../ising-to-o-n/work/xy-cft/channel/surface.md#把避开支撑的部分全部保留)即得接合。对两个探针留在完整大盒且不碰孔的部分，孔中的削弱可以完全任意。

例如半径 $t\to\infty$、$t\le D_s$ 的实心长轴管，相关段长 $O(s)$，可用 $O(s/t)$ 个半径 $t$ 的格盒承担。(3) 至多为
$$
             C D_s b_{D_s} t^{\lambda+D_2-1+o(1)}.
$$
由于 $\lambda+D_2-1<1$，允许管半径的幂次严格大于逐点计外沿时的 $\eta(D_2-1)$。这项改进只对有相应覆盖的路段有效，尚不能保证所有实际贯穿有这种覆盖。
