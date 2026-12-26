# 极点尺度余图中没有两块瓶颈

**研究推导，待复核。** 取三维最近邻单位球面、零场、固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度[偶周期热力学极限](../../continuity/sphere.md)。下文是 W 反设下的必要结论，且只沿[可积二荷纪录](../continuation/link/README.md#余图和压力的主线)，即某一 $1<\rho<3/2$ 下有 $b_l\lesssim b_R(R/l)^\rho$ 对 $l\le R$ 一致成立。这里 $b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，$z=s^1+\mathrm i s^2$。沿取得磁链核 $G$ 和常数 $\alpha$ 的共同子列工作。所有试验均可在每个 $R$ 充分大的偶周期图上进行。

## 分割和混合

在立方体 $D$ 上以正主磁窗 $U$ 的单轴方差为一。记 $d$ 为[该窗四阶亏损](../largefield/remainder.md#图与记号)，$\tau=\sqrt d\to0$。以 $s\in J$ 参数化场强 $t=\sqrt{s/\tau}$，$J$ 是任一固定正紧区间。按 $\mathcal B_s$ 读完全部场桥的真实步列和停留，令 $a$ 为扣完实际时间的余表。在余图上新抽一条 $U\to U$ 普通桥，记两端联合概率为 $\gamma$，共同边缘为 $\pi$，转移为 $P_i(j)=\gamma(i,j)/\pi_i$，只用 $\pi$ 的支撑。以下三项均允许随 $R$ 选取 $s\in J$。

1. 任取 $0<\epsilon<1/2$，有
   $$
     \boxed{\quad
       \lim_{\delta\downarrow0}\limsup_R\sup_{s\in J}
          \Pr_{\mathcal B_s}\!\left\{\exists S,\quad
             \epsilon\le\pi(S)\le1-\epsilon,\
                         \gamma(S,S^c)\le\delta\right\}=0 .
     \quad}                                                        \tag{1}
   $$
   割 $S$ 可以依赖全部旧桥资料。
2. 在自身取样下，$\kappa(i,j)=\gamma(i,j)/(\pi_i\pi_j)$ 紧，即
   $$
         \lim_{M\to\infty}\limsup_R\sup_{s\in J}
           \mathbb E_{\mathcal B_s}\gamma\{\kappa>M\}=0 .            \tag{2}
   $$
3. 迭代同一张余表的端点转移后，全部条件行与平稳律的平均总变差趋零，
   $$
      \boxed{\quad
          \lim_{k\to\infty}\limsup_R\sup_{s\in J}
                 \mathbb E_{\mathcal B_s}
                   \sum_i\pi_i\|(P^k)_i-\pi\|_{\rm TV}=0 .
      \quad}                                                       \tag{3}
   $$
   此处迭代时不再扣桥。因而对任意可看旧表及起点的有界终点试验都得到同样的混合结论。

在[实际标签试验](../largefield/delay.md#设定及结论)中，由此还可任意交换固定多个正荷、负荷和实色标签的位置，代价在参数积分的总变差中趋零。该条结论对任意正交分块成若干实轴或复平面成立。

## 撤去两块事件

$N=3$ 可用[初图投影迁移 (7)](../harmonic/lift.md#排除两块与全耦合压力)。以下取 $N\ge4$。若 (1) 不成立，取 $\delta_R\to0$、一列参数 $s_R\in J$ 及一列图，使存在此割的事件 $A_R$ 有概率至少 $p_0>0$。固定这些参数。按旧桥与余图零场自旋联合抽样，取垂直于原场方向的横向平面。其实际两坐标的整个无条件边缘与[原图在该场下的横向边缘](../duplicate/field.md#额外的零方向)相同。确实在读完第四轴的场桥后，横向腿不能接到场端，仍作普通配对。由有界自旋的所有矩即可认同。下文的反射步骤只在无条件边缘上用。

令 $u\downarrow0$ 沿[短距再定标](../harmonic/lift.md#短距再定标)的一列，并取 $c_u=G(ue_1)$，则
$$
        G(u x)/c_u\longrightarrow G_*(x)>0
$$
在穿孔空间局部一致和局部二次均值都成立，且 $G(ux)/c_u\le \max(1,|x|^{-\rho'})$ 对某个 $\rho'<3/2$ 成立。在 $D$ 中心坐标面的固定内片上取 $n$ 个互异中心 $o_j$，允许依赖 $n$。取固定有限族实光滑紧支窗，支撑各在严格正侧或负侧。记 $\mathcal X_{j,R,u}$ 为[两块经验律](../largefield/saturate.md#结论)的全部读数，在中心 $o_j$ 用半径 $u$，复磁与复二荷分别再除以 $\sqrt{c_u}$ 与 $c_u$。

对任意有界 Lipschitz 实函数 $F$，写
$$
     A_{n,R,u}=n^{-1}\sum_{j=1}^n F(\mathcal X_{j,R,u}),
 \qquad a_*=\mathbb E F\left(
   \left(\mathcal Z_1(w),\
      \alpha\sum_{d=1}^2 {:}\mathcal Z_d^2{:}(w)\right)_w\right),
$$
$\mathcal Z_1,\mathcal Z_2$ 为独立圆复高斯场，协方差 $G_*$。由[分离小窗的独立性](../duplicate/law.md)，固定 $n$ 时
$$
       \limsup_{u\downarrow0}\limsup_R
              \operatorname{Var}(A_{n,R,u})\le \|F\|_\infty^2/n .
$$
只需要两两独立，不要求每个中心有同一极限律。由上述经验律，
$$
 \limsup_{n\to\infty}\limsup_{u\downarrow0}\limsup_R
             \mathbb E[\mathbf1_{A_R}|A_{n,R,u}-a_*|]=0.
$$
关键是将这两个估计用于同一个平均。由
$$
 p_0|\mathbb E A_{n,R,u}-a_*|
 \le\mathbb E[\mathbf1_{A_R}|A_{n,R,u}-a_*|]
                   +\sqrt{\operatorname{Var}(A_{n,R,u})},
$$
均匀随机选择一个中心时，原场的无条件联合律按三次极限收敛到上式两份平方的律。没有在 $A_R$ 上假设两侧条件独立。

将复磁场乘 $\sqrt2$ 取实部得 $Y=Y_1$，将复二荷取实部得
$$
        D_{11-22}=\frac\alpha2\sum_{d=1}^2
                       ({:Y_d^2:}-{:N_d^2:}),
$$
其中 $Y_1,Y_2,N_1,N_2$ 独立，均为核 $G_*$ 的实高斯场。此律与[极点场的单侧预测 (1)](../harmonic/mirror.md#短距的两份平方)矛盾。为说明极限次序，固定 $n,u$ 先在可数稠密窗族取联合聚点。对每一中心使用该不等式并取平均。再沿 $u$ 的上述子列取极限，由局部平方收敛传递正规序磁平方。所需张量二阶矩以[平均二荷上界 (2)](../harmonic/sharp.md#结论)控制，均与中心个数无关。最后令 $n$ 趋于无穷时，左侧张量的一次矩仍一致可积，磁平方用同一核的有限窗逼近。故极限仍满足单侧预测。由所引证明，已经有一个有限窗有界非负测试使上述双副本联合律违反不等式。这证明 (1)。

## 从一对的密度到多步转移

重述 (2) 怎样适用于全部分量。对任意固定非负光滑内支钟 $w$，[一访的有限图不等式](../overlap/density.md#任意有限图的一访问法)给
$$
 \gamma\{\kappa>M\}\le\widehat\mu_a\{S_w\le1/\lambda\}
                          +\lambda\sqrt{K_a(w)/M},\quad\lambda>0,
$$
$\widehat\mu_a$ 为余图新桥概率，$S_w$ 是该桥的定标占用，$K_a(w)$ 为该余图的定标二荷二阶矩。第二项取期望只须[局部能量 (3)](../harmonic/energy.md#结论)，固定 $w,\lambda$ 后令 $M\to\infty$。第一项的平均按[主窗上的短时间](../largefield/append.md#端点落在小集合上的概率)，先用余图方差和单桥变差回初图，再以 $w$ 从下逼近主窗盒指示，最后令 $\lambda\to\infty$。上述输入均可对任意 $s_R\in J$ 使用。三分量直接用[端点密度](../overlap/density.md)。

为证 (3)，用 $\langle\cdot,\cdot\rangle_\pi$ 表边缘下的内积。$P$ 是非负自伴收缩，因 $\gamma$ 是协方差的对角合同。对固定 $M\ge1$ 取
$$
       f_i(j)=\min(\kappa(i,j),M),\qquad
       u_i=P^k f_i,\qquad
       \mathcal E(u)=\langle u,(I-P)u\rangle_\pi .
$$
有 $0\le u_i\le M$，且由谱定理，
$$
      \mathcal E(u_i)\le
          \sup_{0\le x\le1}(1-x)x^{2k}\,\|f_i\|_2^2
                           \le M/(2k+1).
$$
由 (1)，$\sup_i\operatorname{Var}_\pi u_i$ 在先送 $R$ 再送 $k$ 的次序下依概率趋零。事实上若某行方差超过 $\eta>0$，取两枚独立的 $\pi$ 点，其值差至少 $\sqrt\eta$ 的概率至少 $\eta/M^2$。故存在一段仅依赖 $\eta,M$ 的正长度的水平区间，每个阈值使两侧质量都有固定正底。这里可在 $[0,M]$ 取间距小于 $\sqrt\eta/4$ 的网格再用鸽巢。将这些割的跨越量沿全部水平积分，得 $\sum_{j,l}\gamma(j,l)|u_i(j)-u_i(l)|/2\le\sqrt{\mathcal E(u_i)/2}$，与 (1) 冲突。

相对于 $\pi$，$(P^{k+1})_i$ 的密度为 $P^k\kappa(i,\cdot)$。所以
$$
 \sum_i\pi_i\|(P^{k+1})_i-\pi\|_{\rm TV}
       \le \gamma\{\kappa>M\}
                      +\tfrac12\sup_i\sqrt{\operatorname{Var}_\pi u_i}.
$$
先固定 $M$ 用有界收敛，再用 (2)，得到 (3)。

由[原转移到行重叠](../continuation/hidden/mix.md#只检查原转移的分割)，(1)、(2) 给出行重叠分割检验。该步只用 $0\preceq P^2\preceq P$ 和密度尾，故可对所有上述分量应用[延迟揭示 (2)](../largefield/delay.md#设定及结论)，得到开头所述标签换位结论。$N=3,4$ 的[全耦合压力](../harmonic/lift.md#排除两块与全耦合压力)随之成立。对更高分量，标签律的总变差不直接控制标签密度的平方积分。这里没有把压力公式推广到该范围，也没有从标签换位推出 W 为假。
