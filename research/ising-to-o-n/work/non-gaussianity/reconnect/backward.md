# 从任意外窗向内选壳得到固定阶荷的常数比较

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先取热力学极限。假定 W，即按方差定标的各磁场子列极限的四点满足 Wick 分解。沿用[负二荷的同号比较](relation.md)中的 $z,V,g_R,b_R,c_R$，其中
$$
      A_R=R g_R,\qquad c_R=b_R/(\sqrt2\,g_R).
$$
这里 $A_R$ 只表示普通磁振幅。$A_R,c_R$ 都可趋零。下文只在每一步的两个端点要求纪录和牛顿近似，不需要[轨道平移](../replica/strip.md)中用到的更小半径。

## 单步比较

固定 $1<\rho<3/2$、$C_0<\infty$。称二进半径 $R$ 合格，若
$$
             b_l\le C_0(R/l)^\rho b_R\qquad(1\le l\le R).
$$
记录牛顿近似的误差
$$
 \epsilon_R=\sum_{j\ge2}2^{-j}
       \min\left(1,\,
         \sup_{R/j\le|x|\le jR}
                \left|\frac{V(0,x)}{g_R}-\frac R{|x|}\right|\right),
$$
其中 $|\cdot|$ 为欧氏范数。在合格半径上，$\epsilon_R\to0$ 正是[牛顿平台](../plateau/selector.md)所需的普通核条件。

固定 $0<a<b<\infty$，令 $I_R=\{x:a R\le |x|\le b R\}$。取非负光滑函数 $f$，非零且紧支在该开环带的定标内部，记
$$
      h_R(x)=\frac{f(x/R)}{\sum_y f(y/R)V(0,y)},\qquad
      \mathcal H_R=\left\{h\ge0:\ \operatorname{supp}h\subset I_R,\
             V(0,h)=1,\ \|h\|_\infty\le\frac{C_*}{R^3g_R}\right\}.
$$
取 $C_*$ 充分大，使在充分大且 $\epsilon_R$ 充分小的合格半径，$2\|h_R\|_\infty\le C_* /(R^3g_R)$。这只需外环带的二点下界。给非负窗 $h$ 和整数 $j\ge1$，写
$$
       a_j(h)=\frac{\langle z_0^j\bar z_h^j\rangle}{j!},\qquad
              m_j(R)=\min_{h\in\mathcal H_R} a_j(h).
$$
$m_j(R)>0$，因为在有限支撑上允许的窗组成紧集，每一非零正窗的固定阶矩为正。后者也可在展开中只取同一个反端点，用固定有限路径的正项。

给任意固定整数 $K\ge2$ 和任意 $\eta>0$。存在 $\delta>0,R_0<\infty,C<\infty$，使对合格的 $R_0\le r\le s$，只要
$$
 \epsilon_r+\epsilon_s+
      \left|\frac{A_s}{A_r}-1\right|
           +\left|\frac{c_s}{c_r}-1\right|\le\delta,              \tag{1}
$$
则对每一个 $h\in\mathcal H_s$ 都有同一份 $E\subset I_r$，满足
$$
 \begin{gathered}
    |I_r\setminus E|\le\eta |I_r|,\qquad
    \widehat h_r=\frac{h_r\mathbf1_E}{V(0,h_r\mathbf1_E)}
                              \in\mathcal H_r,\\
    \boxed{\qquad
       a_j(h)\ge C^{-1}a_j(\widehat h_r)\qquad (1\le j\le K).
     \qquad}                                                       \tag{2}
 \end{gathered}
$$
另给固定 $L<\infty$ 时，在 $1\le s/r\le L$ 上只须 $\epsilon_r+\epsilon_s\le\delta$，常数可依赖 $L$。不要求外窗光滑、径向、在小盒上有正下界或预先独立于其它尺度的选点。

特别 $m_j(s)\ge C^{-1}m_j(r)$。对任意合格半径列
$R_0\le r_0<\cdots<r_n$，若每一相邻对满足上述条件之一，取同一组常数，则
$$
      \boxed{\qquad
           a_j(h)\ge C^{-n}m_j(r_0)
                       \qquad (h\in\mathcal H_{r_n},\ 1\le j\le K).
             \qquad}                                                \tag{3}
$$
这里可以先给出最终外窗，再以 (2) 输出的内窗作为下一次的外窗。每次都从本层的原始 $h_r$ 重新删点，删除比例无需沿途相加。若一段内 $\epsilon_R$ 均小且两种振幅比均接近一，首尾之间只付一次 $C$，不论中间有多少层。相邻两段的分界若只差固定多层，可用有界倍率的比较。

## 需要的平均输入

先沿满足 $r\to\infty$、(1) 左侧趋零的任意一列，或沿半径比有固定上界且 $\epsilon_r+\epsilon_s\to0$ 的一列证明。可以进一步取 $s/r\to\infty$ 或 $s/r$ 趋于有限值。令
$$
   g=g_r,\quad c=c_r,\quad
   P=\delta_0/\sqrt g,\quad Y_i=\delta_i/\sqrt g,\quad W=\sqrt g\,h,
   \qquad
   M(H)=\left\langle\prod_{F\in H} z_F\,e^{\bar z_W}\right\rangle .
$$
$M(P^j)=a_j(h)$。对 $i\in I_r$ 写 $\phi_i=V(Y_i,W)$，则
$$
  \phi_i\asymp1,\qquad a_2(h)\asymp c,\qquad
   \frac1{|I_r|}\sum_{i\in I_r}
       \left|\frac{M(P^j,Y_i^2)}
                   {a_j(h)c\,\phi_i^2}-1\right|\longrightarrow0
                   \qquad(1\le j\le K).                            \tag{4}
$$
本节以后的两节证明它。也需要以下两点在同一尺度的上界，$x,y\in I_r$，
$$
 \begin{aligned}
    U_2(y)&=\langle z_P^2\bar z_{Y_y}^2\rangle\asymp c^2,\\
    \left\langle z_P^2 z_{Y_x}^2\bar z_{Y_y}^2 e^{\bar z_W}\right\rangle
             &\lesssim c^3 D^{2\rho},
          \qquad D=\frac r{1\vee(|x-y|_\infty\wedge r)} .
 \end{aligned}                                                      \tag{5}
$$
第一行用[分离二荷 (3)](../tensor/apply.md#结论)。第二行有三个二荷和两枚同号普通腿。$s/r\to\infty$ 时用[逐根远腿 (1)](../arrival/remote.md#任意固定数目的同号远腿)，每根外腿与 $W$ 求和再乘 $\sqrt g$ 为 $O(1)$，因为 $\sum_w h(w)V(0,w)=1$ 且 $V(0,w)\asymp g_s$。每枚二荷按普通单位付 $O(c)$，最近邻权只在 $x,y$ 上有两份 $D^\rho$。$s/r$ 有界时 $W$ 的高度 $\lesssim 1/(r^3\sqrt g)$，这是因为 $g_s/g_r$ 在两端的固定倍率内有上下界。用[普通窗与二荷逐腿界 (1)](../offdiagonal/window.md#结论)，其中 $\mathcal B(d)=\max_{l\le d}(l/d)^\sigma b_l$，可固定 $3/2<\sigma<3$，在合格半径有 $\mathcal B(d)\lesssim b_r(r/d)^\rho$。若 $x=y$，把该处四枚腿拆成普通腿逐对抽取，仍留原点双荷按[同点双抽取 (2)](exchange.md#同点双抽取也只付多项式)一起抽取。其伙伴在 $I_r$ 或是 $W$，费用 $O(c)$ 由[外端估计 (2)](../arrival/remote.md#任意固定数目的同号远腿)或[普通窗估计 (3)](../offdiagonal/window.md#把窗当作单腿)及分离三点。其余两对各付 $O(1/g)\lesssim c r^\rho$，末步用 $b_1>0$。这给同点时的 (5)。

## 两半径分离时允许外窗任意取值

先设 $s/r\to\infty$。证明[稀少同号表的平均双标记 (1)](../replica/reserve.md#结论)在此处的外窗类仍成立。只需将该页的正光滑抽点密度取为在定标的 $I_r$ 上有严格正下界的一份。以下 $w$ 为 $I_s$ 中的单点，令
$$
                 \nu(w)=h(w)V(0,w).
$$
这是概率，$\max_w\nu(w)\lesssim s^{-3}$。$i/r$ 在任意固定紧区时，$V(i,w)/V(0,w)\to1$ 一致，所以 $\phi_i\to1$。每一根 $\bar z_W$ 是以 $\nu$ 混合的 $\sqrt g\,\bar z_w/V(0,w)$。一根外腿的[整盒磁预测 (1)](../arrival/flux.md#两个远端可分别取真实预测)对单点一致，因而对混合也成立。

两根外腿用同一概率独立混合。距离至少 $\epsilon s$ 的外点对上，[双远端 (2)–(3)](../arrival/square.md#结论)和[混合矩的有限差商 (3)](../arrival/mixed.md#将有界读数微分回有限阶)可以逐点对使用。这里非对角无迹矩阵的实际切口及从特征函数回到有限阶矩的论证同[两枚远腿的矩](../replica/reserve.md#只需两枚远腿的矩)，只须保留两种接入编号的平均。极限与位置无关，对固定 $\epsilon>0$ 一致，否则选取失败点对即违反该逐点结论。近于 $\epsilon s$ 的点对总质量至多 $C\epsilon^3+o(1)$。在这些位置只用[任意同号远腿的上界](../arrival/remote.md#任意固定数目的同号远腿)及其去对角求和，每个所需固定阶的内窗矩绝对值一致有界，包括两外端重合。故先令半径趋于无穷，再令 $\epsilon$ 趋于零，得到[头三项 (2)](../replica/reserve.md#只需两枚远腿的矩)和该页用到的普通两桥质量。

再说明相应的单点双标记。对 $i/r$ 在该抽点密度的支撑中，外点对分离时在 $s$ 级用[分离磁链](../tensor/apply.md#结论)及 $c_s/c_r\to1$，近处用同一远腿上界，即有
$$
            \frac{M(Y_i^2)}c\longrightarrow 1                       \tag{6}
$$
对 $i$ 一致。对 $i=0$ 亦然，故 $a_2(h)\sim c$。取[平均双标记证明](../replica/reserve.md#只需两枚远腿的矩)中的固定光滑内窗 $U$，其牛顿势在抽点区域恒一。混合项
$$
          L_i=\langle z_{Y_i}^2\bar z_U\bar z_W\rangle/(2c)
$$
只须按抽点概率趋一。确实其均值趋一由头三项中的一次项给出。关于 $t$ 的 $\langle z_{Y_i}^2\bar z_{U+tW}^2\rangle$ 实根且系数非负，故
$$
 L_i\ge\frac1{2c}
   \sqrt{\langle z_{Y_i}^2\bar z_U^2\rangle
         \langle z_{Y_i}^2\bar z_W^2\rangle}=1+o(1)
$$
中的误差对 $i$ 一致，利用纯内端的分离磁链及 (6)。于是 $L_i\to1$ 在一次范数中成立。上界 $L_i\lesssim1$ 由[单远端与内窗 (2)](../arrival/remote.md#任意固定数目的同号远腿)。全程无需平移粗糙的 $W$。

现在对每一固定份数的抽点表，原证明[从头三项到全部远腿](../replica/reserve.md#从头三项到全部远腿)中的上界 (3) 依概率成立，且系数仍一致有界。取系数向量的任一分布聚点，同一多项式上界几乎必然成立，所以头三项的均值和负实根性质仍迫使聚点为 $(1+t)^d$。再用[逐点冻结第一枚](../replica/reserve.md#每个点先冻结一枚)原样给 (4)。这里最初的正表 $P^j$ 可以有任意小的质量。

## 有界倍率上的任意外窗

设 $1\le s/r\le L$。定标离散测度
$$
            \sigma_r=g\sum_w h(w)\delta_{w/r}
$$
总质量在两个正常数之间，支在固定环带，每个原子至多 $C_L r^{-3}$。取任一弱收敛子列，极限 $\sigma$ 有有界密度。记 $\phi=G*\sigma$，$G(x)=|x|^{-1}$。则在任一固定紧区上一致有
$$
       V(Y_i,W)=\phi(i/r)+o(1),\qquad
                M(Y_i^2)=c(\phi(i/r)^2+o(1)).
                                                                    \tag{7}
$$
更一般地，固定有限表的 $i_1,\ldots,i_n$ 相互距离至少 $\epsilon r$，$e_a\in\{1,2\}$，$l=\#\{a:e_a=2\}$，则
$$
       c^{-l} M(Y_{i_1}^{e_1},\ldots,Y_{i_n}^{e_n})
                =\prod_a\phi(i_a/r)^{e_a}+o(1).                    \tag{8}
$$

核对此处的分离极限。离开普通窗腿与固定点、普通窗腿彼此间的近对角时，直接用[分离磁链 (2)](../tensor/apply.md#结论)和[二荷识别](../plateau/selector.md)，同号正腿只能接负磁窗。每枚正二荷在除以 $c$ 后给同点的两枚磁腿，系数为一，全部编号配对抵消指数的阶乘。紧区上的核一致收敛，故磁窗可按任意上述弱收敛测度求和。

近对角部分也可用一份光滑窗的结论。取一份固定的非负光滑磁窗，在定标外环带严格大于 $C_L$。所有格点配对非负，限制任一普通点靠近固定点或另一普通点的部分都由这份大窗的对应部分控制。对只有双荷固定点的表，这正是[体积窗的去对角](../offdiagonal/window.md#排除一枚磁腿碰到二次标记)。若还含普通正点，先在[逐腿证明](../offdiagonal/window.md#把窗当作单腿)中给这些格点各付 $\sqrt g$，在本页定标后为一。确实固定点相互分离，其间普通二点为 $O(g)$，每根与磁窗的二点为 $O(\sqrt g)$。双荷中心在固定比例处选辅助腿，与固定普通点相关的三点仍用[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)或上述体积窗 (3)。若一枚窗限制到边长 $\tau r$ 的小盒，它与任何固定普通点的二点还多付 $O(\tau^{3-\sigma_0})$，由[普通增长 (1)](../twoplane/regular.md#结论)的行和，任取固定 $3/2<\sigma_0<3$。小盒对双荷的节省同原证明。先排除普通窗碰固定点，余下普通腿互碰由逐腿权的局部一致可积性排除。以上对任一收敛的分离位置列都成立，给出 (7)–(8)。同号 Rayleigh 把各固定位置组分开，(7) 还给 (8) 左侧在不要求分离时的一致上界。

由规范 $\phi(0)=1$，且 $\phi$ 在所用紧区有一致正下界及有限上界，故 $a_2(h)\sim c$。置 $J_i=Y_i/\phi_i$，$\pi$ 为 $I_r$ 上均匀概率。任取固定 $n$ 枚独立 $\pi$ 点。它们在极限中互异，故将 (8) 的 $Y$ 换成 $J$ 后，左端趋一，按概率及一次范数成立。以下给出[逐点冻结](../replica/reserve.md#每个点先冻结一枚)在本规范的具体用法。

记 $\ell_D(F)=M(D,F)/M(D)$，$S_D(F,F)=\ell_D(F)^2-M(D,F^2)/M(D)$。取 $Q$ 包含每个抽到的 $J_{i_a}$ 一枚，$F=\sum_{a=1}^n J_{i_a}/(nc)$。(8) 给 $\ell_Q(F)\to1$，在 $M(Q,F^2)$ 只保留不同编号的两处，得 $S_Q(F,F)\le 1/n+o(1)$，均依概率。由[删行估计 (1)](../replica/coefficient.md#一个带号方向)和逐一撤去其它固定标签的 Rayleigh，
$$
      \frac1n\sum_{a=1}^n\frac{\ell_{P^j,J_{i_a}}(J_{i_a})}c
          \ge \ell_{P^j,Q}(F)
          \ge 1-\sqrt{j/n}-o(1).
$$
左侧每项由 (7) 至多 $1+o(1)$，故先取均值再送 $n\to\infty$，得 $\ell_{P^j,J_i}(J_i)/c\to1$ 于 $\pi$ 的一次范数。又由 (8) 对两枚普通点，$S_\varnothing(\sum\pi_i J_i,\sum\pi_i J_i)\to0$，同一删行估计和 $\ell_{P^j}(J_i)\le1$ 给 $\ell_{P^j}(J_i)\to1$ 于相同范数。相乘即得 (4)。所有步骤只需固定阶的删行和各项上界，无需 $a_j(h)$ 的统一下界。

## 从好点内再删掉时间过长的点

取 $\eta_0\le\eta$ 充分小，使任意 $|I_r\setminus E|\le\eta_0 |I_r|$ 都给 $V(0,h_r\mathbf1_E)\ge1/2$。只用 $h_r$ 的高度和环带二点上界。由 (4)，存在 $E_0\subset I_r$，删去比例趋零，对所有 $y\in E_0$ 同时有
$$
             M(P^j,Y_y^2)\gtrsim c\,a_j(h)
                    \qquad(1\le j\le K).
$$
也有 $M(P^j,Y_y)\lesssim a_j(h)$，由同号 Rayleigh 及 $\phi_y\lesssim1$。因此[负二荷的同号比较 (2)](relation.md#在同一个真点保留两枚负腿)中用轨道取得的输入已经满足。只在这些 $y$ 上使用该处的交错，对每个 $3\le j\le K$ 得
$$
 \begin{aligned}
        \lambda_j(Y_y)&\lesssim t_j(y),\\
        U_j(y)&\lesssim c\,a_j(h)\, t_j(y)t_{j-1}(y),\\
    t_j(y)&=\mathbb E_j T_y^1/b_r,\qquad
    U_j(y)=\langle z_P^j\bar z_{Y_y}^2 e^{\bar z_W}\rangle .
 \end{aligned}                                                      \tag{9}
$$
$\mathbb E_j$ 用 $j$ 条指定 $P\to W$ 臂归一，$\lambda_j(Y_y)$ 是 $a_j$ 在相应反端的对数导数除以 $j$。$j=2$ 的第一式同样成立。任意固定阶都可用，因为原来限制 $j\le4$ 的六点轨道在此不再使用。

写
$$
     B_j(x,y)=\frac{\langle z_P^j z_{Y_x}^2\bar z_{Y_y}^2
                                      e^{\bar z_W}\rangle}{a_j(h)} .
$$
由 (5) 及 $a_2(h)\gtrsim c$，$B_2(x,y)\lesssim c^2 D^{2\rho}$。在平面负源中固定 $Y_y$ 两枚再特化 $W$，同号正腿仍有 Rayleigh。将[一枚额外普通腿 (4)](relation.md#一枚额外普通腿)连续用于两枚 $Y_x$，第二次保留前一枚为共同背景，得
$$
       a_j(h) B_j(x,y) U_2(y)
            \le U_j(y) a_2(h) B_2(x,y).
$$
故 $y\in E_0$ 时
$$
      B_j(x,y)\lesssim c^2 t_j(y)t_{j-1}(y) D^{2\rho}
                           \qquad(3\le j\le K).                   \tag{10}
$$
此处允许粗的 $2\rho$ 次奇性，不需离轴二点下界或进一步交换。

对任意 $E\subset E_0$，第一条臂上依次放负、正二荷的[交替切口](transverse.md#同一份平面矩的两种保留)给
$$
    \left(\int_E t_j\,d\pi\right)^2
       \lesssim c^{-2}\int_{E\times E} B_j(x,y)\,d\pi(x)d\pi(y) .
$$
这里 $\pi$ 始终为原环带均匀概率。每个定标切口比实际时间多 $1/g$，$j!$ 是固定因子。$2\rho<3$ 给 $\sup_y\int D^{2\rho}\,d\pi(x)\lesssim1$，故先有 $\int_{E_0}t_2\,d\pi\lesssim1$。一般地，若 $t_{j-1}\le L$ 于 $E$，则由 (10)
$$
        \left(\int_E t_j\,d\pi\right)^2\lesssim
                         L\int_E t_j\,d\pi .
$$
从 $j=2$ 起，每取得一次积分上界，就在当前集合内删去 $t_j$ 大于充分大常数的位置，使每次删除的 $\pi$ 质量至多 $\eta_0/(2K)$。最多 $K-1$ 次以后，得到 $E\subset E_0$，所删总比例至多 $\eta_0$，所有 $2\le j\le K$ 的 $\int_E\lambda_j(Y_y)\,d\pi(y)$ 都有统一上界。$j=1$ 直接用普通二点即可。

## 归一并向内迭代

由高度条件和 (9)，
$$
 \frac{\langle z_0^j\bar z_{\widehat h_r}\bar z_h^{j-1}\rangle}
       {\langle z_0^j\bar z_h^j\rangle}
    =\sum_{y\in E}g\,\widehat h_r(y)\lambda_j(Y_y)
          \lesssim 1 .
$$
$\widehat h_r$ 是 (2) 中的归一窗，属于 $\mathcal H_r$。由[反端的负实根式 (2)](../replica/ward.md#固定图上一个相对估计)，左端为 $a_j(h+t\widehat h_r)/a_j(h)$ 的 $j$ 枚非负根参数的算术平均，乘积为 $a_j(\widehat h_r)/a_j(h)$，得 (2)。

最后说明常数的量词。若不存在固定 $\delta,R_0,C$，可选取第 $n$ 组失败例，$r\ge n$，(1) 左侧至多 $1/n$，且即使允许比较常数 $n$ 也无合格的 $E$。取子列使半径比有界或趋于无穷，以上证法均给固定常数的 (2)，矛盾。有界倍率的单独版本同理。对 $h$ 取最小值，沿有序半径列逐次应用，即得 (3)。这里没有将可能很小的 $a_j(h)$ 换成绝对误差。
