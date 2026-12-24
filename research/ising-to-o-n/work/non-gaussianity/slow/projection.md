# 牛顿磁核给真实前缀图上的二次投影

**研究推导，待复核。** 在[主动臂前缀上的试验](../replica/between.md)的三维最近邻铁磁球面模型上，$N\ge3$ 固定有限，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先取热力学极限。仍假设 W。用[两角谐波的门槛](phase.md)给一访所生成的端窗再做一次试验。这需要格胞平均数的精确常数。

## 结论

取 $R=2^n$，每个二进 $s\le R$ 至多取一项。要求所取的表满足下列两个条件。

* 固定 $1<\rho<3/2$ 及 $C_0$，在 $l\le s$ 有 $b_l\le C_0(s/l)^\rho b_s$。
* 表中 $s\to\infty$ 时，按 $g_s$ 定标的普通二点在分离位置收敛到 $G(x)=1/|x|$。此处用欧氏距离。可以是随 $n$ 改变的三角表，收敛要求对表内的任意趋于无穷的选取成立。

按[该页的结论](../replica/between.md#结论)给定中心 $y$ 和盒 $D_s=y+\lfloor s\xi\rfloor+Q_{\lfloor a s\rfloor}$。沿用其终态筛选、固定幂代价、状态 $a_j$ 和远层旧势条件。写 $a_+=a_*+T^\alpha$，$p_-=a_*-L_{j(s)}$。对每一项 $s$，可在 $D_s$ 内确定有限枚格胞 $Q_r(o)$，$r=\kappa s$，$\kappa>0$ 为固定小二进比例。在每个格胞上放同样的两个非负窗
$$
    f_x=\frac{F((x-o)/r)}{r^3\sqrt{g_r}},\qquad
    v_x=\frac{u((x-o)/r)}{r^3 b_r},\qquad
             W=z_f,\quad Q=\sum_x v_x z_x^2 .
$$
$F,u$ 固定且光滑紧支。对给定平面平方振幅 $p$，下列期望均在其零场 XY 图上取，所有标签都包含实际半径，
$$
 \begin{aligned}
      V_p&=\langle |W|^2\rangle_p,\quad
      L_p=\langle |W|^4\rangle_p,\quad D_p=\langle |Q|^2\rangle_p,\quad
      H_p=\langle Q\bar W^2\rangle_p,\\
      B_v^p(g,h)&=\tfrac12\langle Q\bar z_g\bar z_h\rangle_p,\qquad
      (T_v^p f)_x=\frac{v_x\langle z_x^2\bar W^2\rangle_p}
                           {2\langle z_x\bar W\rangle_p}.
 \end{aligned}
$$
零分母处置零。给定任意 $\epsilon,\delta>0$，先定格胞表，再选远层间隔充分大，最后取最小尺度充分大。在[终层的共同构造 (4)–(5)](../replica/packet.md#以完整路径为条件的反向构造)下，以至少 $1-\epsilon$ 的概率，至多 $\delta n$ 项例外。每个其余的 $s$ 可选**同一枚格胞**，对所有 $p_-\le p\le a_+$ 同时满足
$$
      \boxed{\qquad
         V_p,\ L_p,\ D_p,\ H_p\asymp1,\qquad
         \frac{H_p^2}{D_p L_p}\ge\frac{69}{100},\qquad
         B_v^p(T_v^p f,T_v^p f)\gtrsim1 .
        \qquad}                                                       \tag{1}
$$
特别允许 $p=a_{j(s)}-T'$，其中 $T'$ 是选中主动臂的任一前缀实际时间。在同一张没有旧势的条件角图上，只要其分布受原图振幅律乘固定幂支配，结论中的失败概率可改为任意给定的 $O_M(R^{-M})$。

## 球极投影的常数

在原图上用 $V_0,L_0,D_0,H_0$ 记四个量的连续极限。由[牛顿平台的二荷核](../plateau/selector.md)、[磁链 (2)](../tensor/apply.md#结论)及[可积纪录上的去对角](../polar/moment.md#极限的乘积)，
$$
 \begin{aligned}
         V_0&=G(F,F),\qquad L_0=2 V_0^2,\\
         D_0&=2\alpha^2\iint u(x)G(x-y)^2u(y)\,dx\,dy,\\
         H_0&=2\alpha\int u(x)(G*F)(x)^2\,dx,\qquad
                     \alpha=1/\sqrt2 .
 \end{aligned}                                                        \tag{2}
$$
在 $r=\kappa s$ 的单位下仍然成立。确实固定 $\kappa$ 后，$g_r/g_s,b_r/b_s$ 都趋于 $1/\kappa$。若 $\rho<\rho'<3/2$，各格胞还满足指数 $\rho'$、常数不依赖 $\kappa$ 的纪录。对 $l/r$ 小到使 $2 C_0\kappa^{1-\rho}(l/r)^{\rho'-\rho}\le1$ 的位置直接用原纪录，其余只要用固定有限个二进倍率的收敛和单调性。尺度下限可依赖 $\kappa$。

先在全空间取
$$
         \Omega(x)=\frac2{1+|x|^2},\qquad F=\Omega^{5/2},\qquad
                         u=\Omega^2 .
$$
在单位三维球面上写 $\omega,\eta$ 为 $x,y$ 的对应点。因
$d\sigma(\omega)=\Omega(x)^3 dx$，$|\omega-\eta|=\sqrt{\Omega(x)\Omega(y)}\,|x-y|$，有
$$
 \begin{aligned}
       A&=|\mathbb S^3|=2\pi^2,\qquad
       I_l=\int_{\mathbb S^3}|\omega-\eta|^{-l}d\sigma(\eta)
               =4\pi\int_0^\pi\frac{\sin^2 t}{(2\sin(t/2))^l}\,dt,\\
       I_1&=16\pi/3,\qquad I_2=2\pi^2,\qquad
          G*F=I_1\sqrt\Omega,\qquad V_0=A I_1 .
 \end{aligned}
$$
于是 $H_0=2\alpha A I_1^2,\ D_0=2\alpha^2 A I_2$，故
$$
                  \frac{H_0^2}{D_0 L_0}
                       =\frac{I_1^2}{A I_2}=\frac{64}{9\pi^2}>0.72 .
$$
先将 $u$ 光滑截到大球，再将 $F$ 光滑截到更大的球。由单调收敛可保留比值大于 $0.70$。再将两者同倍率缩小，使 $u$ 支在 $Q_{1/8}$ 内，$F$ 支在 $Q_1$ 内，且在 $Q_{3/4}$ 有正底。此比值不受缩放影响。下文固定这对窗。

## 条件角图上两个分母的乘积

按[双次读数 (1)](double.md#结论)分离格胞，平方根行和至多 $\sigma$。该页的 $F$ 在本页记作 $W$，$\nu_x=u((x-o)/r)/r^3$。其估计仍适用。的确 $\nu$ 只须非负、每点 $O(r^{-3})$、支在中心八分之一盒。普通窗自配及与中心格点的下界只需 $Q_{3/4}$ 内的正底，[式 (3)](double.md#同一格胞中的费用)的备用小盒也在此范围。各上界直接按正表逐点放大。

记 $a$ 为原图抽取的平面平方振幅。将 $D_a$ 的两点和按 $|x-y|_\infty\le d r$ 及其余分成 $D_a^{\rm near},D_a^{\rm far}$，其中 $d>0$ 固定小。给定 $\tau>0$，取 $\sigma$ 充分小，尺度充分大，则对任意互异格胞子表 $I$，
$$
 \begin{aligned}
   \mathbb E\prod_{i\in I}L_a(i)&\le(L_0+\tau)^{|I|},\\
   \mathbb E\prod_{i\in I}D_a^{\rm far}(i)&\le(D_0+\tau)^{|I|},\\
   \mathbb E\prod_{i\in I}\big[D_a^{\rm near}(i)V_a(i)^2\big]
                                     &\le (C d^{3-2\rho'})^{|I|},\\
   \mathbb E\prod_{i\in I}\langle |Q|^2|W|^4\rangle_a(i)
                                     &\le C^{|I|}.
 \end{aligned}                                                      \tag{3}
$$
最后两行的常数不依赖 $d$。每项都可先用条件 XY Ginibre 将条件期望之积上控为乘积的条件期望，因为展开后是角余弦的非负组合。第三行同胞中也这样合并。于是最后两行直接取[双次读数 (5)](double.md#每个格胞的先后两组标签)，第三行只在近对上求和，将每胞费用换成
$$
      C r^{-6}\sum_{x,y:\ |x-y|_\infty\le d r}
                    \left(\frac r{1\vee|x-y|_\infty}\right)^{2\rho'}
                                \le C' d^{3-2\rho'} .
$$
求和限制在格胞内，$r\ge d^{-1}$。

前两行还要保留精确主项。对第一行，在每胞取背景一对 $Z_i=|W|^2$，新增的一对为 $P_i=W,\ S_i=\bar W$。对第二行，先固定一对远点，记 $X_x=z_x/\sqrt{g_r},\ c=b_r/g_r$，取
$$
          Z_i=X_x\bar X_y,\qquad P_i=X_x/c,\quad S_i=\bar X_y/c .
$$
此时 $Z_i P_i S_i=z_x^2\bar z_y^2/b_r^2$。在原图上，两种安排均有
$$
     \mu_i=\langle Z_i\rangle\asymp_d1,\qquad
     \lambda_i=\langle Z_i P_i S_i\rangle/\mu_i=O_d(1).
$$
远点背景的下界用分离位置的牛顿收敛。背景前后各单腿满足[逐胞反射界 (6)](double.md#每个格胞的先后两组标签)，远点的 $Z_i P_i,Z_i S_i$ 用该页 (4) 及其共轭。故按[背景的递推 (7)–(8)](double.md#从局部读数到全表)，对 $Z=\prod_{i\in I} Z_i$，
$$
     \langle Z\rangle\le\prod_{i\in I}(\mu_i+C_d\sigma^2),\qquad
     \left|\frac{\langle Z P_i S_i\rangle}{\langle Z\rangle}
                          -\lambda_i\right|\le C_d\sigma^2 .
$$
新腿的异胞平方根响应行列和至多 $C_d\sigma$。将每个 $P_i S_i$ 写成 $\lambda_i+(P_i S_i-\lambda_i)$，对展开后每个子表用[中心化 (1)](center.md#指数小的乘积估计)，即使未选的槽仍保留背景。得到
$$
             \left\langle\prod_{i\in I} Z_i P_i S_i\right\rangle
                 \le\prod_{i\in I}
                      (\mu_i+C_d\sigma^2)(\lambda_i+C'_d\sigma).
$$
第二种再逐胞按 $\nu_x\nu_y$ 求和，主项只需上控为整胞的 $D$。由 (2) 即得 (3)。

## 同一尺度内的上界与下界

在每个 $D_s$ 内安放 $K=J l$ 枚格胞，分成 $J$ 组，每组 $l$ 枚。两数均为可取大的固定常数。按[格胞分组](visit.md#格胞分组)，在其后取 $\kappa$ 足够小即可满足 $\sigma$ 的要求。设任意小的 $\eta,\theta>0$ 已给定。以下取出一批格胞 $I$，使除任意预定负幂的概率外，至多 $\theta n$ 项 $s$ 例外，其余有
$$
 \begin{aligned}
 \frac1K\sum_{i\in I_s}H_{a_*}(i)&\ge H_0-\eta,\\
 \frac1K\sum_{i\in I_s}L_{a_+}(i)&\le L_0+\eta,\qquad
 \frac1K\sum_{i\in I_s}D_{a_+}(i)\le D_0+\eta,\\
 V_{a_+}(i)&\ge e,\quad
    L_{a_+}(i),D_{a_+}(i),\langle |Q|^2|W|^4\rangle_{a_+}(i)
                                      \le C_e\quad(i\in I_s).
 \end{aligned}                                                       \tag{4}
$$
这里 $I_s$ 是 $I$ 在本尺度的部分，分母 $K$ 始终包括已丢弃的格胞，$e>0$ 是小常数。$a_*,a_+$ 都受原图振幅律乘固定幂支配，不需要联合支配。

详述平均的控制。若非负 $Z_i(a)$ 在所有互异子表上有乘积上界 $B^{|I|}$，给定截点 $A>0$，$t>0$，则对任意固定的整批尺度 $S$，
$$
 \mathbb E\exp\left(\frac tA
                  \sum_{s\in S}\sum_{i\text{ 在 }s}\min(Z_i,A)\right)
       \le\exp\left(\frac{(e^t-1)B}A K |S|\right).
$$
逐项用 $1+(e^t-1) Z_i/A$ 展开即可。因此给定 $\zeta>0$，先令 $t$ 小，再令 $K$ 大，除任意预定负幂的失败概率外，
$$
 \sum_s\left(\frac1K\sum_{i\text{ 在 }s}\min(Z_i,A)-B\right)_+
                                                      \le\zeta n .   \tag{5}
$$
确实取所有正差所在的 $S$，固定 $S$ 失败的概率至多
$\exp[-t\zeta K n/(2A)]$，足以支付 $2^{n+1}$ 个 $S$ 及固定幂的振幅律代价。此式也适用于大值指示，此时 $A=1$，$B$ 用原乘积上界的底除以截点。

在 $a_*$ 上对[截断读数 (4)](visit.md#一个有界斜率的读数)取该页 (8)、(10)，只用一个截点 $t_0$。以 $J_i=\langle J_{i,t_0}\rangle_{a_*}$ 表此条件均值。由该页 (5)，$0\le J_i\le H_{a_*}(i)$。对任意小的 $\gamma>0$，可以使保留组漏掉的格胞至多 $\gamma Kn$，同时
$$
     \frac1{J n}\sum_{\text{保留组 }E}
               |\operatorname{av}_{i\in E} J_i-H_0|\le\gamma,\qquad
     \frac1{Kn}\sum_{\text{保留格胞 }i} J_i^2\le C .
$$
这里第一式用 (2) 换掉原图均值，第二式常数不随 $\gamma$ 变化。其证明只需上文说明过的普通窗正底与二荷窗上界。若从保留组中再丢弃至多 $\gamma Kn$ 枚格胞，Cauchy 给其 $J_i$ 之和至多 $C\sqrt\gamma Kn$。故 (4) 首行的总下差，即 $\sum_s(H_0-K^{-1}\sum_{I_s}H_{a_*})_+$，至多 $C'\sqrt\gamma n$。

在 $a_+$ 上，取 $e>0$ 充分小，使 $V_{a_+}<e$ 的格胞可丢弃。具体地，若 $V_a<e$，则 $\Pr_a(|W|\le\sqrt{2e})\ge1/2$。对这类条件小值概率，只需控制全表平均。由[小值计数 (11) 的证明](visit.md#将不同格胞的乘积传给共同末图)，原图小值指示的任意子表乘积至多 $(C\sqrt e)^{|I|}$，先定 $e$ 再缩小 $\sigma$。在指数矩中先对角图用条件 Jensen，再用 (5) 的证明，故可使这次丢弃至多 $\gamma Kn/3$。

现在取 $d$ 小到 $C e^{-2} d^{3-2\rho'}\le\tau$。在 (3) 第三行预乘每胞 $e^{-2}$，和其余三行一起，对各自超过 $A$ 的指示用 (5)。先取充分大的 $A$，再取小 $\zeta$，可使总丢弃数至多 $2\gamma Kn/3$。余下格胞就是 $I$。因 $V_{a_+}\ge e$，预乘过的第三项上控近对本身。故有 (4) 末行，且对截断的前三项用 (5)，得到 (4) 第二行两式的总上差之和至多 $(3\tau+3\zeta)n$，上差相对 $L_0,D_0$ 计。按 $\eta,\theta$ 先取小 $\gamma,\tau$，再定 $e,d,A,\zeta$。使 (5) 与截断读数的证明同时成立，只需依次取充分大的组长及截断读数参数、充分大的组数、充分小的 $\sigma$，最后安放格胞和取尺度下限。按尺度计数就有 (4)。

## 传到所有前缀

对 $i\in I_s$，使用[二访的同胞上界](../replica/between.md#同一小胞的可积上界)，由 (4) 末行和条件 XY Ginibre，
$$
        \int (v T^\gamma)^2\,d\mu^{a_*}_{f,f}
        \lesssim\langle |Q|^2 |W|^2\rangle_{a_+}
        \le\frac{\langle |Q|^2 |W|^4\rangle_{a_+}}{V_{a_+}}
        \le C .
$$
此处 $v T^\gamma=\sum_x v_x T_x^\gamma$。由[全部远层旧势 (1)](../replica/remote.md#结论)，可令远层间隔充分大，使除至多 $\theta n$ 个尺度和任意给定负幂的失败概率外，全部备选格胞的普通桥质量在 $a_*$ 上因旧势损失至多 $\eta'$。确实模板数 $K$ 已固定，可先按 $\theta/K$ 分别计数。给定两臂及 $a_*$，格胞取舍已定。由[删圈后的一访](../replica/between.md#从较小平面图取得下界)，
$$
      0\le\mathbb E[H_{a_*}-H_{p_-}\mid\alpha,\beta,a_*]
         =2\int (vT^\gamma)(1-e^{-T^\gamma(U_{j(s)}^y)})
                            \,d\mu^{a_*}_{f,f}\le C\sqrt{\eta'} .
$$
所减的量逐份非负。对各尺度内保留的格胞求和并除以 $K$，再对尺度求和。取 $\eta'$ 充分小，用 Markov，即可在再除去 $\theta n$ 个尺度及概率 $\epsilon/2$ 后将 (4) 首行的 $a_*$ 换成 $p_-$，把 $\eta$ 换成 $2\eta$。无旧势的单图情形直接保留 (4)。

由球极投影的余量，起初即可选 $\eta>0$ 小到
$$
      H_0-2\eta>
       \sqrt{0.69\,(D_0+\eta)(L_0+\eta)}+\eta .
$$
按格胞用 Cauchy，每个保留尺度有一枚格胞满足
$$
           H_{p_-}\ge\sqrt{0.69\,D_{a_+} L_{a_+}}+\eta .
$$
全部四个矩在角图上随平方振幅逐点不减。故同一枚格胞使 $p_-\le p\le a_+$ 时都有所需比值。$H_p\ge\eta$、上界 (4) 及 $H_p^2\le D_p L_p$ 给各矩正底，$V_p^2\le L_p\le2 V_p^2$。将 $f,v$ 分别除以 $\sqrt{V_p},\sqrt{D_p}$，由[两角谐波 (2)](phase.md#结论)及 $0.69>343/500$，再恢复定标，便得 (1) 最后一项。取 $3\theta<\delta$ 并留出筛选失败的概率余量，即完成证明。

这里的第二枚窗 $T_v^p f$ 依赖当前角图。尚未得到其逐点高度或对于所有非负弱端的一访下界，也未得到[非线性本征值](circuit.md#非线性映射)的统一正底。若普通核不是牛顿核，则还需另行检查 (2) 的投影比例和二荷余核。
