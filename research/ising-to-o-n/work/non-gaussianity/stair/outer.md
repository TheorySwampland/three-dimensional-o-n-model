# 从首达点的两条外段计密度比

**研究推导，待复核。** 采用[中段的密度比](../armmass/middle.md#由密度比得到的用途)的有限零场铁磁球面，$N=3,4$，初始平方半径为一，度数有界，正边强在固定的正紧区间。用 $w,f$ 作非负起终窗，$\mu=\mu_{w f}$ 为总质量 $G(w,f)$ 的普通桥。停止于第一次到达指定点集 $A$ 的入步，尚不读入步点停留，时刻记作 $u$，未到达则 $u=+\infty$。下文只取起窗支撑不交 $A$ 的情形。目标是控制首达后 $G_p(I_u,f)/G(I_u,f)$ 的上尾，其中 $I_t$ 是位置，$p$ 是只扣掉首达前段后的余图平方半径。

## 先扣两外段

记整条桥寿命为 $\tau$，用 $H(q)=Z(q)\prod_i q_i^{N/2-1}$，$Z$ 为方向配分。在 $u<\infty$ 时，$P,Q$ 分别是 $u$ 两侧的路径及停留，记
$$
     L=\log\frac{H(\mathbf1-T^P-T^Q)H(\mathbf1)}
                       {H(\mathbf1-T^P)H(\mathbf1-T^Q)} ,
    \qquad
     q(t,s)=\mathbf1-T_{[0,t]}-T_{[s,\tau]}\quad(t<s).
$$
未到达时置 $L=0$。由同一密度比对两条路径分别从**原来的两个端点**作时间积分，
$$
            L=\int_{t<u<s}
                 \partial_{I_t}\partial_{I_s}\log H(q(t,s))\,dt\,ds .
                                                                    \tag{1}
$$
$\partial_i$ 指第 $i$ 个平方半径的偏导，第二个时间从终端逆向读。$q(t,s)$ 恰好是两条外段给中段留下的余图。

异点导数的模至多为
$$
                   C D_q(i,j),\qquad
         D_q(i,j)=K_q(i,j)/(q_i^2q_j^2),\qquad
                   K_q(i,j)=\langle z_i^2\bar z_j^2\rangle_q .
$$
见[相隔两步的导数 (2)](../slow/edge.md#一对真实边)和[邻边的处理](../armmass/middle.md#由密度比得到的用途)。同点的导数直接非正。确实只留第 $i$ 个半径可变，由旋转对称可先固定该处方向为第一轴，$\log Z$ 关于 $q_i$ 的变动就是删点图上一枚实磁窗在场强 $\sqrt{q_i}$ 处的对数矩母函数。它关于场强的平方凹，见[实源交错](../amplitude/transverse.md#精确的后验与两条解析界)。径向幂另给非正项。因此 (1) 的正部可用
$$
     C\int_{t<u<s}\mathbf1_{\{I_t\ne I_s\}}
                                   D_{q(t,s)}(I_t,I_s)\,dt\,ds
$$
控制。

## 把中段命中保留成一份核

对任意 $i\ne j$，写 $R_q(i,j)=\mu^q_{ij}\{\text{到达 }A\}$，包括 $j\in A$ 的情形。若 $0\le a_{ij}$ 是给定两外段后可确定的任何权，则有
$$
 \boxed{\begin{aligned}
 &\int d\mu\int_{t<u<s}
             a_{ij}\mathbf1_{\{i\ne j\}} D_{q(t,s)}(i,j)\,dt\,ds\\
 &\quad=2\int d\mu \int_{t<s,\ t<u}
           a_{ij}\mathbf1_{\{i\ne j\}}
             \frac{R_{q(t,s)}(i,j)}{q_i(t,s)q_j(t,s)}
             \frac{G_*(i,j)}{q_i(t,s)q_j(t,s)}\,dt\,ds ,
 \end{aligned}}                                                     \tag{2}
$$
两侧都在实际桥上取 $i=I_t,j=I_s$，$G_*$ 是[末图磁二点](energy.md#两次时间标记与一条额外的桥)。右侧只要求第一条外段没有碰 $A$，不再要求合成路在 $s$ 前碰 $A$。

事实上在 $t,s$ 两处切开，先读 $w\to i$ 和 $f\to j$ 的两条外段，保留第一段不碰 $A$，共同的余图为 $q$。记两条外段的未归一联合测度为 $\Pi_{ij}$。左侧成为
$$
              \sum_{i\ne j}\int a_{ij}
                       R_q(i,j)\frac{K_q(i,j)}{q_i^2q_j^2}
                                                        \,d\Pi_{ij}.
$$
将 $K_q$ 写成两条指定的 $i\to j$ 桥质量乘二。把第一条插回外段之间，还原成一条完整路和两个时间标记，第二条留在末图，即得 (2)。这一步用的是[实际时间的密度 (4)](../traceaxis/active.md#普通链的绝对时间)，所以 $q(t,s)$ 和原来两外段给出的 $q$ 完全相同。

特别当 $a_{ij}=c_{ij}\,\mathbf1_{\{R_q(i,j)\le b_{ij}q_iq_j\}}$，$c,b$ 是确定的逐对非负权，(2) 两侧至多为
$$
         C\sum_{i\ne j} c_{ij}b_{ij}
                     G(w,i)K(i,j)G(j,f).                           \tag{3}
$$
事实上 $q_i(t,s)\ge q_{*,i}$ 这一步还过粗，可直接在 $K_q$ 换成的两条桥里处理。给定完整配对，$q_i$ 至少包含两条中段在 $i$ 各一次接合以及空槽。故 $1/q_i$ 的条件均值至多为该点总次数加一的常数倍，$j$ 同理，两个点的时间表条件独立。
去掉第一外段的不碰限制以后，按[两个点的局部重数](energy.md#停留时间可带对数权)放大 $i,j$ 两处的平方半径，仍得到同一 (3)。

如果只求一个统一的 $b_{ij}$，异点总有 $G_q(i,j)\le C q_iq_j$。给定其它位置，展开与 $i,j$ 接触的有限多条边，角积分在两根实轴外腿的地点都至少再需要一次方向因子，提取对应的两个平方半径后，分子由绝对级数、分母由有界作用控制。故 (3) 允许取 $b_{ij}=C$。若两处都在 $A$ 以下，还可把 $b_{ij}$ 的要求仅放在中段命中质量上，见 (2)。

## 不截中段的一个额外因子

记 $K_{m,q}(i,j)=\langle z_i^m\bar z_j^m\rangle_q$，省略 $q$ 为初图，故 $G=K_1$、$K=K_2$。仍对异点固定两外端，写 $r=q_i q_j$。对固定 $m\ge1$ 与 $0\le a\le m$，
$$
            \int \frac{K_{m,q}(i,j)}{r^a}\,d\Pi_{ij}
                    \le C_m G(w,i)G(j,f)K_m(i,j).                  \tag{4}
$$
确实先忽略逆幂并放开不碰限制，增添 $m$ 条 $i\to j$ 后，所得积分恰为
$$
        \frac1{m+1}
           \langle X_w X_i z_j^{m+1}\bar z_i^m\bar z_f\rangle ,
$$
因为增添的表自身含 $m!$ 种配对，右侧未除以前含 $(m+1)!$ 种。用[两块与抽对](energy.md#两次时间标记与一条额外的桥)分出 $G(w,i)$ 再从 $f$ 抽对，即得 (4)。逆幂的条件矩中现在至少留有 $m$ 次接合和空槽，故逆 $m$ 次矩仍为接合数加一的固定次幂上界。最后按 (3) 同样放大两星。

在一张给定的余图中简记 $g=G_q(i,j)$、$k=K_q(i,j)$、$l=K_{3,q}(i,j)$。有
$$
                    g^4\le r k,\qquad
                         k^2 g\le r l .                             \tag{5}
$$
给定前两轴平方振幅表，令 $\theta$ 为相应圆周角，$c_m$ 为条件期望 $\langle e^{\mathrm i m(\theta_i-\theta_j)}\rangle$。由[双角 Gram 式](../../infrared/sharpness/flow.md#平方恒等式)，
$$
                        c_1^4\le c_2,\qquad
               c_2^2 c_1^2\le c_3 c_1 .
$$
第二式是分别给两份角使用次数二和一，取和角及差角以后得到次数三和一的内积，再作 Cauchy。条件为零的项直接忽略。记带实际振幅的三个条件矩为 $\widehat g,\widehat k,\widehat l$。分别有 $\widehat g^4\le r\widehat k$，$\widehat k^2\widehat g\le r\widehat l$。第一项用 Jensen，第二项用 $\widehat k,\widehat g$ 的振幅单调性及[格条件](../traceaxis/slope.md#其余振幅的条件序)，即得 (5)。

令 $B_{ij}=\int R_q(i,j)\,d\Pi_{ij}$，它就是这对位置在原桥上满足 $t<u<s$ 的二次时间矩。则 (2) 左侧每一对位置的贡献（$a_{ij}=1$）满足
$$
 \boxed{\begin{aligned}
   \int R_q(i,j)\frac{k}{r^2}\,d\Pi_{ij}
       &\le C G(w,i)G(j,f)
                      K_2(i,j)^{4/5} K_3(i,j)^{1/5},\\
   \int R_q(i,j)\frac{k}{r^2}\,d\Pi_{ij}
       &\le C \sqrt{ B_{ij}\,G(w,i)G(j,f) K_3(i,j)}.
 \end{aligned}}                                                     \tag{6}
$$
确实 $R_q\le g$，由 (5) 有 $g^5 k\le r^2 l$，故
$$
          R_q k/r^2\le
             (k/r^{8/5})^{4/5}(l/r^{8/5})^{1/5}.
$$
由 Hölder 和 (4) 得第一行。再只用 $R_q k^2\le r l$，得到 $R_q k/r^2\le R_q^{1/2}(l/r^3)^{1/2}$，用 Cauchy 及 (4) 即得第二行。两行也允许共同保留一项已给两外段就能判断的限制，第二行的 $B_{ij}$ 同时保留它。

按[同根次数的对数凹性](../slow/quartic.md#在剩余背景上移动次数)，$K_3/K_2\lesssim K_2/G\lesssim G$，分母为零时整项已为零。因而第一行相对于 (3) 中取常数 $b_{ij}$，至少得到 $G(i,j)^{1/5}$ 的附加因子。

## 与首达后的上冲比较

对任意 $\lambda>0$，给定达到 $G_p(I_u,f)>e^{2\lambda}G(I_u,f)$ 的前缀，$L\le\lambda$ 的余下质量至多为 $e^\lambda G(I_u,f)\le e^{-\lambda}G_p(I_u,f)$。故
$$
        \mu\{u<\infty,\ G_p(I_u,f)>e^{2\lambda}G(I_u,f)\}
          \le e^{-\lambda}G(w,f)+\lambda^{-1}\int L_+\,d\mu .
$$
与[相反读法](../armmass/middle.md#由密度比得到的用途)的区别在于用哪张余图检验混合导数，不能将两种读法对不同位置的右端直接取较小值。当前得到 (2)–(6)，还未把对全部位置的和估到 $o(G(w,f)\log R)$。
