# 固定四枚端窗腿，覆盖全部可积二荷纪录

**研究推导，待复核。** 固定有限整数 $N\ge3$，取[周期磁化率阈值、热力学极限及场单位](../energy/README.md#模型和极限)。下文把[访问集合的信息下界](../scales/interval.md#结论)推广到全部可积二荷纪录。只用一个覆盖端窗及观测盒的较大窗的四点亏损，不假设 W 或排除纯接触协方差子列，也不用[两种轴值的联合增长条件](../energy/growth.md#结论)。关键是把四枚相同的磁窗腿放入稳定多项式的常数项。这样二次项只有一对格点腿可以互连。

## 结果

记 $z=s^1+\mathrm i s^2$，$g_r=\nu(z_0\bar z_{re_1})$，$b_r^2=\nu(z_0^2\bar z_{re_1}^2)$，$g=g_R$，$b=b_R$。假设有一列趋于无穷的二进 $R$ 满足
$$
        b_l\le C b (R/l)^\rho\quad(1\le l\le R),\qquad 1<\rho<3/2.
                                                                    \tag{1}
$$
特别是 $p=\limsup\log_R(R^3 b_R)>3/2$ 时，取 $3-p<\rho<3/2$、$\rho>1$，沿 $R^\rho b_R$ 的向上二进纪录即可，二进之间用轴向不增。

取[真桥相遇](../meeting/critical.md#在同一侧放好两端)的子列、固定非负端窗 $f$ 和分离盒 $I$。$f$ 在每张图上按单色 $s^1$ 方差一归一。令 $D$ 为[较大固定窗](../scales/groups.md#范围和结论)在 $\nu$ 中的单色四点亏损 $1-\nu(M^4)/3$，$M$ 经标准差归一。$\Pi_2$ 为同图指定两条 $f\to f$ 桥的未归一测度，$Q$ 为归一律，$P$ 为单桥概率律的独立乘积。写 $D_a$ 为第 $a$ 条桥在 $RI$ 内的访问集合，$S_h$ 是[盒平均相遇](../scales/groups.md#范围和结论)，$S=S_{1/R}$。固定 $R$ 后取依赖 $R$ 的充分大偶周期体积。

存在常数 $c,\xi>0$，在 $D$ 充分小时，有仅用 $D_1,D_2$ 判定的事件 $E$ 使
$$
 \boxed{\qquad P(E)\lesssim D^\xi,\qquad Q(E)\ge c,\qquad
       I_Q(D_1;D_2)\ge c\log(1/D)-C .\qquad}                         \tag{2}
$$
可取 $E=\{S_h-S>c_0\}$，$h$ 为 $(D+R^{-1})^{1/16}$ 向上取到二进数。特别在 W 下，(1) 足以推出[配分增益的两种下界 (6)、(7)](../scales/interval.md#同图增益的剩余量)。现有证明没有给出与之冲突的上界。

## 可允许的常数项

取两组编号 $i,k$ 和 $j,l$，都在 $RI$，可有重合。前一组用颜色 $u=e_1+\mathrm i e_2$，后一组用 $v=e_1-\mathrm i e_2$，格点腿分别记 $P_a$。端窗腿记 $Y=(e_1+\mathrm i e_3)\cdot s_f$。每一颜色的双线性自积为零，$u\cdot v=2$，端窗颜色与另外两种的内积均为一。取原四个编号的子表 $J$，允许在某些编号上再放一根同色腿，$m$ 为计入重复后的总腿数，$q$ 为加倍的编号数。定义
$$
   F_0(J)=\left\langle Y^m\prod_{a\in J}P_a\right\rangle,\qquad
   F_1(J)=\left\langle Y^{m-2}\prod_{a\in J}P_a\right\rangle
                                 \quad(m\ge2\text{ 时定义后式}).
$$
两者均为非负。第一式中各格点腿只与端窗互配，故
$$
      F_0(J)=2^{-m}\left\langle \bar z_f^m\prod_{a\in J}z_a\right\rangle
                  \lesssim g^{(m-2q)/2} b^q .                       \tag{3}
$$
确实除以 $m!$ 后的纯荷矩是 $\langle\exp(\bar z_f+z_t)\rangle$ 在 $t=0$ 的同号偏导，按[负相关](../../reconnect/pin.md#钉点后的同号源)可分组上控。每个单编号的一根腿付 $G_{af}=\langle z_a\bar z_f\rangle\lesssim\sqrt g$，同一编号的两根合在一起付 $\langle z_a^2\bar z_f^2\rangle\lesssim b$，后者由[单桥一访](../scales/border.md#任意阶局部时间与正平均)及切口恒等式。下文常数只须控制有限阶。

在无限态中，除去至多 $C D R^{12}$ 张原位置表，能保证对原来四个编号的每个**未加倍**子表
$$
                     F_0(J)\gtrsim g^{m/2} .                         \tag{4}
$$
下界传回充分大的周期图可统一减半。为证此事，先注意在选定几何下 $G_{af}\gtrsim\sqrt g$。可以在[四盒的选取](../meeting/critical.md#在同一侧放好两端)中使端窗在一座对观测盒有固定轴向位移的小盒上有正底，用[轴点邻域下界](../../twoplane/average.md#从近端换到一座可平均的盒)和固定倍率倍增。具体地，端窗未归一时可在原端窗上加一枚靠近该轴点的固定光滑小窗，仍与 $I$ 留正空带。一访未归一分子是正项和，方差仍与 $R^6g$ 可比，原有一访下界保持。

令 $a$ 表 $RI$ 上各点等权 $1/(R^3\sqrt g)$ 的窗。$a,f$ 都被按方差归一的较大窗乘固定常数支配。对 $m=4$，所有位置表的亏损
$$
      \prod_{x\in J} G_{xf}
             -\left\langle\bar z_f^4\prod_{x\in J}z_x\right\rangle/4!
$$
逐项非负。乘四份 $a$ 的权求和，得到
$A^4-\langle z_a^4\bar z_f^4\rangle/4!$，$A=G_{af}\asymp1$。此量为 $O(D)$。确实 $\langle e^{t z_a+\bar z_f}\rangle$ 是非负系数、零点在非正实轴的多项式的局部一致极限，见[同号源的证明](../../reconnect/pin.md#钉点后的同号源)。在多项式逼近中按常数项归一，按一次系数的单位缩放变量。第 $m$ 阶导数就是抽取 $m$ 次不重复的概率，故四阶亏损至多是二阶亏损的六倍，见[质量比证明](../../plateau/score.md#有限图不等式)。取极限，二阶亏损为 $1-\langle z_a^2\bar z_f^2\rangle/(2A^2)=O(D)$，由[两对变量的正性 (1)](../../summable/average.md#两对变量的正性)。这给出违反全表下界的表数。部分表下界直接由全表下界和 (3) 所用的同号偏导分组上控得到。

## 只留一对格点腿互连

取两座小盒的中心距为 $r/R$，$r>16hR$。$i,k$ 在第一座盒，$j,l$ 在第二座。固定 $\rho<\lambda<3/2$，设 $L=(R/r)^\lambda$。对满足 (4) 的表，有
$$
       F_1(J)\lesssim L\,g^{(m-2q)/2} b^q
                  \qquad(2\le m\le6,\ 0\le q\le2).                  \tag{5}
$$
这里允许任意少于四个的原编号。每个格点腿若只计一个编号，其代价是 $\sqrt g$，若整个编号加倍则共付 $b$。额外只付一次 $L$，与添加多少个普通编号无关。

先看三类基本表。

* 两个单编号时，由[同指数的普通增长](../../discovery/tilt/leg.md#普通点的高阶预测和差分)及轴向支配，异组至多 $C g L$，同组为零。
* 一个加倍编号和一个单编号时，同组为零。异组须有一条腿在两地之间互连，另一条去窗。将窗腿颜色换成与加倍位置共轭的色只增不减。由[近远端 (3)](../../twoplane/regular.md#结论)，包络指数取 $2$，近腿距为 $\asymp r$，远腿与根相隔 $\asymp R$，逐点至多 $C b L g$。用 $\sum f\lesssim1/\sqrt g$ 即得。
* 两个加倍编号时，同组为零。异组的 $F_1=\langle P_i^2 P_j^2Y^2\rangle$ 恰为单桥二访时间矩的固定倍数。由[矩阵切口 (1)](../../tensor/cut.md#原格点恒等式)，两枚标记中若有一枚在余图即为零，或余下单张量均值为零，或两枚都在余图而端色自积为零。两枚都在桥上时，任一次序的颜色因子为 $2$。用[逐对时间界 (2)](../scales/border.md#结论)，对数幂吸收到 $\lambda-\rho$，给 $C b^2 L$。

还有同一加倍编号独居的 $m=2$ 表，其值为零。

为从基本表递推，先记四枚可选腿的一般比较。对任意偶数枚固定腿乘积 $B$，$c=\langle B\rangle>0$，四枚可选腿 $A_1,\ldots,A_4$，有
$$
 c\left\langle B\prod_{a=1}^4 A_a\right\rangle
   \lesssim\sum_{\{ij\}\sqcup\{kl\}}
       \langle B A_i A_j\rangle \langle B A_k A_l\rangle .           \tag{6}
$$
这里全用上述三种颜色和非负空间权。给每根可选腿非负权 $x_a$、$\prod x_a=1$，由[稳定多项式 (3)](../../nullcone/diagram.md#复颜色与两个可选次数)左边至多 $(\sum_{i<j} x_i x_j\langle B A_i A_j\rangle)^2/4$。三种互补对内的权积均为一，并可独立优化，因 $x_1x_2,x_1x_3,x_1x_4$ 可取任意正数。每一对按几何平均平衡，再用 Cauchy 即得 (6)，零值由取下确界处理。

对非基本表选出三枚格点腿，含每个加倍编号的一枚，其余由单编号补上。若 $q=2$，非基本表至少还有一个单编号，若 $q=1$ 则至少还有两个单编号，故均可选。将这三枚连同一枚窗腿作为 (6) 的可选腿，所余的 $B$ 恰为 $m-3$ 枚未加倍格点腿和同数窗腿。故 $c\gtrsim g^{(m-3)/2}$。每个乘积一项为 $F_0$，另一项为 $F_1$。与所选窗腿同组的那枚格点腿若原为单编号，$F_0/c\lesssim\sqrt g$；若来自加倍编号，则 $F_0/c\lesssim b/\sqrt g$，均由 (3)。另一项正是从 $J$ 删掉这一枚格点腿后的 $F_1$。两种比值分别等于恢复这枚腿时 (5) 中权重的变化量的常数倍。归纳即得 (5)。


## 两条桥的四枚标记

在 (6) 中固定四个不同编号各自的一根 $P_a$，以及四根 $Y$。可选腿为四个编号各自的第二根 $P_a$。由 (4)，$c\gtrsim g^2$，由 (5) 每一项的两个因子各至多 $C L g b^2$。所以
$$
          \left\langle P_i^2P_k^2 P_j^2P_l^2 Y^4\right\rangle
                                      \lesssim L^2 b^4 .
$$
下文只用四个位置互异时的结论。由[十二腿切口](../scales/groups.md#再固定四枚腿)及[把时间换成访问](../scales/ordinary.md#去掉时间并对位置求和)，令 $I_i^a=\mathbf1_{\{i\in D_a\}}$，得
$$
         \int I_i^1 I_j^1 I_k^2 I_l^2\,d\Pi_2
                         \lesssim b^4 (R/r)^{2\lambda}.               \tag{7}
$$
这里原四个编号各有两根，固定磁腿数为四，端色自积为零。两条桥各穿过两个指定位置的颜色权恒正，其余配对非负。

## 截去一小部分近对以后

取 $n=R^3$，$\kappa=N/2$。按两格左下角所在的宏观 $h$ 盒划分，写 $i\sim_h k$ 表示在同一盒。对固定充分小的 $\eta>0$，设
$$
      Z_h=\frac{1}{h^3 n^2(\kappa+1)^2 b^2}
        \sum_{\substack{i\sim_h k\\ |i-k|_\infty\ge\eta h R}}
                  I_i^1 I_k^2 .
$$
$S_h$ 对应不加距离限制。所有相容的 $h$ 且 $\eta hR\ge1$ 都有
$$
 \boxed{\quad
    \int(S_h-Z_h)d\Pi_2\lesssim \eta^3,\qquad
    \int Z_h^2 d\Pi_2\lesssim_\eta 1+h^{-6-4\rho}D .
       \quad}                                                       \tag{8}
$$
第一式是[一桥一枚同号切口 (6)](../scales/groups.md#盒平均和例外表)给出的 $\int I_i^1 I_k^2 d\Pi_2\lesssim b^2$ 及点数估计。第二式中两座 $h$ 盒中心距离不超过 $16h$ 的部分直接使用同文 (5)、(6) 后的近邻求和。具体说，单桥归一访问质量 $L_a(U)=\sum_{i\in RU} I_i^a/[n(\kappa+1)b]$ 满足 $\|L_a(U)\|_{L^p(\Pi_2)}\lesssim_p h^{3-\rho}$，$U$ 为任一 $h$ 盒。除去任意高次幂小的例外概率，所有 $L_a(U)\le h^{3-\rho-\epsilon}$，$\epsilon>0$ 充分小。好集上每个 $h^{-3}L_1(U)L_2(U)$ 有界，其和积分有界，近邻数有限。坏集上用 $S_h\le h^{-3}L_1(I)L_2(I)$ 和 Cauchy。

两盒相远时，四点最小距离至少 $\eta hR$。满足 (4) 的表按 $r$ 的二进档相加，表数至多 $C R^3 r^3(hR)^6$。代 (7)，求和费用为 $\sum_r(r/R)^{3-2\lambda}\lesssim1$。其余至多 $CDR^{12}$ 张表，每张仍可用十二腿左侧的常数倍上控。隔着端窗空带作反射 Cauchy，四个磁窗的反射范数有界，另一侧范数平方含八枚无迹张量，间距至少 $c\eta hR$，按[混色点界 (1)](../../symmetric/chart.md#点上的界)至多 $C_\eta b^8 h^{-8\rho}$。乘归一系数给 (8)。

## 定量信息及给定第一条桥的版本

记 $\Pi_2$ 质量为 $1-d$，则 $d\lesssim D$，由大窗支配和[同窗单调性](../../summable/average.md#两对变量的正性)，先固定 $R$ 取充分大体积。置 $u=D+R^{-1}$，取前述 $h$。由[独立近似及接触损失 (3)、多份桥 (5)](../meeting/sets.md#把停留时间换成访问指示)，有 $\gamma>0$，
$$
   \|S_h-S\|_{L^2(P)}\lesssim h^\gamma,\qquad
   \int S\,d\Pi_2\le (1-\delta)a_R,\qquad
   \int S_h\,d\Pi_2\ge a_R-C/M-o(1),
       \qquad a_R=\mathbb E_P S\asymp1,
$$
其中 $\delta=1/(\kappa+1)$，最后一式对固定大 $M$ 用 $k=\lceil u^{-1/4}\rceil$ 份桥，$h^{-3}(1/k+k\sqrt d)=o(1)$。小量取 $u\to0$。由 (8)，先选大 $M$、小 $\eta$，得
$$
       \mathbb E_Q(Z_h-S)\ge 4c_0>0,\qquad \mathbb E_Q Z_h^2\le C .
                                                                    \tag{9}
$$
这是因为 $6+4\rho<12<16$。特别 $\{S_h-S>c_0\}$ 在 $Q$ 下有正底，在 $P$ 下至多 $C u^{\gamma/8}$。由[分辨率选择](../scales/interval.md#选择分辨率)末段，$D\gtrsim R^{-12}$，两份同图边缘的乘积与 $P$ 的变差至多 $C\sqrt d$。改写 $u$ 的幂为 $D$ 的幂，压到这个二值事件计相对熵即得 (2)，同一事件亦满足该文 (6)、(7) 的证明所需全部条件。

还有以下同时成立的版本。记第一条完整桥为 $\omega$，$Q_\omega$ 是给定该桥的第二桥概率，$\mu$ 是原图单桥概率。置 $p_i=\mu(i\in D_1)$，$r_i=Q_\omega(i\in D_2)$，$\bar p_C,\bar r_C$ 是两者在 $h$ 盒 $C$ 内的逐格平均。假设沿所选列 $D\to0$。有一批 $\mu$ 概率及 $Q$ 第一边缘概率均有正下界的旧桥，在每条这样的桥上，
$$
 \boxed{\begin{gathered}
        Q_\omega(E_\omega)\ge c,\qquad
        \mu(E_\omega)\lesssim D^{\xi/2},\\
        \#\{i\in D_1:\ p_i\ge cb,\ r_i\le(1-c)p_i,\
              |\bar r_{C_i}-p_i|+|\bar p_{C_i}-p_i|\le\varepsilon_R b\}
                       \ge c n b,\qquad \varepsilon_R\to0 .
 \end{gathered}}                                                   \tag{10}
$$
这里 $E_\omega$ 是将 $E$ 的第一份访问集合固定为旧桥所报集合后的截面，$C_i$ 含 $i$。即使只向第二条桥询问访问集合，条件相对熵仍至少为 $c'\log(1/D)-C'$，并且逐点抑制和盒平均的恢复发生在同一批旧桥上。

事实上由 (9)、条件 Jensen 和 Markov，在一批第一边缘概率有正下界的 $\omega$ 上，
$$
      \mathbb E_{Q_\omega}(Z_h-S)\ge2c_0,\qquad
      \mathbb E_{Q_\omega} Z_h^2\le C' .
$$
先对条件均值的正部用二阶矩，再取大 $C'$ 删除坏集即可。这给 $Q_\omega(E_\omega)$ 的下界。对 $\mu(E_\omega)$ 则用 (2) 及 Markov，删去 $\mu$ 概率趋零的旧桥。下文还可删去若干这样的集合，因第一边缘与 $\mu$ 的变差趋零。

为用 $p_i$ 替代条件盒平均，先证在第一边缘下
$$
     (nb^2)^{-1}\sum_{i\in D_1}
       \big(|\bar r_{C_i}-\bar p_{C_i}|+|\bar p_{C_i}-p_i|\big)
                     \longrightarrow0\quad\text{依概率}.             \tag{11}
$$
第二项在 $\mu$ 下取期望，用 $p_i\lesssim b$ 和
$\mathbb E_P(S-S_h)=\sum_{i\in RI}(\bar p_{C_i}-p_i)^2/[n(\kappa+1)^2b^2]\lesssim h^\gamma$，再换回第一边缘。第一项按 $L_1(C)\le h^{3-\rho-\epsilon}$ 的好集求和，至多
$$
          C h^{-\rho-\epsilon}\frac1{nb}
                            \sum_C\left|\sum_{i\in RC}(r_i-p_i)\right|.
$$
由[余图预测 (7)](../energy/many.md#自适应选择小盒与实际访问预测)中归一边缘的版本，期望至多
$C h^{-\rho-\epsilon}(d^{1/6}h^{-\rho/2}(1+\log(1/h))^A+b+\sqrt d)$。
由 $b\lesssim R^{-1}$、$3\rho/32<1/6$，取充分小的 $\epsilon$ 得 (11)。

由于 $Z_h\le S_h$，所选旧桥上
$$
       \sum_{i\in D_1}(\bar r_{C_i}-r_i)
         = n(\kappa+1)^2 b^2\,\mathbb E_{Q_\omega}(S_h-S)
             \ge 2c_0 n(\kappa+1)^2 b^2 .
$$
按 (11) 可把 $\bar r_{C_i}$ 换成 $p_i$，损失 $o(nb^2)$，并使 (10) 中盒平均条件失败的已访点数为 $o(nb)$，只需选 $\varepsilon_R$ 充分慢地下降。另由总量的一阶矩，可取固定大常数使 $|D_1|\le C'' nb$ 仍留下固定正概率。每点的正差至多 $C b$，故至少 $c nb$ 个满足盒条件的点有 $p_i-r_i\ge c b$。减小常数即得 (10)。

(10) 仍允许第二条桥用同一小盒内的其它点补偿逐点压低。这里控制了这批旧桥和条件稀有事件的概率，没有得到禁止这种空间补偿的费用上界。
