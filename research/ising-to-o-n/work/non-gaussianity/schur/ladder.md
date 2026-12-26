# 固定一对割点的分层下界

**研究推导，待复核。** 沿用[内部有向核](../splice/bulk.md#有向核与权)的 $\mathcal M,q,a,\nu_{q,a}$ 及 $A_{q,a}$。在三维最近邻球面模型的偶周期磁化率端点取指定周期极限态，先取柱长，再取横截面，最后按 $3/2<\rho<2$ 的宽二荷纪录取 $R$。不需 W。以下取正的非零辅助窗 $h$，意为非负光滑窗且不恒为零，距割正定标距离。$t\ge0$ 固定。$\mathcal M_a$ 是 $\mathcal M$ 在固定整数 $a$ 上的部分。

令 $i,j$ 为预定的右侧第一层两点，$d=2+\operatorname{dist}(i,j)\le R^{1/20}$，距离是切向格路距离。记 $\ell=2$ 当 $N=3,4$，其余固定有限 $N\ge5$ 取 $\ell=3$。对 $M\ge1$，一致于 $0\le v\le v_0$，
$$
   \boxed{\qquad
   \mathcal M_a\{A_{q,a}(i,j)\le e^{-M}\}
       \ \lesssim_{a,t,h}\ \sqrt{\frac{(\log d)^\ell}{M}} .
   \qquad}                                                        \tag{1}
$$
含割记录的式子都取热力学上极限。若 $(\log d)^\ell=o(\log R)$，则在全 $\mathcal M$ 下，任取固定 $\eta>0$，两个方向的核均至少为 $R^{-\eta}$，所失质量趋零。每份记录再对 $a$ 取条件平均也一样。此处比[任意常数倍对数距离](../splice/route.md)允许更大的距离，但尾界弱，尚不能对多项式数目的候选对同时使用。

## 中心割以后的条件二阶矩

先在向右再过一层的中心割上作估计。窗 $h$ 反射到右侧以后的记号见[移到下一道中心割](../splice/bulk.md#传到下一道中心割)，以下 $w=h_2$。用
$$
 B^{[a]}=B_c(|z_w|^{2a}),\qquad
 dP_a=(B^{[a]})^2\,d\lambda,\qquad
 A^c(x,y)=B_c(|z_w|^{2a}z_x\bar z_y)/B^{[a]} .
$$
表限总荷零，$P_a$ 未作概率归一。$\theta$ 表空间反射，置
$$
 U=z_x\bar z_y,\quad U'=\bar z_{\theta x} z_{\theta y},\qquad
 T=|z_w|^{2a}|z_{\theta w}|^{2a}.
$$
在中心割第一层记深度一。令 $x,y$ 深度介于 $D$ 和 $4d$，沿同一格轴相距 $1\le r\le D$。写 $G(b)=\langle z_0\bar z_b\rangle,\ g_r=G(re_1)$。直接粘回两半，得到
$$
     \int (A^c-g_r)^2\,dP_a
              =\langle (U-g_r)(U'-g_r)T\rangle .                   \tag{2}
$$
此处按热力学极限书写，有限柱上先用未取极限的右端，固定 $R$ 时均为有界的有限支撑插入。

零场下 $\langle U U'\rangle\le(g_r+g_D)^2$，由[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)和轴向上界。对 $N=3,4$，还有 $\langle U U'\rangle\le g_r^2+g_D^2$，因为[实配对](../../os/vector/cluster.md#振幅单调差与正链权)只留下两个异号匹配，每种指定配对可用两个不同颜色表示，由异轴负相关逐项上控。每对异号的收缩是二，恰将单轴二点变成 $G$。

说明怎样对固定 $a$ 把 $T$ 移出。下文 $C(F)$ 表一份标签乘积 $F$ 的零场均值，允许磁窗。任取一份平衡积 $F$，$L=z_x\bar z_y$ 或其反射共轭，$B=|z_b|^2$，其中 $b=w,\theta w$ 之一。写 $L=z_u\bar z_v$。由同一三角，
$$
 \left|\sqrt{C(FLB)C(F)}-\sqrt{C(FL)C(FB)}\right|
       \le\sqrt{C(Fz_u\bar z_b)C(F\bar z_v z_b)} .                 \tag{3}
$$
上述标签不等式允许对每条腿取各自非负窗。可为每条窗腿另添一个顶点，以 $\epsilon$ 倍窗权连到原图。该点上的单标签积掉该自旋后，首项为 $\epsilon/N$ 倍对应的窗腿。将每项除以公共因子后送 $\epsilon$ 到零即得。

取 $F$ 为 $T$ 的任意若干对，也允许再含 $L$ 以外的另一对局部标签。则 (3) 右侧两个因子各为 $O_a(\sqrt{g_R})$。事实上用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)与真空反复交换，按全部异号配对的二点乘积上界，常数只依赖总次数。局部腿总数为奇数，至少一条配到磁窗。由[宽纪录处普通轴值](../twoplane/regular.md#结论)，单条这样的边至多 $C\sqrt{g_R}$，其余磁窗间二点有界。于是在 (3) 左侧两根号相加后乘回，所得乘积之差也是 $O_a(\sqrt{g_R})$。

$F$ 只有磁窗对时有 $C(F)\gtrsim_{a,h}1$。确实 $\langle |z_w|^2\rangle\gtrsim_h1$，由宽纪录的盒内二点和及窗正处的一座小盒。反射正性给 $\langle |z_w|^2 |z_{\theta w}|^2\rangle\ge\langle |z_w|^2\rangle^2$，而所有固定阶矩一致有界，故两者同时离零有正概率下界。依次添入各对 $B$，(3) 给 $C(FL)=C(F)g_r+O_a(\sqrt{g_R})$。也用
$$
             g_r\gtrsim (1+r)^{-2},\qquad
             g_D/g_r\lesssim r/D .                                \tag{4}
$$
前者由[切面收缩判据](../../continuity/cut.md#切面)和磁化率发散，后者是[单点反射估计 (6)](../../continuity/prediction.md#逐点的尺度比较)。特别 $g_R\lesssim R^{-1}$。因此 $F$ 再含另一对局部标签时，仍有 $C(F)\gtrsim_{a,h}g_r$。在 (3) 的乘积之差中除以 $C(F)C(FB)$，每次添入 $B$ 时 $C(FL)/C(F)$ 改变至多 $O_a(\sqrt{g_R}/g_r^2)$。合并单对估计和 $\langle UU'\rangle\lesssim g_r^2$，得到
$$
   \langle UU'T\rangle=\langle UU'\rangle\langle T\rangle
                            +O_a(\sqrt{g_R}/g_r^2).
$$
故令 $\kappa=2$ 当 $N=3,4$，其余取 $\kappa=1$，由 (2) 得
$$
   P_a\{A^c(x,y)<g_r/2\}
      \lesssim_a (r/D)^\kappa + \sqrt{g_R}/g_r^4
      \lesssim_a (r/D)^\kappa .                                    \tag{5}
$$
最后用了 $r\le D\le4d$ 和 $d\le R^{1/20}$。小 $R$ 可调常数。

## 只细分低于阈值的段

在上述深度先走一条轴向长 $r\le D$ 的段。若 $A^c$ 不小于 $g_r/2$，停。否则在中点分成近等长的两段，各自按同一规则处理。长一时无条件停。由[三点接段 (1)](../splice/route.md#平衡背景下的接段)，每次分段给 $-\log A^c$ 的上界增加四。第 $n$ 层被查到的子段数的积分至多
$$
                        C_a\,2^n 2^{-n\kappa}.
$$
确实除了首层，每个被查子段的父段必低于阈值，故只需对该层全部可能父段用 (5)，不要求父子事件独立。于是查到的总段数积分至多 $C_a(\log d)^{2-\kappa}$。

达到阈值的子段费用由 (4) 至多 $C\log d$。一次格步也可按此标准截断，只付积分有界的额外费用。具体地，由[格路下界 (2) 和指数截断 (4)](../splice/route.md)得
$$
              P_a\{\log^- A^c(u,v)>s\}\le C_a e^{-cs}
                  \qquad(u\sim v),\qquad
              \log^- x=\max(0,-\log x).
$$
该证明在 $P_a$ 原样可用，粘回后只多出固定阶 $T$，用磁窗的矩界即可。取截断常数足够大，全部 $O(d)$ 个候选单步超出 $C\log d$ 的正部积分和至多常数，故不需对被选中的单步另作条件估计。合并可得一整段的 $\log^-$ 积分至多 $C_a(\log d)^{3-\kappa}$。

从第一层一点走到深度 $d$，每次将深度加倍，最后一步可短些。在深度 $d$ 沿两根切向坐标轴走到另一点的投影，再以同样的分段走回第一层。合计 $O(\log d)$ 段，每段都适用上一估计。再次接段，得到
$$
      \int \log^- A^c(i',j')\,dP_a
                      \ \lesssim_a\ (\log d)^{4-\kappa}.            \tag{6}
$$
其中 $i',j'$ 是 $i,j$ 沿法向向内一步后所在的新中心割第一层。

## 转回原割

两条 $i,i'$ 与 $j',j$ 的单步在 $\mathcal M_a$ 下有相同指数尾。用三点接段只须再控 $A_{q,a}(i',j')$。由[相邻两割的正转移](../splice/carry.md#同时读出两类能量)，这个比值是给定原记录及 $a$ 后 $A^c(i',j')$ 的条件均值。此处两枚插入都在新割以后，对应转移不变。故用非负凸截断函数及 Jensen 后，
$$
   \mathcal M_a\{A_{q,a}(i',j')\le e^{-s}\}
     \le \frac{1}{1-e^{-s/2}}
            \int_{\{A^c(i',j')\le e^{-s/2}\}}
                      H_c(h_1)c_a B^{[a]}\,d\lambda \qquad(s>0).
$$
这里精确取尾时用的凸函数为 $(1-e^{s/2}x)_+$。对右端用一次 Cauchy，$\|H_c(h_1)\|_2\lesssim_t1$，再用 (6) 和 Markov，即得 (1)。

最后，$\|\mathcal M_a\|\le C_t c_a(C\max(1,a))^a$，由两半粘回及磁窗次高斯矩，故可先截 $a$ 再用 (1)。若对 $a$ 先作条件平均，取同一凸截断函数再用一次 Jensen，得到相同的趋零结论。
