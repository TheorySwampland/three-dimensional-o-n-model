# 在旧路后的图上保留真三荷的内档费用

**研究推导，待复核。** 用[短带和任意位移](short.md#读路后的分离点)的三维最近邻零场四分量球面、偶周期磁化率端点同温周期热力学极限 $\pi$，W、内档指数、共同纪录 $s$、严格向外幂及当前有效图 $q$。每次只需固定的测量精度、项数上限及几何常数，可以把相应的条件一起并入有效图，见[有效尺度极限](../frame/baseline.md#如何取有效尺度极限)。特别是每个 $R$ 仍按给定的同一次真实读取测量。所有格点自旋含当前半径。

## 位置和单位

取内紧盒 $K_0$，非负非零光滑终窗 $f$ 的支撑和 $K_0$ 有固定第一坐标间隙。窗权 $f(i/s)/(s^3\sqrt{g_s})$。取任意非负弱腿 $W$，$V_q(W,f)=1$，用[实际的三根行](../harmonic/nativeweak.md#结论)
$$
       \chi_x=(1+h_x+b_x+a_x)^{-1},\qquad 0<\chi_x\le1.
$$
这里 $h_x,b_x,a_x$ 是以位置作下标的三份归一响应，尺度下标的 $a_d,b_s$ 仍表普通盒平均和原图二荷单位。取 $sK_0$ 内一座边长 $d$ 的格胞，$1\le d\le s$，取固定至多 $n$ 个真点，互距至少 $d/J$。$J$ 可取任意充分大的固定数。

在[近窗的记号](cost.md)中选 $\kappa$ 充分小，令
$$
        u_j=c_j\theta^j,\qquad P_x=\theta F_x,\qquad L=s/d .
$$
对 $x$ 的一至三枚普通真腿，以
$$
         A_j(x;V_1,\ldots,V_j)
                 =\langle z_x^j\prod_l\bar z_{V_l}\rangle_q
$$
取**不除阶乘**的单位。记 $V$ 为任意一枚 $P_x$、$f$，或
$$
                  W'=\frac{W}{L^{C_0}\max_x\chi_x^{-1}} ,
$$
这里的最大在所取的有限点集中，$C_0$ 只取决于增长及几何指数，与 $n$ 无关。取任意小 $\eta>0$。以下固定次数的常数可以依赖 $n,J,\eta$。需要的界为
$$
  \begin{aligned}
      V_q(V,V')&\lesssim1 &&\text{两枚不同时为 }W',\\
      A_j(x;V_1,\ldots,V_j)&\lesssim L^{C\eta} u_j
                                  && (1\le j\le3),                 \tag{1}\\
      \langle z_x^a\bar z_y^b\prod_{l=1}^{a+b-2h} U_{V_l}\rangle_q
          &\lesssim L^{C\eta} u_a u_b D_{xy}
                  &&(1\le h\le\min(a,b),\ a,b\le3,\ x\ne y),      \tag{2}
  \end{aligned}
$$
$U_v=s_v^1+\mathrm i s_v^3$。$D_{xy}=D_{yx}\ge1$ 可逐档选择，满足
$$
                   \sup_x d^{-3}\sum_y^*D_{xy}^2
                              \lesssim L^{2\eta}.                  \tag{3}
$$
星号限于 $d/J\le|y-x|_\infty\le C d$。还需要任意 $m_x\in\{0,1,2\}$ 的背景正底
$$
              \left\langle\prod_x z_x^{m_x}
                             \bar z_{P_x}^{m_x}/u_{m_x}
                     \right\rangle_q\asymp1 .                     \tag{4}
$$
这里 $u_0=1$。各式要求 $d$ 在一份固定底档以上，底档在最后说明。

## 二荷的分母

(4) 中所有 $\theta$ 抵消。先在 $r$ 的单位，按[一个小二荷的两窗比较 (3)](near.md#所有辅助近窗的同时比较)，每个本地次数不超过二的相邻商在除去自己的 $c_{m+1}/c_m$ 后均有固定上下界。任意不同 $x,y$，有
$$
  V_q(x,F_y)\le\epsilon c_1,\qquad
           A_2(x;F_x,F_y)\le\epsilon c_2 .
$$
每个 $\epsilon$ 可取充分小。再用[负腿交换](../harmonic/innerprice.md#换任意数目的伙伴)的一次式，
$$
        A_2(x;F_y,F_z)
            \lesssim c_2 w_{xy}w_{xz},\qquad
              w_{xx}=1,\quad w_{xy}=\epsilon\quad(x\ne y).
$$
这给[分母的归纳](debt.md#分母的归纳)所需的全部无内边估计。确实将每个真点作一个编号，未补满时所有真腿同号，按正差额点整处取走，用两平面的格条件。跨编号行和至多 $n\epsilon$，给定点数后可取任意小。故依次添回其余编号的背景时相邻商仍在固定范围内，即得 (4)。这里没有用三荷分母。

## 一处的伙伴

$V_q(F_x,F_x)\lesssim1$ 由[各内尺度的普通腿](../frame/stay.md#各内尺度的普通腿)对真点求平均，$V_q(f,f)\lesssim1$ 由[分离角词](../frame/chamber.md#结论)。$W$ 与 $P_x$ 的配对取覆盖两者所用测量区（即 $K_0$ 的小邻域及 $f$ 的支撑）的普通正窗，用[弱端换胞](../frame/adjacent.md#结论)，得
$$
        V_q(W,P_x)\lesssim (s/r)^3\sqrt{g_s/g_r}.
$$
此处覆盖窗无需包含 $W$ 的支撑。右端是 $L$ 的固定幂以内，因
$$
         (\kappa d/r)^\lambda a_{\kappa d}\lesssim a_r
             \lesssim (s/r)^\rho g_s,\qquad a_{\kappa d}\gtrsim g_s,
$$
由辅助半径最大性、[普通增长](../twoplane/regular.md#结论)及轴向单调。$\lambda>\rho$，故取 $C_0$ 充分大即得 (1) 首行。

对一处真点，先不含 $W'$。次数至多二的纯本地或纯近窗估计已经给出。对 $j=1,2,3$ 有
$$
 \begin{aligned}
   A_j(x;P_x^j)&\lesssim L^\eta u_j,\\
   A_j(x;P_x^{j-1},V)&\lesssim L^\eta u_j,\qquad V=f\ \text{或 }P_y .
 \end{aligned}                                                      \tag{5}
$$
括号内的幂表示标签重复。以下三次使用[净荷计价 (1)](cost.md#带普通伙伴)，以 $u_j$ 归一。

* 全本地时取 $j$ 枚负价腿，$\theta$ 的损失已由 $P_x$ 抵消。带内费用至多常数。
* 末腿为 $f$ 时，$j-1$ 枚本地负价腿留下一个 $\theta$，$f$ 在另一条有空隙的带中。将 $f$ 按间隙分成上、下两侧处理。小带只移动真点和本地近窗，普通远窗可固定，用[两组平移](../frame/gap.md#只在最左一层读出全部位移)的谱乘子。$\kappa$ 取得足够小，按第一坐标的固定网格覆盖 $K_0$，使各位移都小于相应间隙的一小部分。
* $V=P_y$、$y\ne x$ 时，末一枚给正价，带内费用为 $C\theta^2$，第二位置仍按[相对网格](near.md#所有辅助近窗的同时比较)向上覆盖。每个模板只须选一份共同平移。

所有上界都传给实际 $q$。按[振幅平方和](../frame/array.md#一次付出整张表的二阶范数)使用上偏差，中心值零，三类的带内费用平方乘权合计至多
$$
           C\sum_{d\le s} L^{-2\eta}
                   \big[1+(d/r)^3\theta^4\big]\lesssim_{\kappa,\eta}1
$$
因 $2\lambda'>3$。这证明 (5)。继续用[负腿交换 (5)](../harmonic/innerprice.md#换任意数目的伙伴)，取 $P_x$ 作参照，二次及三次逐一换走非本地腿。分母在一次和二次时由 (4) 控制。于是无 $W'$ 的 (1) 成立。

最后若有 $W'$，用[已经传到余图的分离点 (3)](short.md#读路后的分离点)，在 $f$ 内只保留与彼此有固定第一坐标间隔的点，得
$$
                  A_j(x;f^j)\gtrsim c_j(s).
$$
这里 $c_j(s)$ 特指 $1,2,3$ 阶的原大尺度单位 $\sqrt{g_s},b_s,\sqrt{k_s}$。由 $\chi_x$ 的定义及 $p_x$ 有界，
$$
               A_j(x;W',f^{j-1})/A_j(x;f^j)\lesssim1 .
$$
用两份有相同 $j$ 枚正腿的表，一份伙伴全是 $f$，另一份是所求表。冻结所有正腿，[指定交换](../../xy-cft/endpoint/groups.md#只指定一枚时)将一枚 $W'$ 换为 $f$，费用至多上述比值乘 $j^2$。故有多枚 $W'$ 时也仍有 (1)。此处先缩小弱端，未用 $V_q(W,W)$ 的上界。

## 两处的参照窗和位移平方和

固定 $x\ne y$，$1\le a,b\le3$，$1\le h\le\min(a,b)$。先让 (2) 中所有 $V_l$ 都取 $P_x$ 或 $P_y$。按恰好 $h$ 条直接边及各窗实际接入的分配分类。在一张角平面中给 $x,y$ 相反号，各窗取与所接真点相反的符号，并放开配法。一次这样的上界只改固定的颜色因子。将 $a+b-2h$ 枚近窗都计作负价，带内费用除以 $u_a u_b$ 后为
$$
       C\theta^{a+b-(a+b-2h)}
         \,\theta^{a+b-2h}/\theta^{a+b}=C .
$$
对每个相对位移 $y-x$ 分别取模板，整对共同平移，按上侧平方和取权 $L^{-2\eta}d^{-3}$。逐档有 $O_J(d^3)$ 个位移，费用平方可和。因此可用同一份 $D_{xy}\ge1$ 上控这些完整角表除以 $u_a u_b$ 的值，满足 (3)。取正反两个方向的和即可对称。注意这里只对**两个**位置之间的差取平方和，第三个位置将由负腿交换和内边商处理。

采用[二荷作分母](../harmonic/innerprice.md#以二荷作三荷的最高项分母)的稳定式。取 $F=P_x+P_y$，$\Lambda=u_3/u_2$，$m=a+b$。实际次数三时用 $X^2(X+t\Lambda)$，其余不变，$X=z_x$；在 $Y=\bar z_y$ 处同样。取这两份乘积与 $\exp(tU_F)$ 的 $q$ 矩，记为 $\sum R_l(F)t^l$。得到
$$
    R_m(F)\gtrsim u_a u_b,\qquad
      R_{m-2h}(F)\lesssim u_a u_b D_{xy}.
$$
首项取两端全部可能的常数腿，保留次数至多二的同号表，只保留两座本窗分别出现实际次数那么多枚的项，用 (4)。次项逐个选取常数腿，用本节上半部分。对 $V=\sum_l V_l$，由[同号比较](first.md#两座盒的参照窗)和 (1) 得
$R_m(F+V)\lesssim L^{C\eta} u_a u_b$。现在用[各阶内边商 (1)](first.md#一般次数)，
带常数腿时的应用见[分母式 (6)](../harmonic/innerprice.md#以二荷作三荷的最高项分母)，有
$$
      \frac{R_{m-2h}(F+V)}{R_m(F+V)}
                \le\frac{R_{m-2h}(F)}{R_m(F)} .
$$
保留未取常数腿的指定伙伴项，得 (2)。这里特意对**第 $h$ 项本身**比较，故无论放开配法后出现多少条 $xy$ 边，仍然只用到一次 $D_{xy}$。

## 固定底档

当 $d$ 有界，后续只在弱桥的有限盒时间上使用上界。可直接用 $T_i\le1$ 和末图响应 $V_p(i,f)\le C\sqrt{V_p(f,f)}$。末图 $V_p(f,f)$ 在弱桥下有全阶矩，例如对其幂用单轴高矩上控，在初图用另一轴表示弱桥，按[两块比较](../saturation/weak/passive.md#一份正实部不等式)及普通窗高矩即可。因而不必为同点重合的标记选辅助窗或定义 $D_{xy}$。
