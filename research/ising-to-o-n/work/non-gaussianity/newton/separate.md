# 在每一份足够大的内尺度表上分开二荷与磁权

**研究推导，待复核。** 采用[首达点的带权割](../splice/cut.md)的三维零场最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。记
$$
     a_r=X_r/r^3,\quad X_r=\sum_{x\in Q_r}\langle z_0\bar z_x\rangle,\quad
     b_r=\langle z_0^2\bar z_{r e_1}^2\rangle^{1/2},\quad
     p=\limsup_r\log_r(r^3 b_r),\quad z=s^1+\mathrm i s^2 .
$$
取 $B_r=\max_{l\le r}(l/r)^3b_l$，$\theta_r=B_r/a_r$。本页不用 Wick，也不假设普通上指数是二。

## 结论

对任意固定 $1<p_0<47/42$，有
$$
 \boxed{\qquad
      p\le p_0\quad\Longrightarrow\quad
        \theta_r\lesssim r^{-\delta_0}\quad (r\ge1)
            \qquad}                                                 \tag{1}
$$
其中 $\delta_0=\delta_0(p_0)>0$，乘法常数可依赖模型。本页不估计 $\delta_0$ 的数值。特别地，这会在[慢二荷时间的初始算子](../returnpath/slow.md)中释放严格余量，适用于 $p=12/11$ 以及它上方的一个区间。

## 为什么只须控制一个有限区间的磁权

取
$$
       \max(p_0-1,1/9)<u<5/42,\qquad \sigma=2-u.
$$
将证存在 $\gamma=\gamma(p_0)>0$ 使所有充分大的整数 $D$ 均有
$$
                     \max_{1\le r\le D} r^\sigma a_r>D^\gamma .
                                                                    \tag{2}
$$
一旦有此式，取达到最大处的 $r$。由[两尺度比较 (2)](../returnpath/pair.md#两个尺度的比较)及 $B_r\lesssim r^{-\sigma}$，
$$
                \theta_D\lesssim_\epsilon D^\epsilon\theta_r
                         \lesssim D^{\epsilon-\gamma}.
$$
取 $\epsilon=\gamma/2$ 得 (1)。仅知道 $x=\limsup\log_r X_r\ge47/42$ 时，还不能在任意 $D$ 以内取得 (2)。

反设有趋于无穷的 $D$，满足
$$
          a_r\le D^{o(1)}r^{-\sigma}\qquad(1\le r\le D).            \tag{3}
$$
在 $[D^{1/100},D^{1/20}]$ 取[二荷时间包络](../twoplane/budget.md#包络和磁化率)的 $1/10$ 纪录对应的二进半径 $R$。确有这样的纪录，因为若区间内没有更新，对数包络在末端至多为
$$
        \left(\frac2{100}+\frac1{10}
                        \left(\frac1{20}-\frac1{100}\right)\right)
                                    \log_2 D+O(1),
$$
而其下界为 $(1/20-o(1))\log_2 D$。于是 $a_R\asymp g_R$，其中 $g_R=\langle z_0\bar z_{R e_1}\rangle$。写 $A=\sqrt{a_R}$，有
$$
 R^{-1-o(1)}\lesssim A,\qquad X_R\le R^{1+u+o(1)},\qquad
 G(i,j)\lesssim R^{o(1)}(1+|i-j|)^{-\sigma}
                             \quad (i,j\in Q_{C R^{10}}).          \tag{4}
$$
这里 $G$ 是真实磁二点，$C$ 为任意固定常数。下界用[逐点二荷下界 (1)](../twoplane/current.md#结论)，上界由 (3)，因为 $2CR^{10}\le D$，$D^{o(1)}=R^{o(1)}$。

### 两种终点的计算只用 (4)

在 $Q_{C R}$ 中作[两种首交实验](../returnpath/power.md#同一次抽样两处首交)，以 $w,f$ 为分居 $-R e_1,+R e_1$ 两侧的小体积窗，各取均匀概率除以 $A$。给定初始平面平方振幅 $a$，角桥 $P:w\to f$ 首次到高度 $y_1$ 时位于 $y$，另一条独立角桥 $Q:w\to y$ 在终点才到达该高度，两条都留盒。记两份质量为 $B_y^{\rm hit},c_y$，乘积测度为 $\Xi_y$，条件概率为 $r_y$。带内 $|y_1|\le R/4$。置 $t_y=G_a(y,f)/a_y$。留盒常数充分大就有
$$
       \mathbb E_a\sum_y B_y^{\rm hit}\gtrsim R,\qquad
         B_y^{\rm hit}\lesssim c_y t_y,\qquad
         \mathbb E_a\sum_y t_y\lesssim R^3 A .
$$
这里用的正底由所选[宽二荷纪录](../twoplane/regular.md#结论)保证。另以两条从同一体积窗到同一真点的角桥作比较，留盒尺度为 $R^{10}$。

为说明[带权割](../splice/cut.md#调号的空间费用)和[两种终点](../returnpath/terminal.md#同一套指数条件)可以在此列使用，核对其中所有使用磁上指数的步骤。

1. 在两种留盒尺度 $S=R,R^{10}$ 上，[固定配对 (2)](../splice/neighbor.md#给定一份配对)中的每条指定格点边，按距离付 $\sigma$ 次衰减，另可付 $R^{o(1)}$。例如在该证明的零向量取法中，固定阶磁二阶矩若至多为 $R^{o(1)}$，把每个零向量同乘 $R^{-o(1)}$ 后即可用原来的有界二阶矩估计。也可直接用[逐边配对 (1)](../returnpath/pair.md#结论)在各处取分离半径一。窗腿仍付 $O_*(A)$，因为在窗旁按各档求和只须 $\sum_{l\lesssim R}l^3 a_l\lesssim_* X_R$，这里及以下星号允许任给的小正幂，$l$ 取二进值；远处则用 $a_l\lesssim a_R$。故同一真点情形保留的两根窗臂共付 $O_*(A^2)$，穿越情形保留三根窗臂及根位置共付 $O_*(R^3 A^3)$。调号增设的辅助腿、同点腿和相邻端腿仍在 $Q_{C' S}$ 内，适用同样的 (4)。
2. [位移中的权 (7)](../splice/cut.md#位移中的权)及[长段估计](../splice/cut.md#长段)只合计固定个数的这些边，故每个固定次数损失 $S^{o(1)}$。位移式中 $2-(84/5)u>0$，长段式中 $8-67u>0$，所以仍可先取 $\omega<1$ 充分接近一，再按[两种终点的三档选择](../returnpath/terminal.md#同时处理两种终点)固定所有次数和门槛，最后送 $D$ 趋于无穷。位置数、步数及距离档的多项式和对数计数不变。尤其对任意固定 $0<\xi<1$、$0<\nu<\xi(1-2u)$，沿 $Q$ 从首次碰到 $P$ 到终点的接触列跨度至少 $S^\xi$ 的联合质量，分别至多
$$
               C A^2 S^{-\nu},\qquad C R^3 A^3 S^{-\nu}.           \tag{5}
$$
第二项对首达点求和。这里可在原估计中先取严格较大的 $\nu$，以吸收任给小幂的费用。
3. 对同一真点的两条桥，接触列跨度不到 $S^\xi$ 时，按[终窗平方](../returnpath/terminal.md#终窗的平方)只留首碰前缀。以 $k$ 记首碰点，指定边除两窗臂外只需 $k$ 到真点的 $(1+|k-y|)^{-\sigma}$，故位置合计至多 $C_* A^2 S^{\xi(3-\sigma)}$。一条路出盒时，六面反射和另一条路的窗总权给 $O(A^{-2}/R^{10})=o(A^2)$，未使用半径超过 $D$ 的磁衰减假设。让 $\xi$ 取任意足够小的固定正常数，按原处把 $t_y$ 换为近邻的角二点，即得
$$
                         \mathbb E_a\sum_y t_y^2
                                      \lesssim_* X_R .             \tag{6}
$$

最后令 $j$ 为 $Q$ 首次碰到 $P$ 的首达前缀的位置。由[同层首达互斥 (4)](../returnpath/height.md#同一前缀只计一次每层的首次访问)、(6) 及 (4)，
$$
     \left(\mathbb E_a\sum_y B_y^{\rm hit}
                            r_y\{|j-y|<R^{1/3}\}\right)^2
                           \lesssim_* R^{2/3+1+2u}=o(R^2).
$$
这里最大单层步数的平均可取 $O(R^u)$，因为 $p<1+u$。另一部分用 (5) 的第二项，取 $2u<\nu<(1-2u)/3$，有
$$
     \left(\mathbb E_a\sum_y B_y^{\rm hit}
                          r_y\{|j-y|\ge R^{1/3}\}\right)^2
                            \lesssim R^{6-\nu} A^4=o(R^2).
$$
这与正底矛盾，排除 (3)。

要保留只依赖 $p_0$ 的增益，可先把上述各处的严格余量留出一半。所用的两种 $\xi,\nu$、三档门槛、次数及步数估计的小幂都能只依赖 $p_0,u$ 预先固定。若 (3) 改为 $D^\gamma$，每次用 (4) 最多多付 $R^{100\gamma}$，各项按预定的有限条数相乘，仍可令 $\gamma>0$ 足够小以保留全部严格余量。固定倍率和模型常数只影响多大以后适用。故 (2)、(1) 成立。

## 初始算子越过原端点

在 (1) 的假设下，取 $\beta=3-p$，设
$$
                   11\beta+4\delta_0>21 .                         \tag{7}
$$
则对任意给定 $L,M,\epsilon>0$ 和 $Q_{R^L}$ 中的两枚真点端，在初始平面表 $a$ 的角图读取未归一普通桥 $P$，并对 $a$ 平均。写 $V$ 为去重访问点集。在 $P$ 留于此盒的事件上，除去热力学上极限为 $O(R^{-M})$ 的联合质量，
$$
         \boxed{\qquad \|G_a|_{V\times V}\|_{\rm op}
                                            \le R^\epsilon .\qquad} \tag{8}
$$
窗的总权多项式有界时可相应增大 $M$。

确实，[逐处只用二荷的代价 (2)](../returnpath/slow.md#逐处只用二荷的分离代价)可改成
$$
     a_h^{q/2}\theta_h^{q-1}
        = B_h^{q/2}\theta_h^{q/2-1}\lesssim_* h^{-d_q},\qquad
               d_q=q\beta/2+(q/2-1)\delta_0,\qquad q\ge2 .
$$
两侧半径分别为 $h,l$、跨距为 $D$ 的真边，仍可多付 $C\sqrt{hl}/D$。[分离游程](../returnpath/slab.md#在盒中取一组分离端点)只用 $(4d_3+d_4)/5\ge8\beta/5>3$ 以及两条路公共点的局部维数至多 $3-4\beta/3$ 加任意小幂。[初末混合迹的符号字](../splice/word.md#混合迹)的两个位置估计则使用
$$
                       (6d_3+d_4)/7=(11\beta+4\delta_0)/7>3 .
$$
调号的辅助点仍只用 $d_2=\beta$。故两项输入都如[一般尺度的初图证明](../returnpath/slow.md#逐处只用二荷的分离代价)所需，遂有 (8)。这里没有假定普通磁上指数二。

特别取 $p_0=1.1$，有 $\epsilon_0>0$ 使 $p\le12/11+\epsilon_0$ 时 (8) 成立。例如可取 $\min(1/220,2\delta_0/11)$。于是[慢时间 (1)](../returnpath/slow.md#在普通磁纪录上比较)和[两次比较的远壳 (1)](reach.md#结论)也覆盖
$$
       1/11\le e\le1/11+\epsilon_0,\qquad p\le1+e .
$$
前者以 (8) 代该处 (3)，后续用的指数条件为 $\beta>1$ 和 $\beta<2$。对后者取 $\beta=2-e$、$\lambda=3-x$，仍有 $\lambda\ge 7/4-2e$。核对该处幂次，$e<0.1$ 给出
$$
  5+6e-3\beta<0,\quad
  3-\lambda-5\beta/6<0,\quad 6-\lambda-5\beta/2<0 .
$$
在 $\eta<(\beta-\lambda)/2$ 时还有
$3-17\beta/12-\lambda/4+\eta(5\beta/3-3)<0$。
其余距离求和只需 $1.9<\beta<2$ 及 $1.55<\lambda\le2$，故依原式成立。
