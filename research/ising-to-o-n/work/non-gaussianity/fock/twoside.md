# 两侧各自保留标签的实场跨线估计

**研究推导，待复核。** [单侧重排](outlet.md)只用同号 Rayleigh 和两块格条件。改用[两窗指定跨线 (1)](../../../../phase-diagram/work/fieldpower/coefficient.md#结论)可对所有固定 $N\ge3$ 保留两侧位置，特别是在三分量的完整盒中消去相反号同点的额外代价。

## 有限图

有限铁磁球面，在 $X$ 方向给定逐点非负实场，$Y,Z$ 为两根空轴。允许另有[两窗估计](../../../../phase-diagram/work/fieldpower/coefficient.md#结论)所述的其余非负坐标场。写 $\zeta=Y+\mathrm i Z$、$m_f=\langle X_f\rangle$。两组有编号的非负窗 $P,Q$ 各有 $p,q$ 枚，可以有任意位置重合。每枚标签带一根实腿。在配对展开中记 $D_d(P,Q)$ 为如下质量，包含所有合法配法，除以原配分。

* 恰有 $d$ 条线接一枚 $P$ 和一枚 $Q$，每条线按端内积一计。
* 其余 $p+q-2d$ 条外腿各自接到 $X$ 场。没有其它外腿连接。

对 $I\subset P,J\subset Q, |I|=|J|$ 写 $C(I,J)=\langle\prod_I\zeta_u\prod_J\bar\zeta_v\rangle$。则
$$
 \boxed{\quad
     D_d(P,Q)\ \le\ C_{p,q}
             \sum_{\substack{I\subset P,\,J\subset Q\\ |I|=|J|=d}}
                C(I,J)\prod_{u\in P\setminus I}m_u
                           \prod_{v\in Q\setminus J}m_v .
       \quad}                                                       \tag{1}
$$
只在原来的 $P,Q$ 两侧保留各自的子集，不移动标签到另一侧。常数不依赖于场、图、分量数。指定某个更小的连接事件可以用非负性放宽到左边。

## 先取第一侧

对 $u\in P,v\in Q$ 分别取正实变量 $t_u,s_v$，令
$$
                   f=\sum_{u\in P}t_u u,\qquad g=\sum_{v\in Q}s_v v.
$$
用两窗估计，左侧只留每枚标签一次，得
$$
       D_d(P,Q)t^P s^Q
        \ \lesssim_{p,q}\
           m_f^{p-d}m_g^{q-d}\langle\zeta_f^d\bar\zeta_g^d\rangle . \tag{2}
$$
这里 $t^P,s^Q$ 是各变量之积，吸收了阶乘和 $2^d$。固定 $s>0$，右侧关于 $t$ 为非负系数齐次实稳定多项式。确实最后的横向矩除以 $d!$ 等于
$\langle e^{\zeta_f}\bar\zeta_g^d\rangle$，由[横向两荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，先对负源微分，再将负源置零即可。$m_f$ 是非负线性式。

按[逐元取回一次系数](outlet.md#取回各个有编号位置)，在 (2) 取 $t^P$ 系数，最多多付 $e^p$。得到
$$
 D_d(P,Q)s^Q
   \ \lesssim_{p,q}\
 m_g^{q-d}\sum_{\substack{I\subset P\\|I|=d}}
           \left(\prod_{u\in P\setminus I}m_u\right)
               \left\langle\prod_{u\in I}\zeta_u\,\bar\zeta_g^{\,d}\right\rangle .
                                                                    \tag{3}
$$
取第一侧系数时没有要求 $t,s$ 的联合实稳定性。

## 第一侧的和仍有稳定性

要对 (3) 再用一次该步骤，关键在于**整个和**作为 $s$ 的多项式仍然实稳定。令
$$
          F(x,s)=\left\langle e^{\bar\zeta_g}
                         \prod_{u\in P}(\zeta_u+x m_u)\right\rangle .
$$
给每枚 $u$ 一列正荷源 $l_u$，在源配分上做
$$
            A\longmapsto
           \big(\partial_{l_u}A+x m_u A\big)\big|_{l_u=0}
$$
并逐次消去 $l_u$。这些操作保持右半平面稳定性或得到零多项式。事实上在求值以前，对固定其余变量，关于 $l_u$ 的对数导数为实部非负的根式和，加入 $x m_u$ 后实部为正。可先假设各 $m_u>0$，用稳定逼近多项式作此步，再由 Hurwitz 取极限。这是[可选标签构造](../../xy-cft/endpoint/groups.md#标签多项式)的倒数形式。

不同位置可取同一变量 $x$。由横向总荷配平，$F$ 是 $(x,s)$ 次数 $p$ 的齐次式，系数非负。故同转变量为上半平面即为实稳定式。取 $[x^{p-d}]$ 后乘 $d!$ 正好得到 (3) 中的和。该系数可用微分和边界求值得到，故对 $s$ 实稳定。再乘 $m_g^{q-d}$，在 (3) 依次取 $s^Q$ 系数最多多付 $e^q$，即证 (1)。零场分量、非连通图和零窗均按连续性处理。
