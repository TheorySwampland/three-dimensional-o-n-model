# 在真实两平面无序带上排除磁二点的一次幂下序列

研究推导，待复核。取[四分量真实无序带 (A)](interior.md#结论)。则对每个 $0\le q<q_*$，存在 $\epsilon(q)>0$ 使
$$
          \boxed{\qquad
                   G_q(x)\le C_q (1+|x|)^{-1-\epsilon(q)} .
                 \qquad}                                          \tag{1}
$$
在例外点及 $q=0$ 处，$G_q$ 允许取任一周期聚点。只须在几乎处处证明，向左用周期单调性。证明在这些好参数上反设[一列近一次幂 (N)](twin.md#这段尺度上的量级)。此时每个 $R$ 大档的二荷下界来自真实被动减键导数，不需要先得到通常的二荷臂。以下只检验其中某些二荷盒和增长档的磁四阶亏损。该证明与[XY 起点的严格幂](../xy/endpoint.md)的后半段不同。

## 二荷增长档

仍记 $V=|Q_R|,\ u=X_R/V,\ b=\sqrt{Y_R/V}$，$M,f,H_x,P_R,d_R^*$ 见[条件双流相遇](gate.md)。若 $L^{1/3}\le R\le L^{2/3}$，$R$ 为二进且满足该页 (Y)，则
$$
                              d_R^*\ge c>0                         \tag{2}
$$
对充分大 $L$ 一致。为证，反设在一列这样的档上 $d_R^*\to0$。由[加权相遇 (1)](gate.md#在条件双流相遇时除去二荷端点因子)，$P_R/Y_R\to0$。以下把[六点交换及振幅 FKG](../../../ising-to-o-n/work/large-charge/chargecriterion.md#六点交换给出的下界)的两个方向分别用于真实场和条件场。

可在 $Q_R$ 内沿第一轴放两只关于中面镜像的立方盒 $D_1,D_2$，边长及到镜面的距离均为固定正比例的 $R$，距面至少为直径的四倍，使得对 $x\in D_1,y\in D_2$ 一致有
$$
           K_{xy}\asymp b^2,\qquad G_{xy}\lesssim u .
$$
确实按 (Y) 取小 $\delta$，有 $Y_{\lfloor\delta R\rfloor}\le Y_R/2$。故 $k(\delta R)\gtrsim b^2$，用[二荷量级及方向比较 (3)](twin.md#这段尺度上的量级)。在 $\pm(\delta R/4)e_1$ 附近各取半径 $\delta R/100$ 的格盒即可。写横线为按 $x,y$ 在两盒独立平均。置
$$
 \begin{aligned}
      u_x&=E[P_x\bar M]\asymp\sqrt u,\\
      F_{xy}&=E[|M|^2 P_x\bar P_y]
                         =G_{xy}+u_xu_y-D_{xy},\\
      J_{xy}&=E[|M|^2 P_x^2\bar P_y^2],\qquad
                       T_x(y)=E[P_x^2\bar P_y\bar M] .
 \end{aligned}
$$
第一行在 $Q_R$ 内成立，下界用 $Q_R-x$ 含至少一个八分体，坐标反射对称使其贡献至少 $X_R/8$。

有
$$
          \overline{|D_{xy}|}=o(u),\qquad
          \overline{T_x(y)}=o(\sqrt u\, b),\qquad
                    \sup_{x,y} T_x(y)\lesssim\sqrt u\, b .          \tag{3}
$$
第一式先用 $E|M|^4=2+o(1)$ 得到 $\sum f_x f_y D_{xy}=o(1)$。负部在全窗平均为 $o(u)$。确实，两正两负磁腿的普通 Wick 上盖在互离 $R^{1-\eta}$ 的标签上，有[真单位系数](twin.md#同重数的切换)及幂次误差。去掉任意两枚近标签，在四条腿都作窗平均时只损普通四阶量级的 $O(R^{-c})$。对同一配对内的近标签只需 $X_{R^{1-\eta}}/X_R\lesssim R^{-2\eta+o(1)}$，若近标签分属两对则先求和两个伙伴再付近点体积。一般配置用[真实最强平面配对](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)上盖。因此在正比例小盒上也有第一式。第二式用 $\sum f_y T_x(y)=H_x$、非负性及 $P_R/Y_R\to0$。

说明 (3) 的最后一点，不需假设两只盒外的平均腿也远离 $x$。若该腿 $j$ 距 $x$ 不小于 $cR$，其中 $c>0$ 充分小，则
$$
                 E[P_x^2\bar P_y\bar P_j]\lesssim b u .
$$
在 $j$ 也离 $y$ 足够远时用[真实逐腿反射 (2)](spacing.md#真实切换及单枚二荷)，若 $j$ 接近 $y$ 则用把两者同侧放置的直接反射。若 $j$ 距 $x$ 小于 $cR$，在二进壳 $s\le|j-x|<2s,\ s\ge R^{1-\eta}$ 上用同一 (2)，得到
$$
       E[P_x^2\bar P_y\bar P_j]
         \lesssim \sqrt{Y_s/s^3}\,\sqrt{u X_s/s^3}
                  \lesssim b u (R/s)^{3-1/4}.
$$
末步用 (Y) 及 $X_s\le X_R$。按壳占体积比例平均可求和。距离更小时，用普通配对 $C G_{xy}G_{xj}$，费用为 $O(u R^{-1-2\eta})=o(bu)$。乘回 $f$ 即得 (3)。

## 两个相反的协方差界

由[六点交换 (3)](spacing.md#两枚二荷的基本项)，
$$
               K_{xy} F_{xy}
                 \le G_{xy}J_{xy}+T_x(y)T_y(x)+o(ub^2).             \tag{4}
$$
说明平均普通腿的相距要求。先只保留 $|M|^2$ 中两条普通腿与 $x,y$ 都互离 $R^{1-\eta}$ 的部分，(3) 的加性误差乘 $\left(\sum f_i\right)^2\lesssim1/u$ 后仍有 $o(ub^2)$。右侧其余部分非负，左侧漏项按 $G_{xy}G_{ij}+G_{xj}G_{yi}$ 的常数倍及 $K_{xy}\lesssim b^2$ 上估。含 $x$ 或 $y$ 的近标签用半径 $R^{1-\eta}$ 的普通行和均至多 $C R^{2-2\eta}$，若只近到另一条配对的标签也可先把其它平均腿求和。同理 $i,j$ 彼此近时，交叉配对 $G_{xj}G_{yi}$ 可先求和 $i$；任一这样的小盒上都至多 $C R^{2-2\eta}$。与 $X_R=R^{2+o(1)}$ 相比有负幂，故 (4) 成立。

$J_{xy}-K_{xy}\ge0$ 由真实余弦 Ginibre。由 (3)、(4) 减去 $K_{xy}G_{xy}$ 再作平均，得
$$
                       \overline{J_{xy}-K_{xy}}\gtrsim b^2 .         \tag{5}
$$
确实 $K_{xy}u_xu_y\gtrsim b^2u$，误差 $\overline{K_{xy}|D_{xy}|}$ 与 $\overline{T_x(y)T_y(x)}$ 均为 $o(b^2u)$，且 $G_{xy}\lesssim u$。

置
$$
     F=(\Re M)^2,\qquad
       U_i=\frac1{b|D_i|}\sum_{x\in D_i}\Re P_x^2,\qquad
       W_i=\frac1{b|D_i|}\sum_{x\in D_i} P_x^2 .
$$
有 $E U_i^2\lesssim1$，以及
$$
           E U_1^2U_2^2\le E|W_1W_2|^2\lesssim1 .                  \tag{6}
$$
第一上界也可逐点用 $|\Re W_i|\le|W_i|$。将第二式中的两组各两枚二荷分别在两盒按 $x,x'$ 及 $y,y'$ 求和。关于中面反射 Cauchy 后，只要证明每盒中 $x,x'$ 的下式，
$$
       \operatorname{Av}_{x,x'}
           E[P_x^2 \bar P_{x'}^2\bar P_{\vartheta x}^2
                         P_{\vartheta x'}^2]^{1/2}\lesssim b^2.
$$
若 $s=|x-x'|\ge R^{1-\eta}$，由[分离二荷 (1)](spacing.md#近一次幂区间内分离二荷的上盖)根号后至多为 $C Y_s/s^3$；(Y) 使壳和可和。若 $s$ 更小，用真实普通配对，根号后至多 $C(1+s)^{-2}$。小距平均为 $O(R^{-2-\eta})=o(b^2)$，包括 $s=0$。

在每张表上用[余弦二倍角的振幅格条件](../../../ising-to-o-n/work/large-charge/chargecriterion.md#振幅正关联给出相反方向)。确切说，给定 $\cos(2\theta_x)$ 后两根轴符号是独立 Ising，当前角边 $\beta r_i r_j$ 固定非负。$F$ 的条件均值随各双倍角余弦递增，$U_i$ 为这些余弦的非负线性组合。用 $[u]_T$ 表示在 $[-T,T]$ 截断，则
$$
          |\operatorname{Cov}_a(F,[U_1]_T[U_2]_T)|
                       \le T \operatorname{Cov}_a(F,U_1+U_2).
$$
只须给定表后成立，不要求两根符号和整表共同有格条件。按内部 $O(2)$ 旋转，
$$
 \begin{aligned}
   \lambda\operatorname{Cov}_a(F,U_1+U_2)
            &= \tfrac1{4b}\sum_i\operatorname{Av}_{x\in D_i}H_x=o(1),\\
     4b^2\lambda\operatorname{Cov}_a(F,U_1 U_2)
            &=\overline{J_{xy}-
                     \lambda[(E_a |M|^2) C_a(2x-2y)] } .
 \end{aligned}
$$
第二式最后的表平均可换成 $K_{xy}$，误差 $o(b^2)$。由[磁窗浓缩](concentration.md#结论)及 $\|C_a(2x-2y)\|_2\lesssim R^{-2}$ 即可。按 (6)、$E|F|^4\lesssim1$ 及 $\Pr(\max |U_i|>T)\lesssim T^{-2}$，将截断解除的协方差平均误差至多 $C T^{-1/2}$，条件中心项亦用 Jensen。先送 $R$ 再送 $T$，就与 (5) 冲突，证得 (2)。

## 近一次幂不可能

按[不需要可和逼近的轴向谱](../xy/endpoint.md#在磁化起点构造轴谱)，可取 $S_j$ 正且不增，$S_j\asymp X_{2^j}/2^{2j}$，并有
$$
        R=2^j\to\infty,\qquad S_{j+1}/S_j\to1
                  \quad\Longrightarrow\quad d_R^*\to0 .           \tag{7}
$$
列明这个论证在当前模型的输入。

* 活动平面有[共同真实极限与各向反射](interior.md#空间位置)。坐标、面对角二点都趋零，故无条件一维谱的零频原子。按[窄锥频率比较](../../../ising-to-o-n/work/os/vector/magnetic.md#不要求可和的频率估计)，取 $S_j=2(1-\cos(2^{-j}))F_{\rm ax}(2^{-j})$。这里只用反射、零模排除、二点非负及盒和固定倍上界。$G(0)$ 不为一只影响常数。平坦时对每个固定 $t>0$ 有 $F_{\rm ax}(t/R)/F_{\rm ax}(1/R)\to t^{-2}$，见所引轴向谱 (4)。用频率夹逼及支配收敛，可取子列使二点极限的谱密度夹在 $|p|_1^{-2}$ 与 $|p|_\infty^{-2}$ 之间，归一用 $F_{\rm ax}(1/R)$。窗口外频率由 $C\max(1,|p|_\infty^{-2})$ 控制。实空间[定量方向误差 (2)](interior.md#结论)在分离紧集上除以 $u$ 后消失，且由谱上盖没有另加实空间接触项，故极限二点旋转不变。依[窄轴锥的最后一步](../../../ising-to-o-n/work/os/vector/infrared.md#一窄锥频率夹逼)极限谱恰为 $|p|^{-2}$。
* 只需第一实分量的四阶核。原格单轴磁矩有固定阶配对上盖，由[最强平面配对](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)取实部即可。于是按 $u^{-1/2}$ 的每腿单位，所有固定窗矩有界。对互离四点，[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)的整组平移步骤中端向量范数由同样的配对上盖及 $g(cR)\lesssim_c u$ 控制，所以有实解析极限。平坦时二点无接触项，按配对固定常数取得的高阶矩也没有对角质量。单轴四阶在配出第 $1,2$ 腿后减去这两腿与第 $3,4$ 腿两对普通二点之积，误差在极限逐点受另两种配对积之和控制。确实固定角图的[跨组比较](../../../ising-to-o-n/work/os/cluster.md#结论)可用于含半径端，通过[互离磁腿的转移](leg.md#乘积的转移)传到极限。所需误差在互离点上为 $o(u^2)$。
* 因此[调和性与可去奇点](../../../ising-to-o-n/work/os/vector/infrared.md#二调和性迫使任一极限高斯)的四阶证明适用。用二点基本解和反射正性先得一枚场腿的 Laplace 算子在某开集上消失，由实解析延到全部互异构形；靠近另一点时刚才的跨组界消去极点，故四阶恰为 Wick 和。按 $O(2)$ 旋转，同一窗有 $E(\Re M)^4=3 E|M|^4/8$。由矩测度收敛且无对角或盒边界质量，得 $E|M|^4\to2$。再由[磁窗浓缩](concentration.md#结论)得 (7)。

现在令 $n=\log_2 L$。在 $n/3\le j\le2n/3$ 上，由[近一次幂量级 (3)](twin.md#这段尺度上的量级)，有 $S_j=2^{-o(n)}$ 且 $Y_{2^j}=2^{j+o(n)}$，一致成立。$Y_s$ 有统一倍增上界。于是 $2^{-j/2}Y_{2^j}$ 在全历史上刷新的档数，在这个区间至少为 $c n$。确实左端以前的最大值至多 $C2^{n/6}$，右端的值至少 $2^{n/3-o(n)}$，每步增长比有上界。这些档均满足 (Y)，常数可取二。由 (2)、(7) 可取固定 $\rho<1$ 使在全部充分大刷新档上 $S_{j+1}/S_j\le\rho$。与 $S_j=2^{-o(n)}$ 及不增性矛盾。故 (N) 不成立，即得 (1)。
