# 四枚大圈不共点和单轴配分的排序差

**研究推导，待复核。** 对[按任意子集添回时间](ledger.md)的磁极点图列，可使任意四枚含宏观新增边量的真空圈以趋于一的概率不共有格点。三枚以下仍可相交。由此可在单轴 Ising 配分的格不等式中将许多份不同的振幅逐点排序，只留下至多三份高于底值的表。若 W 成立，这强迫**零场**配分的对数排序差在一份概率有正下界的事件上趋于无穷。尚未取得与此矛盾的上界。

## 图列选择

固定有限 $N\ge3$，三维最近邻，取[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，假设 W 及可积二荷牛顿纪录。沿用[磁极点](../arrival/puncture.md#两份多项式)的 $J'=J+\tau\ell\ell^{\mathsf T},\ \tau=1-\delta,\ F=\sqrt\delta\,\ell$，各圈新增边量 $y_\gamma=\delta n_\gamma/\tau$。为控制整个周期盒上任意远的相交位置，本页选[由高温侧趋近的有限周期图](../../os/vector/fixed.md#从高温侧直接选取临界纯态)。选择任意 $\beta_j\uparrow\beta_*$，再取偶边长 $L_j\to\infty$ 使
$$
                      \chi_{L_j}(\beta_j)\le L_j^2 .
$$
该条件只用于本页的有限图近似，由每个 $\beta_j$ 的周期磁化率上界可以满足，不要求在临界周期盒本身成立。平移不变极限是同一临界态。先固定 $R,\delta$ 令 $j\to\infty$，再送 $R$、最后送 $\delta\downarrow0$。按此序列，[单轴磁平方的子集公式](ledger.md#设定和结论)用到的输入仍成立。确实初始磁窗和张量窗都是固定 $R$ 的局部读数，且本文只须用 $y_\gamma$ 版本。具体地，该页的 (3)–(4) 及其后的改色和单调夹逼直接适用。每个有限图的 $\ell$ 可重新归一至单轴方差一，它与使用热力学归一的比例趋一。

## 四枚大圈不共点

对任意固定 $\eta>0$，
$$
      \boxed{\qquad
         \Pr\{\exists i:\ \#\{\gamma:y_\gamma\ge\eta,\
                              T_i^\gamma>0\}\ge4\}\to0 .
           \qquad}                                                  \tag{1}
$$

先记 $z_i=s_i^1+\mathrm i s_i^2$。把 $I_i^\gamma=\mathbf1_{\{T_i^\gamma>0\}}$ 用在含新增边的圈。对每一点，按[不同圈上的新增边标记](ewens.md#每张有限图上的公式)各切一枚新增边，有
$$
 \begin{aligned}
      \mathbb E_{J'}\sum_{\gamma_1,\ldots,\gamma_4\ \mathrm{互异}}
                       \prod_{l=1}^4 y_{\gamma_l}I_i^{\gamma_l}
        &=\kappa^4\Pi_4\{i\text{ 在全部四条 } F,F\text{ 桥上}\}\\
        &\le C_N\langle z_i^2\bar z_F^2\rangle_{J'}^4 .
 \end{aligned}                                                      \tag{2}
$$
确实四重命中乘子为 $(A F)_i^8/A_{ii}^4$，$A=(\operatorname{diag}(m)-J')^{-1}$。如在[两桥同点接触](adaptive.md#同点接触的有限图上界)中，用初始平方半径 $r_i=1$ 的四次幂，在带真空配分的变换上求 $( -2\partial_{m_i})^4$，恰消去分母并给一个只依赖 $N$ 的常数。余下 $(A F)_i^8$ 由高斯列积分给 $\langle z_i^8\bar z_F^8\rangle_{J'}$ 的固定倍数，再用[同点多桥界 (1)](../symmetric/shared.md#一处四荷给出确切接触质量)。

有以下增边前的估计，常数允许依赖固定的 $\delta$，
$$
                \langle z_i^2\bar z_F^2\rangle_{J'}
                         \le C_{\delta,N}\langle z_i\bar z_\ell\rangle_J^2 .
                                                                    \tag{3}
$$
写 $m=z_\ell,\ U=s_\ell$。按共同旋转，给定 $U$ 后 $\mathbb E[s_i s_i^{\mathsf T}\mid U]$ 是单位阵和 $U U^{\mathsf T}$ 的线性组合。故对 $l\ge0$，
$$
    \langle z_i^2\bar m^2 |U|^{2l}\rangle_J
     = \frac{\mathbb E|\omega^1+\mathrm i\omega^2|^4}
              {\mathbb E|\omega^1+\mathrm i\omega^2|^{2l+4}}
              \langle z_i^2 m^l\bar m^{l+2}\rangle_J ,
$$
$\omega$ 为均匀单位方向。绝对方向矩为 $j!/(\kappa)_{\uparrow j}$（指数 $2j$），所以比值至多 $C_N(1+l)^{\kappa-1}$。固定负源 $\bar m$，由[平面荷稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)及逐次 Rayleigh 比较，
$$
         \langle z_i^2 m^l\bar m^{l+2}\rangle_J
              \le (l+2)!\,\langle z_i\bar m\rangle_J^2
                                          \langle m\bar m\rangle_J^l .
$$
具体地对每枚正标签给独立变量，固定同一反端源。在非负实点，把正变量逐个只留零次与一次，保留实稳定性，见[齐次多仿式的证明](../reconnect/exchange.md#全体标号的齐次多仿式)。任意部分微分后仍有两变量 Rayleigh 不等式，故在零处再加某一标签的比值至多为该标签单独的比值。相乘并还原反端阶乘即得上式。零系数可用正点极限处理。因 $\langle m\bar m\rangle_J=2$，将增边作用 $e^{\tau |U|^2/2}$ 展开后只须求和 $\tau^l$ 乘固定幂次多项式。配分比至少一，得 (3)。

## 远离磁窗的四次和

仍在增边以前，记 $G_L(x)=\langle z_0\bar z_x\rangle_J$，$G$ 为临界热力学核，$g_R=G(Re_1)$。有
$$
             \limsup_{j\to\infty}
                \sum_{|x|_\infty\ge R}G_{L_j}(x)^4\le C/R           \tag{4}
$$
（距离在周期格上取）。为证，周期红外界给非零频率 $\widehat G_L(k)\le C/|k|^2$，见[端点的红外估计](../../continuity/endpoint.md#周期盒的穿越)。零频率按上述选择也至多 $C L^2$。把 $|k|<1/R$ 的部分记为 $G_{\rm low}$，归一使逆变换带 $L^{-3}$。由有限群 Hausdorff–Young 及 Parseval，
$$
     \sum_x |G_{\rm low}(x)|^4
              \le\left(L^{-3}\sum_{|k|<1/R}
                        \widehat G_L(k)^{4/3}\right)^3
                       \lesssim L^{-1}+R^{-1},\qquad
           \sum_x |G_L(x)-G_{\rm low}(x)|^2\lesssim R .
$$
另有 $\|G_{\rm low}\|_\infty\lesssim L^{-1}+R^{-1}$。若 $|x|_\infty\ge R$，则 $0\le G_L(x)\le G_L(Re_1)$。确实沿最大坐标取转移矩阵，垂直平移是与转移交换的酉算子，在两插入层之间用 Hilbert–Schmidt 的 Cauchy 不等式可删去这一平移。轴值按转移的非负特征值展开，是 $\lambda^d\mu^{L-d}$ 的非负对称和，关于 $d$ 凸且关于 $L/2$ 对称，故在前一半不增。转移的正性直接由层间 $e^{\beta\sum s_i\cdot s_i'}$ 的幂级数给出，层内权两边各乘一半。先送 $j\to\infty$，由[临界上界](../../continuity/endpoint.md#定理)，远处的高频部分上确界上极限至多 $C/R$。以其平方乘上面的二阶和，得 (4)。

写 $b_i=\langle z_i\bar z_\ell\rangle_J$。在磁窗支撑的固定比例扩大盒内，有 $\sup b_i\lesssim\sqrt{g_R}$，由光滑窗高度和[普通增长 (1)](../twoplane/regular.md#结论)即可。盒外使各支撑点与 $i$ 的距离都至少 $R$，用轴值上界和 $\|\ell\|_1\lesssim 1/\sqrt{g_R}$ 得同一上界。以上均按先送体积取上极限理解。因此
$$
   \limsup_{j\to\infty}\sum_i b_i^8
       \lesssim R^3 g_R^4+
          g_R^2\|\ell\|_1^4
              \limsup_{j\to\infty}\sum_{|x|_\infty\ge R}G_L(x)^4
                    \lesssim 1/R .
$$
盒外一步用了卷积在四阶范数上的 Young 不等式。将此式与 (2)–(3) 结合，先固定 $\delta$ 送 $R$，对四枚互异圈及格点作并界即证 (1)。

## 振幅各自的磁源

取[单轴条件 Ising](ledger.md#设定和结论)的平方振幅 $A$，给定后只看该轴，置
$$
    Z(A;h)=2^{-|V|}\sum_{\sigma\in\{\pm1\}^V}
          \exp\left(\frac12\sum_{ij}J'_{ij}\sqrt{A_i A_j}
                                  \sigma_i\sigma_j
                           +h\sum_i F_i\sqrt{A_i}\sigma_i\right).
$$
对 $h\ge0$，$\log Z(A;h)$ 关于平方振幅满足格不等式，即在 $A,B$ 两表上，取并与交以后的和至少等于原来的和。确实对不同坐标的混合导数，由链式法则得到耦合及场上的磁单项式协方差，另有一份 $ij$ 边的一阶期望。各项系数非负，Griffiths 不等式给非负性。先在正开域内证明，再用连续性。$Z(A;h)/Z(A;0)$ 的各个 $h$ 次幂系数也随振幅不减，由同一个不等式。

按[子集结论 (2)](ledger.md#设定和结论)选取一批圈 $D$，其中入选概率的平方和紧。固定轴 $l$，未入选而属于该轴的平方振幅为 $A$、新增边总量为 $Y_l$。记 $T(S)=\sum_{\gamma\in S}T^\gamma$。则任意固定 $h\ge0$ 有
$$
     \sup_{S\subset D}\left|
          \log\frac{Z(A+T(S);h)}{Z(A+T(S);0)}
                 -\log\cosh\left(h\sqrt{2Y_l+2\sum_{\gamma\in S} y_\gamma}
                             \right)\right|\to0
                         \quad\text{依概率}.                       \tag{5}
$$
需要说明大次数的控制。给定任意非负振幅，零场铁磁 Ising 令 $M_A=\sum_i F_i\sqrt{A_i}\sigma_i$，则
$\mathbb E_A M_A^{2k}\le (2k-1)!!(\mathbb E_A M_A^2)^k$。直接给出逐腿证明。取定 $2k$ 个符号标签，展开一份带这些标签、一份无标签的 Ising 边副本。给定合并后的编号边副本表，合法的两色分配各自等权，第一色在标签位置具有相应奇偶性，第二色各点偶度。第一枚标签所在连通分量还含另一枚标签，因每个分量的标签数为偶数。对每个可能的第二枚标签，限制它与第一枚同分量，选一条只依赖合并表的连接路，交换这条路上的两色，就把该对标签移到第二色。同点时可用空路。放开同分量限制后，每一对的贡献由该对二点乘其余标签的矩上控。求和并按非负窗迭代，即得上述双阶乘。由子集公式，$\sup_S\mathbb E_{A+T(S)} M_{A+T(S)}^2$ 紧，因此这些级数在固定 $h$ 上可统一切掉高阶尾。对有限项用子集公式全部偶矩，再由 $Z(A;h)/Z(A;0)\ge1$ 取对数，得 (5)。

## 零场配分的对数排序差发散

取 $m=16$，令 $D$ 恰为全部 $1\le y_\gamma\le 1.01$ 的圈，故入选概率平方和紧，满足[子集公式的假设 (1)](ledger.md#设定和结论)。以下看事件
$$
           E=\left\{\#D=m,\quad\sum_{\gamma\notin D}y_\gamma<1/100
                                                      \right\}.
$$
在 $E$ 上任意编号这些圈，记 $T_j$ 为各圈时间表。固定第一色，$A$ 为所有未入选的第一色时间。对 $A+T_1,\ldots,A+T_m$ 逐格从大到小排序，记所得 $m$ 份表为 $B_1,\ldots,B_m$。置
$$
        D_0=\sum_{j=1}^m\log Z(B_j;0)
                               -\sum_{j=1}^m\log Z(A+T_j;0).
$$
有
$$
         \boxed{\quad \liminf\Pr(E)>0,\qquad
              \Pr(E,\ D_0\le K)\to0
                         \quad\text{对任意固定有限 }K .
               \quad}                                               \tag{6}
$$

先看概率。由[新增边分拆](ewens.md#按总数分组)以及初始 $X=\sum y_\gamma$ 趋于形状 $\kappa$、率一的 Gamma 变量，降序的 $y_\gamma$ 在 $\ell^1$ 中收敛到强度 $\kappa e^{-x}dx/x$ 的降序 Poisson 表。可直接如下核对。取该极限表，除以总长得到与总长独立的 $\mathrm{PD}(0,\kappa)$ 分割，见[单点分拆](../plateau/site.md#一个抽样分拆)。按此分割独立抽 $n$ 个编号，其同类分拆就是所需 Ewens 律。令 $n$ 独立于分割、取初始新增边总数的律。$d_0n$ 趋于上述 Gamma 律且 $n\to\infty$ 依概率，故经验频率按 $\ell^1$ 趋于分割本身，先保留有限项再用总和一即可。降序排列不增该距离。故得所称收敛。极限可以要求区间 $(1,1.01)$ 恰有 $m$ 枚点、某个充分小的 $\epsilon$ 以上没有其余点，且 $\epsilon$ 以下的长度和小于 $1/100$。前两件事的概率严格正，最后一件独立且由一次均值可有正概率。整个要求可限制到 $\ell^1$ 的开集，给出第一式。

再按固定的两两比较排序网络操作，一次把两表换成逐格最大值和最小值。每一次都由格不等式使固定 $h\ge0$ 的对数配分之和不减。故
$$
       D_0\ge
            \sum_j\log\frac{Z(A+T_j;h)}{Z(A+T_j;0)}
                 -\sum_j\log\frac{Z(B_j;h)}{Z(B_j;0)} .
$$
由 (1)，除去概率趋零的事件，每个点至多被三枚所选圈覆盖，因此 $B_4,\ldots,B_m$ 全是 $A$。前面三份都逐点不超过 $A+T(D)$，其磁源比由单调性用全表支付。现在在 $E$ 上用 (5) 及 $z-\log 2\le\log\cosh z\le z$ 对 $z\ge0$，得
$$
     D_0\ge h\left[
             16\sqrt2-3\sqrt{2(16\cdot1.01+0.01)}
                         -13\sqrt{0.02}\right]-16\log2-o_{\Pr}(1).
$$
方括号严格大于三。对每个 $K$ 只需先取一个充分大的固定 $h$，再取极限，便得 (6)。未要求磁极点沿格距有任何定量收敛率。

这个必要条件针对含秩一增边的单轴 Ising 配分，在所选的**高温侧有限图逼近**上使用。排序保留每个格点上全部数值的多重集，但可改变不同格点间的配对。本页仍未排除这种改变造成的未归一对数配分差发散。
