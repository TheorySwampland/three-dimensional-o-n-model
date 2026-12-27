# 在内档给三荷添一根常数腿

**研究推导，待复核。** 取三维最近邻零场球面、$N=4$、偶周期磁化率端点同温周期热力学极限 $\pi$ 和 W。用[共同纪录与内档](../rise/range.md#任意固定阶数共用一张表)的 $s=L^i$，要求
$$
 \begin{gathered}
  k_t\lesssim k_s(s/t)^\sigma
       L^{-\nu(E_i-E_j)}\quad(t=L^j\le s),\qquad
      9/2<\sigma<6,\quad \nu>6,\\
  b_t\lesssim b_s(s/t)^\rho\quad(1\le t\le s),\qquad
       g_t\lesssim g_s(s/t)^{1+\delta}\quad(t\ge s),
               \qquad 3/2<\rho<2,\quad\delta>0 .
 \end{gathered}
$$
$g_t,b_t^2,k_t$ 分别为一、二、三荷的原图轴向二点，$E_j$ 用[好坏档](../rise/transit.md#结论)的约定。设 $a_t=X_t/t^3$ 为磁盒和除以体积。以下不要求正在使用的内档 $d$ 也是一份纪录。

## 较短的辅助半径

取
$$
            \max(\rho,\sigma/3)<\lambda'<\lambda<2,\qquad
         R_0=\kappa d,\qquad
       r=\arg\max_{\text{二进 }t\le R_0} t^\lambda a_t ,
                 \qquad \tau=r/R_0.
$$
$1\le d\le s$，$\kappa>0$ 充分小，先设 $R_0\ge1$。有 $g_r\asymp a_r$，且 $r$ 为某个 $3/2<\rho_0<3$ 的二荷纪录。这由[磁纪录转换](../newton/magnetic.md#只在取得二荷最大值处用内端条件)及[一次行列式 (4)](../newton/minor.md#跨距)，取 $\alpha=3-\lambda>1$，$4-3\alpha/2<\rho_0<3$。有界小 $r$ 放宽固定常数。定义
$$
       c_1=\sqrt{g_r},\quad c_2=b_r,\quad
       c_3=\sqrt{k_s}\,(s/r)^{\sigma/2},\qquad c_0=1 .
$$
这里 $c_3$ 是上包。舍去从 $r$ 到 $s$ 的坏档罚分，保留 $r$ 以内的全部罚分，故在[近远桥 (2)](../rise/transit.md#结论)中内端可取 $K_r\lesssim c_3^2$。$r$ 若不在 $L$ 的幂次表，取不小于它的首档；固定倍率改常数即可。特别任一固定用量的三荷小胞高矩都可将原来的 $\sqrt{k_r}$ 单位换为 $c_3$。

考虑沿第一轴排列的多带，每带有至多 $l$ 个真点，位于直径 $C d$ 的小盒内，两两间距至少 $d/J$。不同带的第一坐标间距至少 $A s|i-j|$，其中 $i,j$ 指带号，横向错位可取 $O(s)$。$A>0$ 可任意固定。每个真点 $x$ 自有一枚普通窗 $F_x$，可取在 $x+10r(e_2+e_3)$ 附近半径 $r/10$ 内的均匀非负窗，总重 $1/\sqrt{g_r}$，窗高至多 $C/(r^3\sqrt{g_r})$。以下辅助窗的偏移也可取两个不同有号坐标轴之和乘 $10r$。

## 对任意多带的价格

选固定 $1<p<\min(1+\delta,3/2)$，可按 $\lambda',\lambda$ 取得充分接近一。令 $i=i(x),j=i(y)$。设
$$
 W_{xx}=1,\qquad W_{xy}=\epsilon\,\tau^{\lambda'}
                                  (1+|i-j|)^{-p}\quad(x\ne y).
$$
$\epsilon>0$ 可任取充分小，再选 $\kappa$ 充分小。下列隐常数独立于 $\epsilon$，允许依赖 $l,J,A$。对 $a,b=1,2,3$ 及窗标号 $z_u$（允许重复）有
$$
 \boxed{\begin{aligned}
 \pi[z_x^a\prod_{u=1}^a\bar z_{F_{z_u}}]
     &\lesssim c_a\prod_{u=1}^a W_{x z_u},\\
 \pi[z_x^a\bar z_y^b\prod_{u=1}^{a+b-2h} U_{F_{z_u}}]
     &\lesssim c_a c_b W_{xy}^{\,h}
                          \prod_{u=1}^{a+b-2h}(W_{x z_u}+W_{y z_u}),
          \qquad 1\le h\le\min(a,b),\ x\ne y .
 \end{aligned}}                                                     \tag{1}
$$
$U_F=s_F^1+\mathrm i s_F^3$，$z_x=s_x^1+\mathrm i s_x^2$，窗的标号 $z_u$ 在下标中指真点编号。另有 $G(F_x,F_y)\lesssim W_{xy}$。本页把[两处端点](../rise/port.md#全部到窗或有中心互连)改到内半径 $r$，不要求本地三荷与窗的正底。两枚互异真点无论是否在同一带，都已是相对 $r$ 而言的远点。

### 各项距离代价

设 $D=|x-y|_\infty$。$D\gtrsim_{J,A} d$，$r\le R_0=\kappa d$。根据[磁盒和滑动上界](../frame/dipole.md#从内窗传给大胞以外的腿)及 $r$ 的定义，
$$
      \omega=\frac{g_{\lfloor cD\rfloor}}{g_r}
        \lesssim_c\frac{a_D}{a_r}
        \lesssim \tau^\lambda\,\frac{R_0}{D}
                         (1\vee D/s)^{-\delta} .                   \tag{2}
$$
这里及以下 $c>0$ 充分小但固定。$a_{R_0}/a_r\lesssim\tau^\lambda$，从 $R_0$ 到 $\min(D,s)$ 用 $a_t\lesssim(u/t)a_u$，$u\le t$；当 $D>s$ 再用 $a_D\lesssim a_s(s/D)^{1+\delta}$，必要时先减小 $\delta$ 至小于一。同窗二点和近窗与本点二点由 $g_r\asymp a_r$ 及[固定倍率](../twoplane/envelope.md#二荷纪录处的普通轴值)给出，故 $a=1$ 的首行及窗对界成立。

另有对充分小的 $\eta>0$，
$$
   \frac{b_{\lfloor cD\rfloor}}{b_r}
              \lesssim_\eta (D/r)^\eta a_D/a_r,\qquad
   \frac{\sqrt{k_{\lfloor cD\rfloor}}}{c_3}
     \lesssim
     \begin{cases}
        (r/D)^{\sigma/2},&D\le s,\\
        (r/s)^{\sigma/2}(s/D)^{3/2},&D>s.
     \end{cases}                                                    \tag{3}
$$
第一式可在不超过 $cD$ 的二进数中最大化 $u^{3-\eta}b_u$。若最大点小于 $r$，用 $r$ 的二荷纪录，取 $3-\eta>\rho_0$；否则最大点是新纪录，在 $r,u$ 用[单向比较](../twoplane/regular.md#结论)，得 $b_u/b_r\lesssim g_u/g_r$。再用 $u^3a_u\le C D^3a_D$ 即可。第二式用内档上包及[三荷的向外比较](../rise/arch.md#远距的代价)。因此
$$
   \omega^{1-\eta}+(r/D)^2+
       b_{\lfloor cD\rfloor}/b_r+\sqrt{k_{\lfloor cD\rfloor}}/c_3
                                   \lesssim W_{xy} .                \tag{4}
$$
确实 $\lambda(1-\eta),\lambda-\eta,\sigma/2,2$ 均可严格大于 $\lambda'$，跨带的衰减指数 $(1+\delta)(1-\eta),1+\delta-\eta,3/2$ 均严格大于 $p$。同带不同点用 $R_0/D\lesssim_J\kappa$，异带亦保留此小因子。

## 一个远伙伴

先证一处真点、$a-1$ 根本地窗与一根远窗。全在本地方向且 $a\le2$ 时有
$$
          \pi[z_x^a\bar z_{F_x}^a]\asymp c_a .
$$
一次用普通核，二次用[两团界](../onset/pin.md#结论)在窗内只保留两枚互离普通点作下界；上界也由与窗同侧的反射求得。$a=3$ 只需 $\lesssim c_3$，分出普通窗后由[混色分离上界](../axispair/exterior.md#分离上界)及 $k_{cr}\lesssim c_3^2$ 得到。多份本地窗若有同一坐标空带同 $x$ 分开，也有同样上界。

给定远端 $y$，先取一枚本地窗 $F'_x$，沿将 $D$ 取到的有号坐标偏向 $y$，另一偏移坐标取 $F_x$ 的某个不同轴的原偏移。于是 $F_x,F'_x$ 同 $x$ 有共同空带，而 $F'_x,F_y$ 同 $x$ 也有共同空带。沿[从胞平均到点](../rise/line.md#从胞平均回到点)先对 $x$ 及本窗做平移平均，读
$\pi[z_x^a\bar z_{F'_x}^{a-1}\bar z_{F_y}]$，也允许 $F_y$ 换成 $\delta_y/\sqrt{g_r}$。给出所需两部分。

* 两侧词 $z_x^a\bar z_{F'_x}^{a-1}/c_a$ 及远窗（或远点）净荷相反，都中心化。各取六个距离 $C r$ 的近镜，反射平方有界，因为偏移沿两轴，可用任一不被镜面翻转的偏移轴分出全部近窗，再按 $r$ 的二荷纪录和 $k_{cr}\lesssim c_3^2$ 付真点。用[六面传播](../../continuity/prediction.md#结论)把两词反射范数各降至 $O(\sqrt{r/D})$，在中间空带用[谱锥](../../ward/flux/cone.md#联合谱的下界)取一步差，故各侧在半径 $r/20$ 内独立平移的代价至多 $C c_a (r/D)^2$。上述论证沿分开两处的最大坐标差作镜面，不限制其余坐标差。
* 平移后放大窗。从本地窗到远窗读一根普通桥，总质量 $O(\omega)$。$a=2$ 在 $x$ 放一枚时间，$a=3$ 再从 $x$ 到本窗接一臂，由末图的一根实轴开块。按[两种带时间的读数 (5)](../rise/port.md#近窗给出的一次费用)，这两种读数分别除以 $r^3c_2,r^3c_3$ 后，未归一的任意固定高矩有界。这里 $r$ 为指数 $\rho_0<3$ 的二荷纪录且 $K_r\lesssim c_3^2$，正是两份分格需要的条件。尤其第二份读数只用上包及其内侧的原罚分，见[任意阶共用内档](../rise/range.md#任意固定阶数共用一张表)。把两窗置于同一侧时，分出真点和其小胞镜像只需在距本地盒 $O(r)$ 处取面，远窗不会改变该距离。由 Hölder 留 $\omega^{1-\eta}$。

故单一远伙伴及其余伙伴为 $F'_x$ 时价格为 $C c_a W_{xy}$。若 $r$ 在固定底档，读数高矩可直接用有界真点及普通窗矩，平移也可不做。

## 换任意数目的伙伴

用 $A_j(P_1,\ldots,P_j)=\pi[z_x^j\prod_l\bar z_{P_l}]$，不含阶乘。对 $a=2$，将表 $2x-V-P$ 与 $x-F'_x$ 冻结一枚 $x$，交换负 $V$。按[一枚交换 (3)](../../xy-cft/endpoint/groups.md#只指定一枚时)，
$$
       A_2(V,P)A_1(F'_x)
          \lesssim A_2(F'_x,P) A_1(V)
                              + A_1(P) A_2(V,F'_x).
$$
对 $a=3$ 与 $2x-2F'_x$ 冻结两枚 $x$，同样得
$$
 \boxed{\quad A_3(V,P,Q)A_2(F'_x,F'_x)
          \lesssim A_3(F'_x,P,Q) A_2(V,F'_x)
                         + A_2(P,Q) A_3(V,F'_x,F'_x).
       \quad}                                                       \tag{5}
$$
先令 $V=F_y$，其余全用 $F_x$。若 $F_y$ 为点窗亦同。右端的本地三腿共用空带，故用刚证的单一远伙伴即可将 $F'_x$ 换回 $F_x$。再把两式中 $F'_x$ 固定为 $F_x$，逐一换走每根远伙伴。分母只到二荷，归纳即得 (1) 首行。若本地既有 $F_x$ 又有 $F'_x$ 且两者同 $x$ 由共同空带分开，也有同样结论。确实两个本地窗混用时全本地上界已有，添入任一远伙伴后 (5) 只须该上界和一种本地窗重复的远伙伴估计。

## 以二荷作三荷的最高项分母

固定 $x,y$，在两端各取本地窗 $F'_x,F'_y$，沿实现 $D$ 的最大差坐标各向另一端偏移 $10r$，另一偏移轴按上一节选择。两窗因此都能由同一坐标面与 $x$ 分开，也能由另一坐标面与 $y$ 分开。置
$$
         F=F'_x+F'_y,\qquad X=z_x,\quad Y=\bar z_y,\quad
         \Lambda=c_3/c_2,\quad n=a+b ,
$$
$$
    R_a(X,t)=
     \begin{cases} X^a,&a=1,2,\\ X^2(X+t\Lambda),&a=3.\end{cases}
$$
$Y$ 用同一定义。对任意非负窗 $V$ 及变量 $t,w$，令
$$
       P(t,w)=\pi\big[R_a(X,t)R_b(Y,t)
                        \exp(tU_F+wU_V)\big] .
$$
写 $P_l(F)$ 为 $P(t,0)$ 的 $l$ 次系数。因为 $U$ 互不相接，这是次数至多 $n$、奇偶固定的右半平面稳定式。一个 $X+t\Lambda$ 只需对可选标签的变量取 $1/(t\Lambda)$ 再清分母。同一变量也可用于其它标签，所有系数非负。于是
$$
        \frac{P_{n-2h}(F+V)}{P_n(F+V)}
           \le \frac{P_{n-2h}(F)}{P_n(F)}
            \le\frac1{h!}\left(\frac{P_{n-2}(F)}{P_n(F)}\right)^h.
                                                                    \tag{6}
$$
这里 $F+V$ 表代 $w=t$，两个常数腿仍为 $t\Lambda$。确实[同向伙伴源的单调 (1)](../rise/first.md#一般次数)只用 $\partial_w P(t,0)/P(t,0)$ 的奇性、正实部和分子次数至多 $n-1$，因而原证明适用。第二式用 $P(t,0)$ 的实根平方，即其 $t^2$ 因子给出的初等对称式。

有
$$
             P_n(F)\gtrsim c_a c_b,\qquad
                    P_{n-2}(F)\lesssim c_a c_b W_{xy}.            \tag{7}
$$
为证首式，凡三荷都取附加的常数腿，真实次数只到二。只保留两处各接自己的本地窗。改用同号两处及反号窗时，只损颜色常数。两侧词各除以 $c_{\min(a,2)}$ 及 $c_{\min(b,2)}$，本地均值有正底，六个近反射面范数有界。两侧减均值后相距 $D$ 的协方差至多 $C r/D$，用六面传播即可。取 $\kappa$ 足够小，乘回 $\Lambda$ 后得到首式。

次式展开常数腿后，只需对 $a',b'$ 为各自真实次数给出恰一条 $xy$ 直接边、其余全接 $F$ 的上界 $C c_{a'}c_{b'} W_{xy}$。逐项说明[两处端点 (4)](../rise/port.md#近窗给出的一次费用)中的费用。

1. 若一端仅一次，另一端有一枚远点腿及若干本地或远窗，前两节给出该价；两端都一次则直接用 (2)。
2. 若两端至少二次而所有普通窗都在一端，使用两处之间的镜面。带普通窗的端用近镜，按未动的另一个偏移方向将所有普通窗分出去，给出 $C c_{a'}$。裸端的反射范数至多 $C b_{\lfloor cD\rfloor}$ 或 $C\sqrt{k_{\lfloor cD\rfloor}}$，按 (4) 够用。
3. 若普通窗分居两端，给每一处选一名伙伴，使所选伙伴分属两端，因两处各至少有一名伙伴且两色都有，总可如此。沿[两处端点](../rise/port.md#近窗给出的一次费用)的平移步骤，先移动两侧各自的真点及全部本侧普通窗求平均。即使某一侧的词均值非零，取平移差时可同时对两侧减均值，故代价至多 $C c_{a'} c_{b'}(r/D)^2$。把两枚已选边同直接边拼成从一端普通窗到另一端普通窗的主桥，两处各留时间一次，真实次数为三时再在主桥末图接到所余普通窗。两处都需要时用两根不同实轴。对于一处 $r$ 盒的高矩，三份或四份窗都与该盒有一张共同分隔面；另一处用其自己的面即可。各用同一桥上的单盒高矩界，Hölder 后得 $C c_{a'} c_{b'}\omega^{1-\eta}$，按 (4) 即可。

这证明 (7)。最后取
$$
               V=\sum_l F_{z_l}/(W_{xz_l}+W_{yz_l}).
$$
最高次的两处可改用同号荷，各自与共同反号源配对。按[同号比较 (3)](../rise/first.md#两座盒的参照窗)分开两处，用 (1) 首行及 (5) 后混用本地窗的说明，得到 $P_n(F+V)\lesssim c_a c_b$，因为每处只需至多三名伙伴。将此与 (6)–(7) 合用，在 $P_{n-2h}(F+V)$ 中取不使用常数腿、每个指定窗各一次的项，给出 (1) 第二行。若各标号有重合，仍按指定的项取即可。

## 整份平面词的版本

将 $x,y$ 的 $a,b$ 次分别给两种相反号，普通窗分别有 $a-1,b-1$ 枚给其相反号。则[放开配法时的窗边](../rise/port.md#四分量放开指定配法时多出的窗边)适用上述 $c_a,c_b,W$。确实，四分量给两块都留 XY，每取走一条窗间配对，用两块振幅格条件放开余表，普通窗对用 $W$；取走 $h-1$ 对以后若不再有窗间边，则 $x,y$ 之间恰有 $h$ 条边，其余窗用同一零方向放大，按 (1) 次式支付。总价为 $c_a c_b$ 乘各付费图之和。特别每一项都保留至少一条 $xy$ 边，后面可将这一条优先用于两枚删添槽的价格。
