# 平移辅助镜面后对一胞的全部起点作检验

**研究推导，待复核。** 三维临界自由 XY，取 W 和[对数幂下界](power.md)中的 $G,g_s,X_s,A_s,D_s$。本页在一次改图行和下界之后，用得到的硬命中估计再次推导行和下界。需要保留起点窗的空间平方和。以下 $L$ 为大整数，$b=\lceil\log_2 L\rceil$，$1\le P\le L$，假设
$$
                   D_{2^i}\le P\qquad (0\le i\le L).
                                                                    \tag{1}
$$
固定 $R=2^L$，$w$ 为[改图行和](shell.md)所用支于 $Q_{KR}$ 的非负窗。取原始边强至多为临界值的任意有限最近邻图，再任意削弱半径，带腿核记为 $F$，$m=Fw$。取一个二进半径 $s=2^j$，
$$
                \sqrt L\le j\le L/512 .
$$
令 $B$ 为边长 $s/64$ 的格胞，中心在 $Q_{(K+1)R}$。给定 $\mu\ge0$ 支于 $B$，置
$$
  \sigma=\sum_x\mu_x,\quad h=F\mu,\quad
  Q(B)=\left(\frac{\sum_{y\in B+Q_s} h_y^2}{s^3 A_s^2}\right)^{1/2},
       \qquad \nu(B)=\mu^{\mathsf T}m/\sqrt{A_R}.
$$
则对每个固定 $D>0$，有
$$
        \boxed{\quad
          \nu(B)^2
           \lesssim_{K,D}
               b^4\frac{P^4 D_s}{j}\,\sigma Q(B)
                  +L^{-D}\sigma^2 .
        \quad}                                                       \tag{2}
$$
这里 $Q(B)$ 的行平方是把同胞所有起点先求和再平方。无论初始边是否完整，右侧的 $\sigma$ 还可换成 $\sum_x p_x^2\mu_x$，见文末。

## 一组平移的辅助面

按齐次性先取 $\sigma=1$。以下先在**无端因子**版本证明 (2)，即 $p=1$ 而边可任意削弱。最后另作一次处理。

以胞心为原点。取随机中心 $a$ 在 $Q_{s/128}$ 内均匀，取半径 $s/8$ 的格盒。六面各用两份独立的局部折叠，正侧向内，沿 $\mu\to w$ 的普通桥作首次失败。所有起点到各面距离均与 $s$ 可比。终点位于盒内的路径总质量至多 $C X_s/\sqrt{R^3 X_R}$，除以 $\sqrt{A_R}$ 后是 $C X_s/X_R$，由[两尺度估计](../../infrared/scale.md#结论与临界点)中的 $X_R\gtrsim R$ 及 $X_s\lesssim s^2$ 可忽略至任意 $L$ 负幂。其余路径必有首次失败。

给定充分大的固定数 $D_0$，取 $L^{-D_0}\le\delta\le1/128$。离致停面小于 $\delta s$ 的浅停按[浅层差分](../../large-charge/foldcharge.md#浅层用差分)计。将原图放大到临界值，首段对起点按 $\mu$ 求和后至多 $C A_s (d+1)/s$，尾段至多 $C_K\sqrt{A_R}$。深度 $d$ 的致停均值为 $g_{2d}$。按 (1)，$g_t\lesssim\sqrt P (1+t)^{-3/2}$ 于 $t\le 2s$。故浅部质量除以 $\sqrt{A_R}$ 后至多
$$
                C_K s A_s\sum_{d<\delta s}(1+d)g_{2d}
                        \lesssim_K \sqrt{P D_s}\sqrt\delta .        \tag{3}
$$

按致停编号，每个深停只要求普通桥硬命中一份独立触面集。可取**整个**该随机盒中距所用面至少 $\delta s$ 的触面点集，记作 $S$。条件于确定的辅助盒平移 $a$，$S$ 的律为未平移同一几何下点集的平移，先在平移后的相应反射盒计算，再送该盒穷竭。其支撑在 $Q_{s/4}$ 内。所以下文对每一份 $S$ 均可先选未平移的样本，再均匀平移。用 $\overline{\mathbb E}$ 表先固定所有尺度取反射盒期望上极限，包括平移平均。令
$$
            n_s=s^3 A_s\sqrt{P/D_s}\,\delta^{-1/2}.
$$
有
$$
  \overline{\mathbb E}|S|\lesssim n_s,\qquad
  \overline{\mathbb E} C_{\mathcal J}(S)
              \lesssim_{D_0} n_s\,\frac{P^3 b}{j}.                  \tag{4}
$$
这里 $\mathcal J$ 用[分段证明](power.md#一份真空的深部容量)的构造，在局部二进指标 $j$ 上选 $\lceil\sqrt j\rceil,8192\lceil\sqrt j\rceil,\ldots$ 这些段，到 $2J\le j/2048$ 为止。可用 $\mathcal R\cap[J,2J)$ 中所有下降纪录。由 (1) 和[折叠下界 (11)](../../sector/fold.md)有 $c/\sqrt P\lesssim 2^{3i/2} g_{2^i}\lesssim\sqrt P$，故每个长 $64b$ 的整块中仍有下降纪录，提供至少 $cJ/b$ 个指标。全部振幅上界可用同一个 $P$，即
$$
     k_1=1,\qquad k_{8\cdot2^i}=\frac1{X_{2^i}P^3},\qquad
             \mathcal J_{xy}=\sum_u k_u\mathbf1_{\{|x-y|\le u\}} .
$$
第一式由 $O(s^2)$ 个点一层、权 $C g_{2d}$ 求和。第二式用同一计数与原证明的段门槛 $c J/(P^3 b)$，$j$ 与深度 $\delta s$ 的对数可比，局部试验的加性误差幂次可任意固定。取该幂次充分大，因 $j\ge\sqrt L$，所有幂次误差均可吸收。这里 $s$ 自身无需是下降纪录，条件试验的外端不要求轴值下界。核系数满足[稀疏权的比较 (5)](power.md#只查选中的行和)，$\Lambda_u=C(1+\sqrt{D_u}P^{3/2})$。对 $S$ 作确定平移不改变容量。

## 远端与近端

取 $D_1$ 充分大，以下所有可调的多项式误差均可依赖 $D_0,D_1$。置
$$
           q=Q(B)+L^{-D_1},\qquad
           v=\sqrt{A_s}\left(
                   \frac{\mu}{q A_s}+\frac w{\sqrt{A_R}}\right).
$$
由 $F\le G$ 逐项、(1) 逐壳求和和 $D_s\gtrsim1/P$，有 $q\le C L^C$。$v$ 只作为改图命中估计的非负测试，记 $m^0=Fv$。在 $Q_{s/2}$，
$$
       \sum_y (m_y^0)^2\lesssim_K s^3 A_s .
                                                                    \tag{5}
$$
这是 $Q(B)$ 的定义和 $Fw\lesssim_K\sqrt{A_R}$ 的直接结果。由于均匀平移，任何固定点被 $S$ 选中的概率在盒上极限中至多 $C n_s/s^3$。先排除 $m_y^0>L^{D_2}\sqrt{A_s}$ 的点，$D_2$ 可固定充分大。原混合桥 $\mu\to w$ 经这些点的期望质量除以 $\sqrt{A_R}$ 至多
$$
       C_K\,\frac{n_s}{s^3}
                  \sum_{y:\,m_y^0>L^{D_2}\sqrt{A_s}} h_y
             \lesssim_K n_s A_s\,q L^{-D_2},
$$
和限于 $Q_{s/4}$。这里用普通桥单访和 $h_y\le q\sqrt{A_s}m_y^0$，再用 (5)。因 $n_s A_s=\sqrt{P D_s}/\sqrt\delta$ 是多项式量，该项可忽略。保留点记作 $S_0$。

在 $O(2^{j/2048})$ 的微小距离内，$v$ 中的 $\mu$ 部分可能具有原子。取 $l_*=2^{\lfloor j/64\rfloor}$，置
$$
             h_y^*=\sum_{|z-y|\le l_*} F_{yz}\mu_z .
$$
有 $\sum_y h_y^*\le X_{l_*}$。所以对每个固定 $D_3>0$，
$$
      \overline{\mathbb E}
        \sum_{y\in S_0}m_y^0\,\frac{h_y^*}{q\sqrt{A_s}}
             \lesssim \frac{n_s}{{s^3}} L^{D_2} X_{l_*}/q
             \le L^{-D_3}                                           \tag{6}
$$
在充分大的 $L$ 成立。最后用 $n_s/s^3\lesssim L^C s^{-3/2}$、$X_{l_*}\lesssim s^{1/32}$。此处先排除过高位置，因而原子不需付自身平方的代价。

## 加权行和的空间平均

给定改图及所选的 $S$，对 $S_0$ 运行[分档删圈](erase.md)。任一终态的进一步削弱核记为 $\widetilde F$，$m'=\widetilde Fv$。在[随机图的对偶估计](random.md#对偶的确定性电荷)取 $\mu'_y=\mathbf1_{S_0}(y)m'_y$，改用
$$
        \nu'_y=\mu'_y\big(m'_y-h_y^*/(q\sqrt{A_s})\big)_+/\sqrt{A_s}.
$$
按 (6)，只须控制这一截断。确实删去局部 $\mu$ 项后剩余响应至少为括号正部。以下使用 $u$ 表本页稀疏核的尺度，$C$ 为边长 $u/64$ 的小胞，$u=1$ 时为单点。对 $u>1$，在[共同短壳 (3)](random.md#一个格胞共用的短壳)中令 $l=u/8$。将 $\mu$ 的远端扩大到全部距胞心大于 $32l$ 的端点即可，因为 $32l+\operatorname{diam}C<l_*$。$w$ 的近端只用其逐点上界，除以 $\sqrt{A_R}$ 后至多 $1/X_R$。故所引证明的近端项允许直接放大。长腿尾段的上界仍取 $m^0_z$，因为原始图此时就是给定的 $F$。对 $u=1$ 直接用 $m^0$。

此处 $m^0$ 没有逐点四阶矩假设。用以下平移平均代替。令 $V_C$ 为所引证明的短壳系数平方、除以 $u^3 A_s$ 再加一。每个 $u$ 的格胞网独立作一个均匀格距平移。则
$$
          \mathbb E_{\rm grid}
                 \sum_{C:\,C\cap Q_{s/4}\ne\varnothing} V_C
                         \lesssim_K (s/u)^3.                        \tag{7}
$$
为证，回看[共同短壳的长腿系数](random.md#一个格胞共用的短壳)。每个 $c_{Cz}$ 由 $\sqrt{A_s}$ 的固定倍数和附近 $m^0_y$ 的非负线性组合上界，组合系数和有统一上界。确实在局部折叠上先将所有短段放大到全临界图，只留下长腿尾段 $m^0_y$，把这些尾段全换成一时正好用[移动面求和](row.md#移动面取平均)及 $\Lambda_u$ 的定义。对给定的 $z$ 相对胞心位置，系数仅依赖相对坐标，辅助盒可随胞心平移，所用 $y$ 与胞心距离为 $O(u)$。故平方后由 Cauchy–Schwarz，求和所有可能胞心的系数平方至多 $C(s^3 A_s+\sum_{Q_{s/2}}(m_y^0)^2)$。每胞仅有 $O(u^3)$ 个相对位置，每个可能胞心被网格选中的概率为 $O(u^{-3})$。由 (5) 即得 (7)。

取整个 $S$ 的均衡测度 $\lambda$，包括初步排除的点。此测度可以先在未平移形状上取，再随辅助盒平移。对给定格胞 $C$，令 $C^+$ 为同层邻胞的并，如[确定性电荷](random.md#对偶的确定性电荷)。在给定未平移形状后，
$$
    \mathbb E_a \lambda(C^+)^2
        \lesssim (u/s)^3
              \sum_{|x-y|\le 4u}\lambda_x\lambda_y .
$$
因为一对点能同时落在 $C^+$ 的平移量至多 $C' u^3$ 种。右边最后的近对和不依赖平移。又有 $\sum_{|x-y|\le4u}\lambda_x\lambda_y\lesssim\sum_{|x-y|\le u}\lambda_x\lambda_y$，逐胞用 Cauchy–Schwarz 得到。由网格与辅助盒平移独立，将[随机对偶 (6)](random.md#对偶的确定性电荷)的右端费用记为
$$
              W_*=\sum_u k_u\sum_C V_C\lambda(C^+)^2 ,
$$
只需计算与 $Q_{s/4}$ 相交的胞。由 (7) 再求和 $u$，得到
$$
                     \overline{\mathbb E} W_*
                      \lesssim_K \overline{\mathbb E} C_{\mathcal J}(S).
                                                                    \tag{8}
$$
此处可用包含 $S_0$ 的整个 $S$，因为在 $S_0$ 上仍有 $\mathcal J\lambda\ge1$。每一套网格均给命中上界，最后才平均。

## 收费与选择浅层宽度

有 $\overline{\mathbb E}\big[A_s\sum_{x,y\in S} A_{1\vee|x-y|}\big]\le L^{C(D_0)}$。沿用[原始双访估计](power.md#将容量用于普通桥)，深度至少 $\delta s$，跨面核至多 $C\delta^{-3}A_s$，逐壳求和至多 $C L P$。还可由 (4) 控制 $A_s |S|$。所以除去概率至多 $L^{-D_3}$ 的事件后，$S_0$ 上初始 $M_0=\sum_{S_0}(m_y^0)^2$ 与 $Z_0=\sum_{x,y\in S_0}m_x^0 m_y^0 A_{1\vee |x-y|}$ 都在 $L$ 的固定幂以内，用到 $m_y^0\le L^{D_2}\sqrt{A_s}$ 于 $S_0$。相同例外处理可令 (6) 内部和小于任意预先指定的 $L$ 负幂。例外在原混合桥上处理，除以 $\sqrt{A_R}$ 后质量有统一上界。

其余样本上，[随机图 (6)–(7)](random.md#只对已给定初始图用一次确定性命中界)的证明适用于上面的 $\nu'$。具体地，$M'=\sum_{S_0}(m'_y)^2$ 高于固定负幂门槛时，取 (6) 内部和小于门槛的一半，于是 $\nu'(S_0)\ge M'/(2\sqrt{A_s})$。同样有 $(M')^2\lesssim M_0(\mu')^{\mathsf T}\widetilde F\mu'$，故对数因子至多为 $O(b)$。在分档收尾取足够小的负幂门槛，得到 $v$ 同窗的命中量至多
$$
                          C A_s W_* b^3+L^{-D_3}.
$$
恢复混合桥并除以 $\sqrt{A_R}$ 时，只需再乘 $q$，由 $v$ 二次型的交叉项。合并 (3)、(4)、(8)，先固定 $D_1,D_2,D_3$ 充分大，可得
$$
          \nu(B)\lesssim_{K,D_0}
               \sqrt{P D_s}
               \left(\sqrt\delta+
                  \frac{P^3 b^4 Q(B)}{j\sqrt\delta}\right)+L^{-D_0}.
$$
把 $\delta$ 取为 $P^3 b^4 Q(B)/j$ 在 $[L^{-D_0},1/128]$ 的截断。超过上端时用 $\nu(B)\lesssim_K1$ 及 $P D_s\gtrsim1$，低于下端时多付 $C\sqrt{P D_s} L^{-D_0/2}$。取 $D_0>D+5$ 得 (2)。

## 带腿核

最后回到任意半径 $p$。保留原始不带腿核 $G^{pJp}$，将起点源改为 $p\mu$、远端改为 $pw$，但先从每一枚起点走第一步。零步贡献除以 $\sqrt{A_R}$ 至多 $\sum_x q_x\mu_x/X_R$，其中 $q_x=p_x^2$。新起点源可取
$$
          \eta_y=p_y\sum_{x\sim y}\tfrac{J_{xy}}{2}q_x\mu_x,
            \qquad \sum_y\eta_y\lesssim\sum_x q_x\mu_x .
$$
原响应至多为零步与新源响应之和。对 $h'=G^{pJp}\eta$，有 $p_z h'_z\lesssim h_z$。确实每一条 $xy$ 边都有
$$
       G^{pJp}_{xz}\ge G^{pJp}_{xy}G^{pJp}_{yz}
                    \ge c\,p_xp_y J_{xy}G^{pJp}_{yz},
$$
由[单访乘积](../../switch/background.md#定理)及单边下界。对 $h'_z$ 从 $z$ 走第一步得
$$
     h'_z\le \eta_z+C\sum_{v\sim z}p_v h'_v
                       \le\eta_z+C'\sum_{v\sim z}h_v.
$$
又 $\sum_z\eta_z^2\lesssim\sum_{x\in B}(q_x\mu_x)^2\le\sum_{x\in B}h_x^2$。无端因子的证明中可使起点支撑扩至 $B+Q_1$，而只对 $B+Q_{\lfloor 3s/4\rfloor}$ 计算 $h'$ 平方和，因实际只使用 $Q_{s/2}$ 中的 (5)。故新 $Q(B)$ 至多为原值的常数倍，完成所称加强式。
