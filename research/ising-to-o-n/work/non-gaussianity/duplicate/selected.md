# 一访位置上任意后选格点窗的等号

**研究推导，待复核。** 在[一访绝对连续性](trianglepair.md)以后，正根处的格点一访等号可以在每个标记位置分别选择任意格点子窗。主桥格点终点与末图新增桥的一访的分离也允许在看到该位置后再给新桥两端各选子窗。两枚自选窗之间的末图二点不能直接套用固定一端的整行估计。下面从正负两种活动腿中消掉同一份辅助桥积分，再用末图的四阶亏损消去一个仿射项。

## 结论

三维最近邻零场单位球面，任意固定有限整数 $N\ge3$。在偶周期磁化率端点先取该温度的周期热力学极限，假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录及磁链共同子列。按[格点一访的记号](../returnpath/point.md#设置与记号)，主桥 $w\to F$ 在任一未读完的真实前缀停法给出报告 $\omega$，活动点 $i$，当前图 $q$，$h=V_q(i,F)$，读完的图为 $p$，真实终点 $I$。两窗是固定非负非零光滑紧支磁窗，$G(F,F)=1$。记
$$
 \begin{aligned}
    \chi_a&=a_I/F_I,\qquad L(a)=\mathbb E_\omega\chi_a,\qquad
       d=(V_q(F,F)-1)_+,\qquad M(a,b)=\mathbb E_\omega V_p(a,b),\\
    B^p_x(a,b)&=\tfrac12\langle z_x^2\bar z_a\bar z_b\rangle_p,
     \quad C_x(a,b)=\mathbb E_\omega B_x^p(a,b),\qquad B_x=B_x^q,\\
    m_x(b)&=\mathbb E_\omega T_x\chi_b,\qquad
    U_x=B_x(F,F)+C_x(F,F)+m_x(F).
 \end{aligned}
$$
$T_x$ 是余路在 $x$ 的未定标时间，$z=s^1+\mathrm i s^2$ 乘实际半径。$\sum_K$ 表 $x/R$ 在固定定标紧区的格点和，$m_R=R^3b_R$。下式的所有上确界均在 $0\le a,b,c\le F$ 上取，各格点在给定报告后独立选择。

$$
 \boxed{\begin{aligned}
   &\frac1{m_R}\sum_K\sup_{a,b}
       \mathbb E_\omega\!\left[T_x
              |V_p(a,b)-M(a,b)|^2\right]\xrightarrow{\Pr}0,\\
   &\frac1{m_R}\sum_K\sup_{a,b,c}
       \left|\mathbb E_\omega[(\chi_a-L(a))B^p_x(b,c)]\right|
                                                \xrightarrow{\Pr}0,\\
   &\frac1{m_R}\sum_K\sup_{a,b}
       \left| B_x(a,b)-C_x(a,b)
               -d\{L(a)m_x(b)+L(b)m_x(a)\}\right|\xrightarrow{\Pr}0 .
 \end{aligned}}                                                      \tag{1}
$$
第一行及第二行的上确界也在外层一次均值趋零。第二行允许主桥终端测试在给定两枚子窗后再选。对新增桥的两个端点仍是乘积测试。第一行的 $M$ 保留前缀预测，不要求它对两枚同时自选的窗等于初图值。

## 未加标记的指数

保留 $U_x/m_R$ 加权的联合聚点。总权紧，由[一访夹逼](../overlap/heat.md#结论)、[末图系数](../overlap/heat.md#从末图传回的两份系数)及时间高矩。先截其总量，故按报告依概率趋零的误差仍可取零。把各个上确界的近似最优窗连同 $F$ 放入固定长度的测试表，取实线性组合。记格点处的 $B,C,m$ 为除以 $U_x$ 的聚点，$M,d,L$ 等也用原字母记极限。

对每份报告及所选格点，$M$ 是这张有限窗表上的同一个双线性型。按[两枚任意子窗 (1)](../returnpath/phase.md#有限图结论)，
$$
   \operatorname{Var}_\omega V_p(a,b)=o(1),\qquad
              V_q(a,b)=M(a,b)+d L(a)L(b)+o(1).
$$
误差上界只看主窗方差和条件平均的末图亏损，故允许按 $x$ 另选子窗。这里尚未在方差内乘 $T_x$。由于末图的主窗亏损趋零，[全部受控配对](../arrival/linear.md#结论)使末图磁配分在条件一次均值下逐系数趋于 $e^{M(a,b)}$。用任意更大固定次磁矩控制尾部。按[两列的根交错](../returnpath/phase.md#一次变终窗及一侧荷源)，当前图及插入 $z_i/h,\bar z_i/h$ 的配分依次为
$$
                 e^{M(a,b)}
                    \big(1+d L(a)L(b),\, L(b),\,L(a)\big)
                                                               \tag{2}
$$
的渐近式。活动腿式也直接由末图读出。沿正窗对先取 $a,b$ 均在 $F$ 的两个固定正倍数间，再作解析延拓。

## 带一枚标记

记 $E=e^{z_a+\bar z_b}$。将下列三个插入式统一除以 $U_x$，有
$$
 \begin{aligned}
   \langle z_x^2 E\rangle_q/U_x
       &\ \longrightarrow e^{M(a,b)}
                          \{B(b,b)+D(a;b^3)\},\\
   \langle z_i z_x^2 E\rangle_q/(hU_x)
       &\ \longrightarrow e^{M(a,b)} H(b;b,b),\\
   \langle\bar z_i z_x^2 E\rangle_q/(hU_x)
       &\ \longrightarrow e^{M(a,b)}
                          \{2m(b)+J(a;b,b)\}.
 \end{aligned}                                                      \tag{3}
$$
这里 $H(a;b,b)$ 是 $\mathbb E_\omega[\chi_a B_x^p(b,b)]/U_x$ 的聚点，$D,J$ 表所示双次数的多项式。次数及复紧集一致性照[逐格系数的交错](../returnpath/point.md#格点系数极限)，以 (2) 的 $M$ 代初图磁核。第二行的三枚同号腿不增加非消失根数。第三行从单枚反号活动腿起，增加两次偏导时原点幂先减一再增一，故只可能多一枚根。各行所需低阶有界性沿用同处证明，新增的
$\mathbb E_\omega[T_x V_p(F,F)]/U_x$ 按总和由时间矩和末图磁矩有界，故按所用测度紧。所选任意窗都受主窗支配。

末行中直接从 $\bar z_i$ 走向 $a$ 的部分是末图新增桥在 $x$ 的一访，主桥经过 $x$ 以后走向 $b$ 则给主桥时间，两种标签次序。读双次数 $(1,2)$ 并移去指数后，
$$
      J(a;b,b)=H(a;b,b)
         +2\lim \frac{\mathbb E_\omega[T_x\chi_b
                              \{V_p(a,b)-M(a,b)\}]}{U_x}.
                                                               \tag{4}
$$
在 $a=F$ 时最后一项为零，这是唯一先使用的带时间行恢复。确实[末图整行 (2)](terminal.md#任意子窗的末图配分)允许在乘主桥紧区时间后取全部子窗的上确界。把初图行换成报告预测行也成立，按条件 Jensen 及紧区时间高矩即可。故 $J(F;b,b)=C(b,b)$。

对 (3) 的末行与原反号活动腿取乘子 $1+t z_x^2/U_x$，$t>0$。按[实稳定的两次微分](../overlap/marker.md#两份-rayleigh-约束)，旋到纯虚参数并移去公共指数后，
$$
                   L(a)+2t m(b)-t J(a;b,b)
$$
实稳定。沿 $b\mapsto v b$，对 $a$ 的 $F$ 方向和 $v$ 作实边界 Rayleigh，关于实 $a$ 的仿射式一次部分必须消失。与[两枚标记末步](predecessor.md#较晚位置不能有较早的常规访问)相同，得
$$
                         J(a;b,b)=L(a)C(b,b).                      \tag{5}
$$

## 两行相减

现在取 $F\le b\le2F$，在 (3) 两枚活动腿的行中令两列都沿 $s b$。第二行的主活动腿只能接普通磁端，其后保留新增桥在 $x$ 的时间及扣完两条桥以后的整份磁配分。第三行中主活动腿直接接普通磁端的部分与它**逐图完全相同**，由磁源同窗及共轭即可。剩下的是主桥在 $x$ 切开。故将第三行减第二行，再除以 $2s$，令 $r=s^2$，得到
$$
 \frac1{U_x}\mathbb E_\omega
       [T_x\chi_b\langle e^{s z_b+s\bar z_b}\rangle_p]
       \ \longrightarrow\ e^{rM(b,b)}
                 \left[m(b)+\tfrac r2
                      \{L(b)C(b,b)-H(b;b,b)\}\right].
                                                                  \tag{6}
$$
只需读到 $r^2$。取左边关于 $r$ 在零处的函数值、一阶及二阶导数。它们是所说带权测度下 $1,V_p(b,b),V_p(b,b)^2$ 的积分，最后一项还要扣末图亏损。该扣项趋零，因为在 $0\le b\le2F$ 上至多为 $16$ 倍主窗亏损，乘紧区总时间后仍有末图恢复。按 (6) 作关于 $M(b,b)$ 的中心二次矩，常数项和仿射项同时消掉。因此
$$
        \frac{\mathbb E_\omega[T_x\chi_b
                         (V_p(b,b)-M(b,b))^2]}{U_x}\longrightarrow0 .
$$
$\chi_b\ge1$，所以可以删去它。对任意两枚子窗 $a,b$，将 $F,F+a/2,F+b/2,F+(a+b)/2$ 的四个平方作差，就证明了 (1) 首行。由 (4) 及 Cauchy 得 $H=J$，再用 (5) 得第二行。两式可从加权聚点回到总和，因对应的绝对误差和由条件的紧区时间乘末图磁高矩或新增桥紧区时间控制，均一致可积。具体可将超过 $M$ 的末图方差或时间先剪去，剪去的总量依高矩一致小，余下的误差除以 $U_x$ 有固定上界。

## 当前图的一访

余下按[单格点的反号比较 (5)](../returnpath/point.md#反号活动腿给出一个等式)作代数。正号活动腿的 Rayleigh 给 $D(a;b^3)=d L(a)H(b;b,b)$。在 $d=0$ 时同一结论也成立，因其一次项非负而 Rayleigh 要求它非正。用已得的 $H=J$，对任意正 $b$、$t\ge0$ 有
$$
       (1-t C(b,b))
           \big(1-t[B(b,b)-2d L(b)m(b)]\big)\ge0 .
$$
在 $C(F,F)>0$ 时两个括号必须同时过零，给出第三行的等号，再作极化。若 $C(F,F)=0$ 且 $d=0$，由非负性也有 $B(F,F)=0$，子窗同理。$N=3,4$ 在 W 下的全部前缀都已是 $d=0$，见[首根缺口](../spur/lock.md#第一枚根不能单独消失)。$N\ge5$ 时按[任意端窗的一访绝对连续性 (6)](terminal.md#一访绝对连续性不需同一终窗)，$C(F,F)=0$ 迫使 $m(F)=0$，因而同样没有额外项。这证明 (1) 末行。
