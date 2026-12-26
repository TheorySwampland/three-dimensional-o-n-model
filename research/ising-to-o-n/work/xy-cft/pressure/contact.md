# 将真实横向路的附着量交给另一张有孔图

**研究推导，待复核。** 先取有界度有限铁磁 XY 图，所有正边权在固定正区间内，非负纵场 $h$ 一致有界。给定[已抽的真实横向路及余振幅](../arm/attach.md#路径给定后的补开)，记访问支撑为 $S$，余振幅为 $p$，$S$ 外 $p=1$。原横色 FK 表包含该路的簇为 $A$。对给定这些资料后选取的非负权 $f$，令
$$
             M_f=\sum_{i\in A} f_i|Y_i|.
$$
允许路径端点另有两枚只连到横色的独立 Ising 端标，此时 $S$ 只计普通点，$A$ 则保留端标，见[有两枚端点的补开](../channel/potential.md#接回原簇)。

## 有孔图上的场接触

令 $\Omega=V\setminus S$，只保留普通点。对 $i\in\Omega$ 定义
$$
       b_i=\sum_{x\in S}J_{ix},\qquad
       \hat h_i=h_i+b_i,\qquad U=\{i\in\Omega:b_i>0\}.
$$
即在路径的每一处钉住第一轴正向，保留其它场。以下 $f$ 用在 $\Omega$ 上时自动限制。$\widehat K$ 为 $\Omega$ 上此场的真实横向核，$B_C,H_C$ 是[开簇上的场接触](merge.md)对应 $b,\hat h$ 的量。按 $F_C B_C/Z$ 选簇读作 $\widehat{\mathbb E}_{fb}$，其中 $Z=\widehat K(f,b)$。有
$$
 \boxed{\begin{aligned}
   \mathbb E[M_f\mid\gamma,p]
     &\ge c f(S)+c\widehat{\mathbb E}
                        \sum_{C:C\cap U\ne\varnothing} F_C\\
     &= c f(S)+c Z\,\widehat{\mathbb E}_{fb}(1/B_C)\\
     &\ge c f(S)+\frac{c Z}{1+\widehat{\mathbb E}_{fb} H_C}.
 \end{aligned}}                                                      \tag{1}
$$
$Z=0$ 时含 $Z$ 的整项按零计。此式没有任何余图行和或方差损失条件，也没有用 $S$ 的长度上界。中间式保留了接触量倒数，可以只在所选簇的一部分样本上给上界。

### 附着时按各簇的体积求和

在给定 $\gamma,p$ 后，只考虑余图中两端都在 $\Omega$ 的 FK 边。余图的单位横振幅写作 $q_i$，实际振幅 $r'_i=p_i q_i$。若有两枚 Ising 端点，可在余图先删去它们，按所引[开边比较](../channel/potential.md#接回原簇)，将删除后的普通横振幅及开边耦合在原余表之下。原簇仍含 $S$ 中所有点。若 $x\in S,p_x<1/4$，则原绝对值 $r_x$ 与余振幅的差 $r_x-r'_x$ 一致有正下界，从而 $j\in\Omega$ 的 $q_j\ge1/2$ 时可以用[独立补开位](../arm/tunnel.md#余图到原图的独立补开)接上 $jx$。该辅助位可与删去端点后的比较独立。若 $x\in S,p_x\ge1/4$，只须余图边 $jx$ 本身开。$S$ 中每点的 $r_x$ 条件期望都有统一正下界，由 $r_x^2=1-p_x^2+(r'_x)^2$ 及有限能量。

只给定余图中 $\Omega$ 内全部开闭。每个 $\Omega$ 内开簇 $D$ 如碰 $U$，按确定次序取一枚 $j\in D\cap U$ 和一枚与它相邻的 $x\in S$。给定这些开闭，$q_j,q_x$ 同时至少 $1/2$ 的概率有统一正下界。的确给定余图所有开闭和除一点以外的横振幅后，该点横振幅的密度相对于其单位圆参考律，一致可比于 $q_i^d$，其中 $d$ 是该点相邻开边数。每条开边给 $2\sinh(J_{ik}p_i p_k q_i q_k)$，闭边和第一色的局部因子上下有界。$d$ 一致有界。由逐点条件下限即可在已给定部分开闭时同时保留两点。

当 $p_x\ge1/4$，在这样的振幅上 $jx$ 的条件 FK 开率至少是固定正常数，$p_x<1/4$ 时用上述独立位。因此 $D$ 以至少固定条件概率接入 $A$。在刚才的选择中同时要求一个指定的 $y\in D$ 有 $q_y\ge1/2$，仍只改常数。所以对每个 $y$，
$$
   \mathbb E[r_y\mathbf1_{\{y\in A\}}\mid\gamma,p]
             \ge c\,\Pr_{\rm 余}\{y\leftrightarrow U
                                     \text{ 只经 }\Omega\}\qquad(y\in\Omega).
$$
无需假设各簇的接合独立。

最后，右侧概率不小于 $\Omega$ 上场 $\hat h$ 的横向 FK 概率。给定 $S$ 的横振幅，先撤去横色的跨界相互作用，在第一色将 $S$ 的各振幅增至一并钉正。内部横振幅及开边的律随机下降，正是[有孔盒的比较](../channel/ward.md#余图的局部条件)。此处不先给定跨界边的开闭。再用绝对值不超过一，对 $y$ 求和得到 (1) 首行。后两行由簇号展开及 Jensen 得到。

### 只读另一条单路

$Z>0$ 时，取 $\Omega$ 上从 $f$ 到 $b$ 的一条单色横向路，按 $Z$ 归一。以 $\widehat{\mathbb E}_{\rm path}$ 表此平均，$\tilde p,T_i$ 是这张图的余振幅及绝对时间。由[加权桥长与余磁化 (1)](cotangent.md)，
$$
           \widehat{\mathbb E}_{fb} H_C
         \le C \widehat{\mathbb E}_{\rm path}
                               \sum_{i\in\Omega} T_i m_i^{\tilde p}.
                                                                    \tag{2}
$$
这里 $m_i^{\tilde p}$ 仍以 $\hat h$ 为场，图论度数和局部总场没有因 $S$ 形状而失控。也可在 (1) 中先用别的 $g$，
$$
     0\le g\le b,\qquad Z_g=\widehat K(f,g),
$$
只须将等号换成下界，并将 $B_C$ 换成 $G_C$。这允许只计一组边界标签。

## 在弱场内部的下界单位

取三维临界自由 XY 及[非零全格距极限](../normalization.md)。对原图取一体格区域 $Q$，直径 $O(s)$，有大固定倍数的完整邻域。设 $S$ 在 $Q$ 内含一张线表，某个坐标方向连续 $s$ 层每层至少一点。再设
$$
                     \max_{i\in Q}m_i(h)\le\epsilon a_s
$$
其中 $\epsilon$ 充分小。任取概率 $f$ 支于 $Q$。则
$$
     \boxed{\qquad Z\ge c a_s(1-f(S)),\qquad
           \mathbb E[M_f\mid\gamma,p]\ge
             \frac{c' a_s}{1+\widehat{\mathbb E}_{fb} H_C}.
          \qquad}                                                   \tag{3}
$$
$f(S)=1$ 时只用 (1) 首项。

事实上，在**原图**只给所选 $s$ 个点加总量 $1/a_s$ 的纵场，按[线磁场的相对响应 (4)](../channel/filament.md#比磁维数更分散的点权)在每个 $y\in Q$ 的磁化都至少为 $c a_s$。这里原图零场二点在 $Q$ 中有 $c a_s^2$ 的下界，由[留盒普通桥](../arm/transfer.md#真实外端)及宏观分离二点比较。再加上原场并在 $S$ 上钉正，只会增加磁化。外部留图上的场正好是 $\hat h$，而 $\Omega$ 内只保留旧场时，磁化不超过 $m_y(h)$。因此对 $y\in Q\setminus S$，[有孔图 Ward (1)](../channel/ward.md#内外两组场) 给
$$
                    \widehat K(y,b)
             \ge m_y^\Omega(\hat h)-m_y^\Omega(h)\ge c a_s/2 .
$$
求和即证。

## 对两个小角端的必要条件

取两端场 $u,v$ 支撑不交，$h=u+v$，$T=K_h(u,v)>0$。在[小角试验](../amplitude/angle.md#一个有序耦合)中取 $0<\alpha<\pi/2$，场角为 $\pm\alpha$，端号为两枚 Ising 自旋 $A_1,A_2$，连同内图共同归一。令
$$
                \rho=\langle A_1 A_2\rangle
                         \ge1-2e^{-2T\sin^2\alpha}.
$$
$\rho>0$ 时按两端开簇相连取样，并抽一条连接端标的真实横向路 $\gamma$，内部的旧纵场为 $h\cos\alpha$。以 $\mathbb E_*$ 记其平均。若 $f$ 是普通点上的任意确定非负表，仍记 $m_f(h)$ 为角零原图读数，则
$$
 \boxed{\quad
   \mathbb E_*
     \left[f(S)+
       \frac{Z}{1+\widehat{\mathbb E}_{fb} H_C}\right]
                   \le \frac{C\sin\alpha}{\rho}\,m_f(h).
 \quad}                                                             \tag{4}
$$
$Z$ 及开簇在有孔图中都用纵场 $h\cos\alpha+b$。证明只需在未条件化的两端模型中消去簇号，有
$$
       \rho\,\mathbb E_* M_f
          \le\mathbb E[\mathbf1_{\{A_1=A_2\}} A_1 Y_f]
          =\Pr\{A_1=A_2\}\sin\alpha\, m_f(h).
$$
第一步用 $\mathbf1_{\{A_1=A_2\}} A_1=(A_1+A_2)/2$。给定振幅及开边，两端连通时簇号平均正好给 $M_f$，否则仍非负。等号是两端同号时的整体转角。代入 (1) 即证。

例如考虑标准柱曲率 $T_R\to\infty$ 的一列，保留原端场 $u,v$ 在两座有限方片，原普通图向外自由补边，直到完全包含两片的 $100R$ 邻域。记补边后的曲率为 $T\ge T_R$，由[相位单调性](../../lee/phase/rayleigh.md#标签相位与重定向)。取 $\sin\alpha=\sqrt{2/T}$，故 $\rho$ 一致有正下界。在距第一片最大范数距离属于 $[R/3,2R/3]$ 的中环取均匀概率 $f$，设其固定小比例邻域内的原磁化至多为 $W$。对 $s\le c_0R$、$W\le\epsilon a_s$，有
$$
 \boxed{\qquad
   \mathbb E_*\left[\frac1{1+\widehat{\mathbb E}_{fb}H_C}\right]
           \lesssim
        \left(\frac Rs\right)^2\frac{W}{a_s\sqrt{T_R}} .
 \qquad}                                                            \tag{5}
$$
这里 $f$ 始终是整个中环的均匀概率，$Z=0$ 时倒数可置为一。

事实上每条路都从第一片走到第二片，从首次走至距第一片 $\lfloor2R/3\rfloor$ 处往回，直到最后一次距第一片 $\lceil R/3\rceil$ 处，所经点都在中环。沿这一段可依距离取 $\gtrsim R/s$ 个中心，间距至少 $5s$，距两层环边均至少 $3s$。每个中心起直到首次离开半径 $s$ 之段，在某一坐标方向上覆盖 $s$ 个连续层。这些半径 $s$ 方块不相交。$h\cos\alpha$ 的磁化不增。故在这些方块上逐点应用 (3) 证明中的下界可得
$$
                         f(S)+Z\ge c(s/R)^2 a_s ,
$$
结合 (4) 即得 (5)。

如果另有 $W\lesssim a_R$，可取 $s$ 为 $R$ 的一个充分小固定比例，于是 (5) 右侧是 $O(T_R^{-1/2})$。这时有孔图上按 $fb$ 选簇的平均场接触量以及 (2) 中一条路的余磁化加权时间，都必须趋于无穷，且按任一 $o(\sqrt{T_R})$ 的阈值依概率超过该阈值。若只有 $W\lesssim a_R T_R^\xi$，取 $\xi/\Delta<\zeta<1/4$、$s=\lfloor R T_R^{-\zeta}\rfloor$ 也有幂次发散，前提是 $\xi<\Delta/4$。这里用了 $T_R\lesssim R$ 及 $a_s$ 正规变化。一般的[正边界上界](../arm/coarse.md)尚未给出这个小指数，(4) 自身则没有弱磁化要求。
