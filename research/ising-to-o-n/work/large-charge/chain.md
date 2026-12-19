# 有限长交替插入与平稳贯穿迹的到访

取题设自由柱、$\beta=\beta_\chi$、$T=\mathcal T_R=\max_{j\le R}\mathcal T_j\ge2$、$p=\lfloor T\rfloor$。在[平稳双流](trajectory.md)中红蓝净荷分别为 $p,0$，沿差方向配对。对确定的 $S\subset B_R$，$a=|S|$，令 $\mu(S)$ 为到访第零层 $S$ 至少一次的不同贯穿迹数的期望除以 $p$。[真空跨层估计](fraction.md)给出了 $\mu(S)\le C\sqrt{a/R}$。这里证明在 $1\le a\le R$ 时
$$
 \boxed{\displaystyle
 \mu(S)\le C\left[
     \frac aR\log\frac{2R}a+
     \left(\frac aR\right)^{2/3}\left(\frac{\log(2p)}p\right)^{1/3}
                      \right].}                                      \tag{1}
$$
尤其 $\mu(S)\le C(a/R)^{2/3}$，当 $a\ge R/p$ 时有 $\mu(S)\le C(a/R)\log(2R/a)$。常数只取决于模型。若 $a=0$ 或 $a>R$，直接用零或一。先固定截面和荷取长柱极限。

主要改动是把[张量交替估计](tensor.md)限制在有限长柱内。外端的固定边界磁化允许把所需交替次数压到 $\lceil p/k\rceil$，每个插入有 $k$ 条同号腿。这个步骤只需长柱中的局部算子估计，不需给一荷能量加下界。

## 固定边界的部分配对

在有限自由图上给各点加非负场 $b_z\cos\theta_z$。写 $G_0$ 为同图无场点积，$m(x)=\langle z_x\rangle_b$。正负各若干标号腿，允许重合，位置分别为 $x_i,y_j$。有
$$
 0\le\left\langle\prod_i z_{x_i}\prod_j\bar z_{y_j}\right\rangle_b
 \le\prod_i\left(m(x_i)^2+\sum_jG_0(x_i,y_j)\right)^{1/2}
    \prod_j\left(m(y_j)^2+\sum_iG_0(x_i,y_j)\right)^{1/2}.                \tag{2}
$$
先对正负腿的所有部分匹配求和，每对付出 $G_0$，未匹配的每条腿付出该点的 $m$。说明这个和给出上界。取一个正腿 $x$，记其他腿的乘积为 $F$，$F_{\hat j}$ 为删去负腿 $j$ 后的乘积。则
$$
 \langle z_x F\rangle_b
 \le m(x)\langle F\rangle_b+
       \sum_j G_0(x,y_j)\langle F_{\hat j}\rangle_b .                  \tag{3}
$$
沿用[非对称源展开 (3)](taper.md)，这里只用对称正场。具体地，把当前正腿放在 $z$，在指数展开中均匀选择一个同点负半边。若选普通边则走到另一端，若选外场负腿或某个指定的负腿 $j$ 即停止。用积分 $\int_0^1 u^{d-1}\,du=1/d$ 记选择概率，其中 $d$ 是含所选正腿在内的正半边数。若此外有 $l$ 条未选的指定腿留在 $z$，则跳步或停在外场时，剩余普通与外场半边数为 $2d-2-l$。将接触 $z$ 的普通耦合和场乘 $\sqrt u$，另付 $u^{l/2}$。若停在指定腿 $j$，剩余普通与场半边数为 $2d-1-l$，额外因子为 $u^{(l-1)/2}$。特别是为同一指定终点 $y_j$ 展开时，跳步因子至多为只保留这一个终点时的因子。各步跳出或停在场时另乘被取走的当前普通边或场的系数，未归一化积分按剩余参数继续。每个有限阶数终止，求和合法。

终点处余下的指定腿期望由角荷 Ginibre 单调性至多为原图上的相应期望。丢去多余的 $u$ 幂，停在外场的总权至多为单点展开 $m(x)$。停在给定 $j$ 的总权还可把场去掉。事实上对沿途一起削弱的参数 $(\widetilde J,\widetilde b)$，有
$$
 \frac{Z(\widetilde J,\widetilde b)}{Z(J,b)}
 \le\frac{Z(\widetilde J,0)}{Z(J,0)},
$$
因为归一于零场的场展开各项由 Ginibre 单调性控制。故此时总权至多为零场两点展开 $G_0(x,y_j)$。这证明 (3)。迭代并对只余负腿时取共轭，得到部分匹配和。

将每个匹配的每条边权在两侧各分平方根，未匹配的一侧保留全额 $m$，在匹配和上用一次 Cauchy–Schwarz。每侧的平方和去掉对面各标号至多使用一次的限制，只会增大，恰得 (2)。

## 只迭代有限个交替周期

记 $P=K_R/\lambda_0$。令 $r\ge4,\ 1\le k\le p$。在归一传递 $[-r,r]$ 中的时间 $-1,0,1$ 插入总共 $k$ 个同号单位腿，得到算子 $U$。无论它们的横向位置如何，均有
$$
 \boxed{\displaystyle
 \|U\|^2\le \left[C\,\frac{k}{r}\log\frac{2p}{k}\right]^k
                 }                       \tag{4}
$$
这里要求 $r\lceil p/k\rceil\le C_0 R$，常数可依赖固定的 $C_0$。

令 $n=\lceil p/k\rceil$。考虑 $(U^*U)^n$ 的两端角固定核。其间有 $2n$ 组交替共轭的插入，组心相距 $2r$，首尾两组距最近端面 $r$。按[任意边界角的对齐比较](../ising-ii/annulus/twist.md)，其绝对值至多为原无插入核 $P^{4rn}$ 乘对齐端面时的归一插入期望。把固定端面化为邻层上的实正场，应用 (2)。

第 $j$ 组记 $d_j=\min(j,2n+1-j)$。组内各点距两端均至少 $rd_j-1$。由 Ginibre 增边并加固定边界，其单点磁化不超过外部固定的半径 $\lfloor rd_j/4\rfloor$ 全格盒的中心磁化。故
$$
 m(x)^2\le C_{C_0}\frac{p}{rd_j}.
$$
这里用[全体积一臂界 (5)](../os/vector/twist.md)、纪录性及全格 $X_l\le C l^2$。若需用到超过 $R$ 的盒，先将半径截为 $R$，因 $rd_j\le C_0 R$ 只损失固定倍数。有限多个小半径使用 $m\le1$。同一组的腿同号，异号腿只可能在其他组。由增边至全格和[临界坐标比较](../infrared/scale.md)，每条腿看到的异号点积行和至多为 $C(k/r)\log(2n)$。由于 $p\le nk$，(2) 给出整段核的上界
$$
 P^{4rn}(\omega,\omega')
 \prod_{j=1}^{2n}
  \left[C\,\frac{k}{r}\log(2n)\frac n{d_j}\right]^{k/2}.
$$
核 $P^{4rn}$ 非负，范数为一，且 $\prod_{j=1}^{2n} n/d_j=(n^n/n!)^2\le e^{2n}$。利用 $\|(U^*U)^n\|=\|U\|^{2n}$ 并取 $n$ 次根得到 (4)。

## 在进入边中点作双层切换

时间层距为 $h$，$2r\le h\le R$，$r\ge4$。在一条贯穿迹上分别选取时间 $0,h$ 两层 $S$ 内的一次访问。按正向轨迹次序，第零层在前者记为正序，另一种为反序。令 $J^\pm$ 为有相应次序访问对的不同迹数，$J$ 为两层都到访的不同迹数。故 $J\le J^++J^-$。只要 $r\le C_0 kR/p$，就有
$$
 \mathbb E\binom{J^\pm}{k}
 \le e^{C rp/R+C k}
       \left[\frac{C a^2}{rh}\log\frac{2p}{k}\right]^k .              \tag{5}
$$

说明切换和计数。按[两层同时反转](spread.md)先在有限柱的 $p,0$ 两份流上操作。每条选中的迹取一对相应次序的访问，允许所有重访。按[边中点切换 (7)](trajectory.md)，在两个所选进入边的中点之间反转该迹的差方向 $D$，不变动原方向 $A$ 和无向配对。两种次序分别处理。输出中恰有每组 $k$ 条跨副本边，每个标记处 $D$ 两半同向，一组都指向格点，另一组都指向中点。每个跨副本边在一端对应红色、另一端对应蓝色，它们贡献的两个物理相位符号相反。每组在各单份积分中均是同号的 $k$ 个单位腿，位置与指定层相差至多一步。按无向配对由左端向右端恢复贯穿迹，跨副本标记直接可读，故输入与所选访问均已确定。

固定每组各类标记的重数。每类由所标普通边及 $A$ 方向指定，因该组 $D$ 的两个半边号已知，每组至多 $12a$ 类。求和时普通边分母为各自的剩余重数阶乘，同一类 $b$ 个标记另付 $(\beta/2)^b/b!$。这直接来自将同一普通边的编号分派给各类和未标部分的多项式系数。无向配对求和后仍是独立的两份物理积分，舍去不符合逆操作的记录只需取上界。故每组对重数求和至多给 $(6\beta a)^k/k!$。

令 $E_j=\log(\lambda_0/\lambda_j)$。红色份的两组局部算子各用 (4)，中间 $h-2r$ 步用荷 $p\mp k$ 的扇区范数。按[双层反转的首投影相消](spread.md)，固定 $R,p,r,h$ 送端点趋远后所需的额外指数因子为
$$
 \exp\{4rE_p+(h-2r)(E_p-E_{p\mp k})\}\le e^{C rp/R+C k}.
$$
这里用[纪录上的边际界](proof.md) $d_p\le C/R$、凸性和 $E_p\le Cp/R$。蓝色份保留两组的全部真空收缩。由[复 Wick 比较](../loop/overlap.md)及时间距至少 $h-2$，贡献至多为 $k!(C/h)^k$。两组重数求和及 $k!\ge(k/e)^k$ 现在给出 (5)。有限柱到平稳柱的极限同[任意到访](spread.md)，用两侧再生割局部判定到访。

## 阶乘矩的取阶

只需考虑 $h\ge\max(a,16)$。取
$$
 k=\left\lceil \frac{pa^2}{hR}\right\rceil,\qquad
 r=\max\left\{4,\left\lfloor\frac14\min(h,kR/p)\right\rfloor\right\}.
$$
因 $a\le h\le R$，$1\le k\le p$。又 $p\le CR$ 由均摊实角得出，因此 $r\le C kR/p$，$r\lceil p/k\rceil\le C_0 R$，且 $2r\le h$。对整数 $j\ge0$ 有 $(j-k+1)_+^k\le k!\binom jk$。应用 Jensen 和 (5)，
$$
 \frac{\mathbb E J}p\le
 \frac{2(k-1)}p+C\frac{a^2 k}{p r h}\log\frac{2p}{k}
 \le C\frac{a^2}{hR}\log\frac{2hR}{a^2}
        +C\frac{a^2\log(2p)}{p h^2}.                                 \tag{6}
$$
末步使用 $k/(pr)\le C(1/R+1/(ph))$。第一项中的 $k-1$ 保留到取阶后才估计，故 $k=1$ 时不会产生 $1/p$ 的常数误差。

在 $0,\ldots,R$ 层对每条迹的到访层数作平方求和，按[到访比例证明](fraction.md)由平稳性有
$$
 \mu(S)^2\le \frac{\mu(S)}{R+1}
       + \frac2{R+1}\sum_{h=1}^R\frac{\mathbb E J_{0,h}}p .
$$
每个层距还可用 $\mathbb E J_{0,h}/p\le \mu(S)$。故对 $h<\max(a,16)$ 用此界，对其余层距用 (6) 第一项加上第二项与 $\mu(S)$ 的较小值。由 $\sum_{h\ge1}\min(u,v/h^2)\le C\sqrt{uv}$ 得
$$
 \mu(S)^2\le C\frac{a\mu(S)}R
       +C\frac{a^2}{R^2}\log^2\frac{2R}a
       +C\frac aR\sqrt{\frac{\mu(S)\log(2p)}p}.
$$
逐项吸收即得 (1)。这一证明没有对一条迹在不同层之间的到访作独立假设。最后一项来自短时间间隔，尚未证明能以同一方法把它删去。
