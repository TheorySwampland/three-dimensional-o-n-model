# 匹配磁振幅时真三荷的传递比等于二荷传递比的三次方

**研究推导，待复核。** 取[真三荷共同尺度](majorization.md#假设与结论)的全部条件。即三维最近邻零场单位球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)及 W，先送热力学极限。二进 $r\le s$ 是可积二荷牛顿纪录，$s g_s/(r g_r)\to1$，内端有该页所列的固定倍数及三荷内向界。记
$$
         c_l=b_l/(\sqrt2\,g_l),\qquad
         \tau_l=\sqrt{k_l}/(\sqrt6\,g_l^{3/2}) .
$$

## 结论

在上述区间，
$$
         \boxed{\quad
             \frac{\tau_s}{\tau_r}
                   -\left(\frac{c_s}{c_r}\right)^3\longrightarrow0 .
              \quad}                                                \tag{1}
$$
若 $c_s/c_r$ 有正下界，误差可作相对误差。没有要求 $c_r,\tau_r$ 或 $r g_r$ 有正下界。若 $c_s/c_r\to0$，此页只给绝对误差，[原有的相对上界](majorization.md#假设与结论)仍适用。

主要步骤是求出两枚远磁腿与一枚近磁腿的混合读数。取非负光滑母窗 $p_0$ 支在 $(2,3)^3$，$(G*p_0)(0)=1$，$G(x)=|x|^{-1}$。令
$$
  h_l(i)=p_0(i/l)/(l^3 g_l),\quad
  B_3(f,g,h)=\tfrac16\langle z_0^3\bar z_f\bar z_g\bar z_h\rangle .
$$
对 $s/r\to\infty$ 有
$$
      \boxed{\qquad
          \frac{B_3(h_r,h_s,h_s)}{\tau_r}
                              -\frac{c_s}{c_r}\longrightarrow0 .
             \qquad}                                                 \tag{2}
$$

## 两种标记测度

取 $s/r\to\infty$，沿子列 $c_s/c_r\to\lambda\in[0,1]$。用[三条前缀](threeprefix.md#末端和已读资料)的 $p=[p_0]=\sqrt{g_r}h_r$，$W=\sqrt{g_r}h_s$，$f=[f_D]$，以及[格点余磁](smoothing.md)的真实轴 $Y$。取光滑 $v\ge0$，正集为原点周围一座开球，闭包 $B\subset Q_{1/10}$。对一条普通桥 $\gamma$，用 $I$ 表留在 $rQ_D$ 内的各段，即按真实格步取极大连续段。访问 $v$ 的切口可唯一确定所在段。记
$$
 L_I=\frac1{r^3 b_r}\sum_i v_i T_i^I,\qquad
 M_I=\frac1{r^3\sqrt{k_r}}\sum_i v_i T_i^I Y_i,\qquad
 M_{I,\epsilon}
        =\frac1{r^3 b_r}\sum_i v_i T_i^I Y_\epsilon(i/r).
$$
这里 $T_i^I$ 是在该段内的实际停留，$v_i=v(i/r)$，$Y_\epsilon$ 为非负光滑核平滑的磁场。无下标 $I$ 表整条桥。只计 $L_I>0$ 的段。从段内按时间标记处沿两端读前缀，恰好读完这段，出步以后的停留不计。若原桥某端就在盒内并已终止，则读完其末次停留。

取桥端 $a,b$，再给一枚普通磁窗 $h$。记 $\widehat\mu_{ab}$ 为桥连同余图重抽，按 $Y$ 的线性磁窗写 $Y_h$。以下两种测度都用真实时间。

* $\nu_2^{ab}$ 在 $\widehat\mu_{ab}$ 上按 $L(v)$ 取切口，在每一时刻用该位置的 $v_i/(r^3 b_r)$ 乘实际时间。读出的两臂分别到 $a,b$。
* $\nu_3^{ab;h}$ 仍在 $\mu_{ab}$ 上取切口，但每一时刻用 $v_i/(r^3\sqrt{k_r})$ 乘实际时间，再在余图 $q$ 上开 $\mu^q_{ih}$ 这一根额外普通桥。$Y$ 现在在**三根臂全读完**以后的余图上重抽。$M_I$ 只用最初两臂的停留与这份 $Y$。

两者恰是从切口 $i$ 开两臂、三臂的读数，分别对 $i$ 乘 $v_i/r^3$ 并除以 $u_2,u_3$，见[普通链的绝对时间](../traceaxis/active.md#普通链的绝对时间)。因此对固定 $D$ 有以下规则。

* 在 $\nu_2^{WW}$ 上读两臂前缀和盒内 $Y$ 时，任意非负有界读数的积分上限不超过 $\nu_2^{ff}$ 的对应上限乘统一常数 $C$。
* 对 $\nu_3^{WW;p}$，若所读的非负有界函数只依赖前两臂的前缀、切口及盒内 $Y$，且交换前两臂不变，则积分上限由
  $$
                  C\left(\nu_3^{ff;p}+2\nu_3^{fp;f}\right)           \tag{3}
  $$
  的对应上限控制。确实把原读数放大为三种臂对的读数之和，即可忘掉末端类型、使用[三臂支配 (1)](threeprefix.md#末端和已读资料)，然后在参考端重新展开。因而无需在停止时预知哪根臂终止于 $p$。

这些规则允许固定参数后任意随格距变化的有界读数。$\nu_2^{WW}$ 的质量及带标记的任意固定磁窗高矩由[同号远腿 (3)](../arrival/remote.md#标记及末图的矩)控制。$\nu_3^{WW;p}$ 的质量有界，用 (3) 在 $D=1$ 即可。

## 对一根磁腿微分

对 $t>0$、任意路径给定的 $0\le c_I\le1$，有精确恒等式
$$
   \int d\widehat\mu_{ab}\sum_I c_I Y_h
                        \frac{\sin(t M_I)}t
             =\int c_I\cos(t M_I)\,d\nu_3^{ab;h}.                   \tag{4}
$$
右侧 $I$ 由标记确定。事实上固定 $\gamma$，对任意一次可微的正弦函数 $\Phi$，在余图读
$$
     \langle Y_h \Phi(M_I)\rangle_q
       =\sum_i \frac{v_iT_i^I}{r^3\sqrt{k_r}}
                 \int d\mu^q_{hi}\,
                        \langle\Phi'(M_I)\rangle_{q-T^{\rm extra}} .
$$
对单项式只须将 $Y_h$ 接向其中一枚腿，余下腿在新余图重抽，按[真实实色配对](../../continuity/real-wick.md#被标记的一条路)即得。固定有限图上代入正弦级数合法。取 $\Phi(x)=\sin(tx)/t$ 给 (4)。取 $t=0$ 按连续值，特别
$$
  J_r:=\int M Y_p\,d\widehat\mu_{WW}=\|\nu_3^{WW;p}\|
      =\frac1{6r^3\sqrt{k_r}}\sum_i v_i
                       \langle z_i^3\bar z_W^2\bar z_p\rangle .       \tag{5}
$$
在 (4) 先固定大 $D$，用
$$
            c_I=c_\delta(L_I),\qquad
            c_\delta(l)=\frac{l}{l+\delta},\qquad t=D^{-3/4}.
$$
以下次序总为固定所有参数先取格距上极限，再取 $D\to\infty$，最后取 $\delta\downarrow0$。中间的平滑半径将在 $D\to\infty$ 以后、$\delta\downarrow0$ 以前去掉。

## 很短的一段

先有
$$
         \lim_{\delta\downarrow0}\limsup_r
            \int (1-c_\delta(L_{I(1)}))\,d\nu_3^{WW;p}=0,           \tag{6}
$$
其中 $I(1)$ 在 $Q_1$ 内停止。由于 $v$ 非负，更大盒内的误差不增。用 (3) 在 $D=1$，只须证参考三臂下 $0<L_I\le e$ 的质量随 $e\downarrow0$ 消失。以 (4) 的 $t=0$ 形式，这份质量即
$$
        \int Y_h\sum_{0<L_I\le e} M_I\,d\widehat\mu_{ab}
          \quad ((a,b;h)=(f,f;p)\ \text{或}\ (f,p;f)).
$$
所有 $M_I$ 两两在给定桥下的内积非负，因为余图二点逐点非负。所以上述积分至多为
$$
 \left(\int M^2\,d\widehat\mu_{ab}\right)^{1/2}
 \left(\int Y_h^2\,\mathbf1_{\{\exists I:\ 0<L_I\le e\}}\,
                                      d\widehat\mu_{ab}\right)^{1/2}.
$$
第一项有界，由[格点余磁 (1)](smoothing.md#二阶逼近)。第二项趋零，由[普通桥的实际曲线](../saturation/zero.md#牛顿平台)及磁高矩。具体地，连续布朗桥几乎处处只有有限个从盒边到达 $B$ 的段，每一次触到球后都立即进入内部，故每个这样的段都有严格正的 $v$ 占时。若一致收敛的格路径有占时趋零的到球段，取触球时刻聚点，在该时刻两侧直至离盒以前的开时间段内必无正占时，与此性质矛盾。几乎必然的进入性质可从有理时刻开始用首次触球及布朗正则性取得，端点均离球有正距。线性插值与分段常值读数相差至多一个格距。由此得 (6)。

## 在三臂测度中去掉余弦

在 (3) 右侧的任一参考测度，取 $\sigma=3/4$。由 (4) 在零和 $t$ 的差，
$$
 \begin{aligned}
  0\le\int c_I(1-\cos(t M_I))\,d\nu_3^{ab;h}
    &\le C t^\sigma\int\sum_I c_I |Y_h||M_I|^{1+\sigma}
                                                       \,d\widehat\mu_{ab}\\
    &\le C t^\sigma
        \left(\int M^2d\widehat\mu_{ab}\right)^{(1+\sigma)/2}
        \left(\delta^{-1}\int L(v)|Y_h|^8
                                     d\widehat\mu_{ab}\right)^{1/8}.
 \end{aligned}                                                       \tag{7}
$$
这里用 $|x-\sin x|\lesssim |x|^{1+\sigma}$，再对段和路径共同作 Hölder，用 $\sum c_I^8\le L(v)/\delta$ 及上一节的非负内积。第一括号在格距极限后对 $D$ 一致有界。第二括号的八次根至多 $C_\delta\sqrt D$，因为余磁窗在标记律下与布朗运动独立，$G(f_D,f_D)=D G(\phi,\phi)$，且 $G*f_D$ 在 $B$ 上一致有界。这里和下文的固定参考窗磁矩均可把每对多出的磁腿作一条额外普通桥，用[多桥乘积律](../saturation/zero.md#牛顿平台)；带紧支时间时用该页的矩和[固定阶上界](../arrival/remote.md#标记及末图的矩)去截断。因 $D^{1/2} t^\sigma=D^{-1/16}$，(3) 把左端的消失传至 $\nu_3^{WW;p}$。

因此依次在格距、$D$、$\delta$ 的极限中，(5) 的 $J_r$ 与下式的差趋零，
$$
       \int \frac{Y_p}{L_I+\delta}
                          \frac{\sin(t M_I)}t\,d\nu_2^{WW}.         \tag{8}
$$
这里刚好用 $\sum_I c_I F_I=\int F_I/(L_I+\delta)\,dL(v)$，右边为按整条桥的 $v$ 时间取标记。三臂只用于转移小占时及余弦误差，并未要求三臂和两臂测度之间有一致可积的密度。

## 用平滑磁窗替换 (8)

在 (8) 中换 $M_I$ 为 $M_{I,\epsilon}/\sqrt3$。对两个正弦的差取绝对值。在给定 $D,\epsilon,\delta$ 下，先截断 $Y_p$，由二臂支配将误差上限交给 $\nu_2^{ff}$，再用带标记的高矩解除截断。按以下两类路径估计参考误差。

* 仅一段触到 $B$ 时，$M_I=M$，$M_{I,\epsilon}=M_\epsilon$。正弦的 Lipschitz 常数抵消 $1/t$，并且标记积分除以 $L_I+\delta$ 后至多为一。因此误差至多
  $$
    \left(\int_{\{\gamma\text{ 触 }B\}}Y_p^2\,d\widehat\mu_{ff}\right)^{1/2}
       \left(\int|M-M_\epsilon/\sqrt3|^2d\widehat\mu_{ff}\right)^{1/2}.
  $$
  第一项的极限有统一上界。参考布朗桥的命中质量为 $O(1)$，因为初窗质量为 $O(D)$，从其支撑命中 $B$ 的概率是 $O(1/D)$，触球后的终点势 $G*f_D$ 有界。第二项在格距极限后随 $\epsilon\downarrow0$ 对大 $D$ 一致消失。确实[平滑证明](smoothing.md#两次时间和普通磁窗)的三项极限及下界中，只需以 $B$ 上的共同上界代替 $\left|(G*f_D)(x)(G*f_D)(y)\right|$ 来估算两个平滑核和 $G$ 的差。
* 若有多个触球段，在 $\nu_2^{ff}$ 上这类事件的质量上极限为 $O(1/D)$。据[实际曲线收敛](../saturation/zero.md#牛顿平台)，只需参考布朗桥按 $v$ 取时间标记后，至少有一侧从标记出发到达 $Q_D$ 边界又返回 $B$。给定标记点 $x$ 后，两侧各为终点窗 $f_D$ 的布朗臂，直至返球的权是返球点处的 $G*f_D$，归一时除以 $(G*f_D)(x)$。两者一致可比。由强 Markov 性和球的命中概率即得上界。格点取上极限时也可先用半径略小的外盒和略大的内球，或直接用有序触及两个闭集的闭事件。带标记的 $Y_p$ 八次矩在格距极限后统一有界。以二上控正弦差并用 Hölder，误差至多 $C_\delta t^{-1}D^{-7/8}$，随 $D\to\infty$ 消失。

固定 $\epsilon,\delta$，还可在替换后去掉正弦，付出的误差在 $D\to\infty$ 时趋零。事实上把
$$
              U_I=M_{I,\epsilon}/\sqrt3,\qquad U=M_\epsilon/\sqrt3
$$
代入 (7) 右侧，端点改为 $W,W$，$h=p$。给定原桥，$U_I$ 的内积仍逐对非负。右侧只需 $\int U^2 d\widehat\mu_{WW}$ 与 $\int L(v)Y_p^8 d\widehat\mu_{WW}$，固定 $\epsilon$ 时由[双远端有标记矩](../arrival/ratio.md#结论)有共同界。平滑窗随位置移动时，先用有限网，误差由固定正磁窗及紧支时间的高矩支付。因此 (8) 可换成
$$
                \int Y_p\sum_I c_\delta(L_I) U_I
                                         \,d\widehat\mu_{WW}.        \tag{9}
$$

## 在平滑式中去掉小占时截断

(9) 与 $\int Y_p U\,d\widehat\mu_{WW}$ 的差按绝对值趋零，次序仍为格距、$D$、$\epsilon$、$\delta$。这里需留意 $\epsilon$ 在 $\delta$ 以前去掉。

给定桥后 $\langle Y_p U_I\rangle_q\ge0$。当 $L_I\ge e$ 时，差至多为 $\delta/e$ 乘全量。全量的格距极限为
$$
     \lim_r\int Y_p U\,d\widehat\mu_{WW}
       =\frac{\lambda}{\sqrt6}
             \int v(x)G(\rho_\epsilon(\cdot-x),p_0)\,dx ,            \tag{10}
$$
由[双远端标记律](../arrival/switch.md#结论)和[两尺度的常数](../arrival/ratio.md#结论)，其中时间单位给 $\alpha=1/\sqrt2$。这在 $\epsilon$ 上有共同上界。

现估 $0<L_I<e$ 的差。先给所求上界再乘一枚 $c_\eta(L_I)$，$\eta>0$。取一枚连续 $0\le\chi_e\le1$，在 $[0,e]$ 为一，在 $[2e,\infty)$ 为零。考虑上界
$$
        \int |Y_p|\sum_I \chi_e(L_I)c_\eta(L_I)|U_I|
                                     \,d\widehat\mu_{WW}.           \tag{11}
$$
这是标记读数，分母 $L_I+\eta$ 固定离零，故可用二臂支配。在两种测度上，对固定的 $D,\eta,\epsilon$ 都有解除有界截断所需的高矩。具体把 $Y_\epsilon(x)$ 在 $x\in B$ 上的上确界用有限个导数的积分范数控制，每个导数都是固定尺度的平滑磁窗，母窗可由共同正大窗控制。实色偶次配对取绝对值并用[标记高矩](../arrival/remote.md#标记及末图的矩)即可，亦适用于热力学上极限。故 (11) 的上极限至多为参考桥上
$$
 C\left(\int U^2d\widehat\mu_{ff}\right)^{1/2}
  \left(\int Y_p^2\sum_I \chi_e(L_I)^2c_\eta(L_I)^2
                                     d\widehat\mu_{ff}\right)^{1/2}
                                                                    \tag{12}
$$
的上极限。这里用给定桥的非负内积来估 $\sum_I U_I^2$。

第一项由[平滑二阶式](smoothing.md#两次时间和普通磁窗)对 $D,\epsilon$ 一致有界。第二项在固定 $\eta$ 时，由 $\sum c_\eta(L_I)^2\le L(v)/\eta$ 可用时间高矩。取格距极限后，至多为参考布朗桥上 $G(p_0,p_0)$ 乘占时不超过 $2e$ 的触球段数的积分再开方。为说明取段的连续性，几乎处处参考路径在有限总时长内只能有有限个从 $B$ 到盒边的穿越，每个触球段都进入球内部，两段之间也必到盒外部。后一点从有理时刻起用到达盒界后的即时出盒可得。因而一致收敛下触球段不会额外分裂或合并；其 $v$ 积分收敛，靠近盒界的微小出入不触及 $v$。同样可先在有限时长截断上用闭事件取上界。$Y_p^2$ 通过额外一条普通桥给出所写因子。

参考桥上所述段数的积分在 $D\to\infty$ 后随 $e\downarrow0$ 消失。确实从初窗到首次命中 $B$ 的质量有界，后续每次出 $Q_D$ 再返球都付 $O(1/D)$，最终接回 $f_D$ 只付有界势，故第二段及以后的总数积分为 $O(1/D)$。从首触球点到离开一座固定小盒以前，$v$ 占时几乎必然严格正，余下终点只收有界势。这里小盒严格包含 $B$。正占时的下尾对球面起点一致，因可取同心小球代替小盒，另以一枚在 $B^\circ$ 内严格正、径向对称的光滑下界替代 $v$，或直接在本页开头选径向的 $v$。以下就取径向的 $v$。

这个上界不含 $\eta$。为从 (11) 回到不带 $c_\eta$ 的小段读数，先固定 $D,\epsilon$。所漏的绝对值在任一格距至多为
$$
      C\int\frac{\eta}{L_I+\eta}\,
               |Y_p|\sup_{x\in B}|Y_\epsilon(x)|\,d\nu_2^{WW}.
$$
由上述固定参数的高矩及二臂支配，该式在格距极限后随 $\eta\downarrow0$ 消失。在参考标记下 $L_I>0$ 几乎处处，由同一实际曲线收敛即可。故 $\eta$ 可先送零，留下 (12) 的统一上界。取 $e=\sqrt\delta$，结合大段界证毕。

## 回到格点和任意两尺度

由 (5)–(10)，对上述任一径向窗 $v$ 有
$$
          J_r\longrightarrow\frac{\lambda}{\sqrt6}
                                      \int v(x)(G*p_0)(x)\,dx .     \tag{13}
$$
取 $v$ 积分一、支在半径 $\zeta$ 内。将 (5) 中每个 $i$ 平移到零，$p,W$ 在各自母窗单位下的改变量由 $C\zeta$ 倍固定非负光滑大窗控制。替换代价在 $\sqrt{k_r}$ 单位为 $O(\zeta)$。确实对共用大窗用非负配对及[三荷二远腿上界 (6)](majorization.md#交错后的乘积比较)，大窗都可取支在严格正卦限，中心势各与原规范同阶。再送 $\zeta\downarrow0$，由 $\sqrt{k_r}=\sqrt6\,\tau_r g_r^{3/2}$ 得 (2)。

最后取任一子列使 $c_s/c_r\to\lambda,\ \tau_s/\tau_r\to q$。两者都在 $[0,1]$ 中，见[相对比较 (1)](majorization.md#假设与结论)。用同一页的固定倍率和单外腿结论，(2) 给出
$$
      B_3((h_r+t h_s)^3)/B_3(h_r^3)
                   \longrightarrow 1+3t+3\lambda t^2+q t^3 .
$$
有界倍率时两比均趋一。该极限多项式可写作 $\prod_{j=1}^3(1+\nu_j t)$，$\nu_j\ge0$，因有限图实根、系数非负且一次系数有界。令 $\xi_j=\nu_j-1$，则
$$
     \sum_j\xi_j=0,\qquad \sum_j\xi_j^2=6(1-\lambda),\qquad
     q=1-3(1-\lambda)+\xi_1\xi_2\xi_3 .                             \tag{14}
$$
特别 $|q-\lambda^3|\le C(1-\lambda)^{3/2}$。

若 $\lambda=0$，原相对比较已给 $q=0$；若 $\lambda=1$，(14) 即可。对 $0<\lambda<1$，固定正整数 $n$。由[共同纪录向外延续](majorization.md#向外延续三荷纪录)，所有中间二进尺度都满足本页假设，且相邻 $c$ 比一致趋一。故可依次取 $c_d/c_r$ 首次降至 $\lambda^{j/n}$ 以下的二进尺度，$1\le j<n$，补上首尾 $r,s$。连续两点的 $c$ 比都趋于 $\lambda^{1/n}$。在有限个端点上再取子列使各段 $\tau$ 比收敛，按 (14) 每段极限与 $\lambda^{3/n}$ 相差至多 $C(1-\lambda^{1/n})^{3/2}$。这些极限都不大于一，故乘积给
$$
               |q-\lambda^3|\le C n(1-\lambda^{1/n})^{3/2}.
$$
送 $n\to\infty$ 即得 (1)。这一细分只用于有正下界的两端比，不将无穷多段的格距误差相加。
