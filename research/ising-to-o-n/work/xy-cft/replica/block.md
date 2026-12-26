# 真盒中一枚三字母报告把预测变差的平方压到二荷以上

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[全格距非零磁极限 W](../normalization.md)及[标准柱曲率 H](../../os/vector/twist.md)。用[有限真角区](root.md)的 $a_s,b_s,\Delta,D_2$，$\mu$ 是原格真律。本页换到移动半径，只校正一次，用接线的首荷密度代替无穷远极限。将[首荷主积](../report/wire.md)的误差先对内表取变差，再对外表取任意固定阶。把两处损失平衡后，平方幂严格超过 $D_2$。

## 试验

取整数 $1\le s<R$，$N=R/s$。令
$$
 \alpha=D_2-2\Delta,\qquad
 \eta=\frac{\alpha}{2D_2-\Delta},\qquad
 \delta_*=\frac{\Delta\alpha}{2D_2-\Delta}>0,\qquad
                      l=\lfloor s N^\eta\rfloor .
$$
内表 $A$ 是 $Q_s$ 的完整真角，远表 $Z$ 是 $Q_{R-1}$ 外的完整真角。$Q_r$ 用最大范数闭盒。令 $X$ 为 $\partial Q_s$ 上的角表。可在 $Q_{l}\setminus Q_{\lfloor l/4\rfloor}$ 的一只边长 $\asymp l$ 的盒内取一枚普通复磁窗，用它的两色正弦和 $X$ 抽一枚字母 $Y\in\{1,2,3\}$。给定任意常数 $0<\epsilon<1/2$ 可以使
$$
     W_i=\Pr(Y=i\mid\text{真场}),\qquad |3W_i-1|\le\epsilon .
$$
给定任意固定 $\sigma>0$，在 $N\ge R^\sigma$ 且 $R$ 充分大时，对每种回答及任意固定 $1\le p<\infty$ 均有
$$
 \boxed{\quad
 \left\|\|\mathcal L(A\mid Z,Y=i)-\mathcal L(A\mid Y=i)\|_1
                       \right\|_{L^p(\mu(\cdot\mid Y=i))}
           \le N^{-(D_2+\delta_*)/2+o(1)} .
       \quad}                                                       \tag{1}
$$
$\|\cdot\|_1$ 用变差质量。可改用 $X$ 内部不含 $X$ 的记录，或只保留真角的一部分。给定 $Y$ 后两端分别作任意私有处理也满足 (1)。这里只公开抽得的字母，暂未在两处测量以外的中间区域增加其它资料。

## 信息比较

设 $V$ 为从 $A$ 产生的一张报告。给定 $Y=i$ 后它对某个概率参考的似然在 $[c,C]$ 内，$c>0$，用独立私有随机数。取任意真实外部资料 $T,H_0$，其联合产生方式只读 $Z$ 及私有随机数，可依赖字母 $Y$。对每个 $\delta<\delta_*$ 及每个固定 $J>0$，
$$
 \boxed{\quad
 I(V:T\mid H_0,Y=i)\le
       N^{-D_2-\delta} I(Z:T\mid H_0,Y=i)+O_J(N^{-J}).
 \quad}                                                            \tag{2}
$$
特别可以将右侧第一项理解为只按 $N^{-D_2-\delta}$ 的独立概率再给整张外壁，其余情况只给空符号。取 $Z$ 为 $\partial Q_R$，容许 $T,H_0$ 联合读取全体外部，因为给定该壁后两侧独立。式中允许 $V$ 的测量规则依赖 $H_0$，上下界要一致。对 (2) 不要求历史的似然下界。

事实上选 $\delta<\delta'<\delta_*$。在 (1) 左侧的内变差大于 $N^{-(D_2+\delta')/2}$ 时称 $Z$ 为坏。以任意高固定矩给出 $\Pr(\text{坏}\mid Y=i)=O_J(N^{-J})$。先固定 $H_0,Y=i$，设 $\pi_t,\pi$ 为再给定和不给定 $T=t$ 的 $Z$ 的律。把 $V$ 的输出密度先减去在 $\mathcal L(A\mid Y=i)$ 下积分所得的基准值，其在每个好输入处绝对值至多 $C N^{-(D_2+\delta')/2}$。于是两份预测密度差绝对值至多
$$
 C N^{-(D_2+\delta')/2}\|\pi_t-\pi\|_1
                   +2 C\big[\pi_t(\text{坏})+\pi(\text{坏})\big].
$$
用分母下界 $c$ 将相对熵上界为密度差的平方积分除以 $c$，用 Pinsker 并按真实 $T,H_0$ 平均即得 (2)。第二项平方后仍只付坏输入的实际概率，首项常数可被 $\delta'-\delta$ 吸收。此证明也给任意外端重权版本，只须把加法误差换成常数倍的重权后坏集概率。若外部原取全表，直接以 $\pi_t,\pi$ 为外壁律即可。

## 逐外表控制首荷主积

记 $B=\partial Q_R$。先给出 $D=Q_u$ 与 $B$ 的估计，$u=l$ 或 $s$。本页所有使用的两尺度都有比值至少为 $R$ 的固定正幂。以下 $R^{o(1)}$ 可吸收 $\exp(C\sqrt{\log R})$ 及正规变化的任意小幂损失。令
$$
     C_{u,R}=a_R/a_u,\qquad E_{u,R}=b_R/b_u .
$$
两端分别接成自由角的相对谐波记 $\tau_j(u,R)$。由[两种接线单位 (1)](../channel/mesoscopic.md#接线的二次谐波)，
$$
          c C_{u,R}\le \tau_1(u,R)\le R^{o(1)} C_{u,R},
          \qquad \tau_2(u,R)\le R^{o(1)} E_{u,R}.
$$
把 $B$ 接为一枚自由角 $\theta_*$，内端不接，所得律记 $\mu_*$。接线后对内表定义复值密度
$$
              h_u\,d\mu_D=E_{\mu_*}[\exp(-\mathrm i\theta_*);D] .
$$
它只依赖 $\partial Q_u$，因为给定该层后内部条件核不变。给定更小内层时按原律投影，故 $\mu(h_l\mid X)=h_s$。又有
$$
     \mu h_u=0,\qquad \|h_u\|_\infty\le C\tau_1(u,R).
$$
确实按[两端模板](../report/wire.md#任意模板与两端接线)的符号，$h_u=e^{-\mathrm i\theta_D}u_1(a)$，上界由该文 (2) 得到，$\theta_D$ 是内端根角。

存在 $|g(B)|\le1$ 使
$$
 \left\|\int\!
   \left|\frac{d\mu_{D\mid B}}{d\mu_D}
             -1-2\Re(h_u g(B))\right|d\mu_D\right\|_{L^p(\mu_B)}
                   \le R^{o(1)} E_{u,R}/C_{u,R}.                     \tag{3}
$$
用同一模板记号取 $g=e^{\mathrm i\theta_B}v_1(b)/(K\tau_1)$，$\tau_j=\tau_j(u,R)$。压掉内端的共同反号后，联合密度的全部偶次减一按[完整外部预测 (4)](../channel/mesoscopic.md#完整真角外部的任意阶)在 (3) 所用范数至多 $R^{o(1)} E_{u,R}$。首荷以上全部奇次，用 $|k_j|\le\rho\tau_j,\ \tau_{j+1}\le\tau_1\tau_j$ 和每个 $b$ 的 $\int\rho(a,b)dQ_D(a)=1$，逐外端至多 $C\tau_2$。

对首荷使用[双频行列式 (4)](../report/wire.md#两种频率在同一实内积表中)，暂不对 $b$ 积分。用该文 $M_1=u_1 v_1/(K\tau_1)$，得
$$
 \begin{aligned}
   \int |k_1-M_1|\,dQ_D
     &\le \left(\int |k_1-M_1|^2/\rho\,dQ_D\right)^{1/2}\\
     &\le \frac{\sqrt{2\tau_2}}{\tau_1}
                                  \sqrt{1-v_0(b)/K}.
 \end{aligned}                                                       \tag{4}
$$
确实，该文中两模板差向量的范数平方除以相应边缘后，在内端积分得到
$\int(\rho(a,b)+\rho(a,-b)-2u_0(a)v_0(b)/K)dQ_D(a)=2-2v_0(b)/K$。

这里可以保留 (4) 右边小量的每个固定阶。$v_0(b)$ 恰是将 $D$ 全部接为一个自由角后，$B$ 表的新密度对真边缘之比。先取 $u'=\lfloor u(R/u)^\kappa\rfloor$，$\kappa>0$ 任意小而固定。把相同的密度比取在 $\partial Q_{u'}$，得一只反号偶的真角函数 $V$，均值为一。两端改用 $D,\partial Q_{u'}$ 后，$\tau_1(u,u')\to0$，故[正交固定 (5)](../report/wire.md#正交固定只计二荷)给 $0\le V\le K'\le 2$。给定 $\partial Q_{u'}$ 后外部条件律不受接线影响，所以 $v_0(b)=\mu(V\mid B)$。再次用完整外部预测，得到
$$
                  \|v_0-1\|_{p}\le R^{o(1)} E_{u',R}.
$$
这里左边与 $\kappa$ 无关，因而取对数上极限后令 $\kappa\downarrow0$，右端可写为 $R^{o(1)} E_{u,R}$。再用 $1\le K\le1+C\tau_2$，(4) 便给 (3)。若仅用 $\int (1-v_0/K)dQ_B=1-1/K$，所得只有二阶，仍不足以在 (2) 中把坏集损失降到任意负幂。

## 一枚正常的磁窗

选边长 $\lfloor l/8\rfloor$、中心约为 $l e_1/2$ 的盒 $J$。用两色实窗
$$
             U_j=\sin\left(\frac{t}{a_l|J|}\sum_{x\in J}s_x^j\right),
                             \qquad j=1,2 .
$$
把 $h_l$ 看作二维列向量，$U=(U_1,U_2)^\mathsf T$。取固定充分小的 $t>0$，有
$$
        M=\mu(h_l U^\mathsf T),\qquad
                  \sigma_{\min}(M)\ge c_t C_{l,R}.                   \tag{5}
$$

为证，按 $h_l$ 的定义在接线图上计算。把正弦换成一次项后，矩阵恰为
$$
    \frac{t}{2 a_l |J|}
                \sum_{x\in J}\mu_*(z_x e^{-\mathrm i\theta_*})
                         \operatorname{diag}(1,-1).
$$
每个系数在 $c a_R$ 与 $C a_R$ 之间。上界由[全正边界 (1)](../crown.md)与相位比较，在 $x$ 周围先放一张半径 $\lfloor R/2\rfloor$ 的壳。下界用半径 $2R$ 的全正外壳达到 $c a_R$，再在其内给定 $B$，任何给定角型的条件均值之模都不超过 $B$ 全正的值。

正弦余项至多 $C t^3 C_{l,R}$。确实固定接线角，等价于在 $B$ 取全正钉扎再共同转角。按[带场的真实配对](../crown.md#正场中的实际配对)，$m$ 枚窗腿若互配则一对只付零场二点，若各自接场则每腿付该处的一点磁化。具体可在抽完指定互配后使用剩余图的接场上界，削弱只降低正场磁化，最后再送至钉扎。按正负荷展开转过角的实窗，系数费用至多 $C^m$。每条互配边在归一窗中至多常数，每条接场腿至多 $C C_{l,R}$。$m$ 为奇数，至少一腿接场。全部部分匹配的数量至多 $C^m\sqrt{m!}$，可按单腿集合和余下的完美配对计。乘 $t^m/m!$ 求和，从 $m=3$ 起即得所需界及 (5)。

## 只在可逆处校正

记
$$
       U^\circ=U-\mu(U\mid X),\qquad M_X=\mu(h_l(U^\circ)^\mathsf T\mid X).
$$
乘积 $h_l U^\mathsf T$ 是共同反号偶，支在 $Q_{\lfloor l/4\rfloor}$ 外。由[偶部变差 (1)](../screen/even.md)及接线谐波上界，
$$
    \|\mu(h_l U^\mathsf T\mid X)-M\|_1
                    \le R^{o(1)} C_{l,R} E_{s,l}.
$$
减去条件均值产生的矩阵为 $h_s\mu(U^\mathsf T\mid X)$，逐点至多
$R^{o(1)} C_{s,R}=o(C_{l,R})$。于是存在只看 $X$ 的例外集 $D_0$，
$$
       \mu(D_0)\le R^{o(1)} E_{s,l},\qquad
          \|M_X^{-1}\|\le C_t/C_{l,R}\quad (X\notin D_0).
$$
这里用 (5) 和 Markov 不等式。

取 $T=C_\epsilon\tau_1(s,R)$，常数充分大。取[三角形的三顶点](root.md#给定分隔层作一次校正) $v_i$，模长 $T$，中心为零。在 $D_0^c$ 上令
$$
      q_i=\tfrac13+\frac{2v_i\cdot h_s}{3T^2},\qquad
      d_i=M_X^{-1}\big(q_i(v_i-h_s)\big),\qquad
                     W_i=q_i+d_i\cdot U^\circ.
$$
在 $D_0$ 上令 $q_i=W_i=1/3$，$d_i=0$。于是 $\sum_iW_i=1$，逐输入 $|3W_i-1|\le\epsilon$，因 $T/C_{l,R}=o(1)$。逐点还有
$$
        \mu(W_i\mid A)=q_i,\qquad
        \mu(h_l W_i\mid A)=q_i v_i+r_i,\qquad
                   |r_i|\le C T\mathbf1_{D_0}.
                                                                    \tag{6}
$$
这里用了 $X$ 的分隔。例外项只按较小的 $T$ 而非 $C_{l,R}$ 计价，因为在例外集上完全忽略 $U$。

按 (3) 取 $u=l$，内端乘 $W_i$ 后只留 $A$，用 (6) 得
$$
 \left\|\left\|
 \mathcal L(A,Y=i\mid B)
         -\big(1+2\Re(v_i g(B))\big)q_i\,d\mu_A
                    \right\|_1\right\|_{L^p(\mu_B)}
     \le R^{o(1)}
              \left( E_{l,R}/C_{l,R} + C_{s,R} E_{s,l}\right).
$$
这里 $v_i$ 与 $h_l$ 在 $\Re$ 内都按复数理解。因 $q_i\,d\mu_A$ 正是 $\mathcal L(A,Y=i)$，对 $A$ 积分可将括号中标量换成 $\Pr(Y=i\mid B)/\Pr(Y=i)$，只损失两倍。再用字母概率的一致界并以完整 $Z$ 代 $B$。最后由正规变化，
$$
 (1-\eta)(D_2-\Delta)=\Delta+\eta D_2
                           =\tfrac12(D_2+\delta_*).
$$
这给出 (1)。全部 $\exp(C\sqrt{\log R})$ 的损失都不影响所列幂。

(2) 的信息代换要保留 $Y$，且内端新增报告的似然上下界是给定 $A$ 时的逐点界。还不能直接把内端换成一只完整大盒的无噪真角，也没有让旧的三字母校正与任意跨入这道空带的报告同时成立。
