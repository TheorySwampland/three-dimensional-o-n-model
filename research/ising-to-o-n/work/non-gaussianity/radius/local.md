# 固定完整倍率下的终点补偿与到达记录的混合

**研究推导，待复核。** 三维临界自由 XY，假设 W，允许其它半径列上有纯接触项。令 $R\to\infty$ 为二进列，只在这列上要求
$$
       X_l/X_R\le C_0(l/R)^\delta\qquad(1\le l\le R),
                  \qquad 1<\delta\le2 .                            \tag{1}
$$
由[单列准备](bound.md)及[内窗 (3)](source.md#磁链及内窗)，取 $3/2<\rho<5/2$ 的合格性，以及共同极限 $G,K,\alpha$。这里 $R$ 对应[固定完整倍率的终点壳](../height/terminal.md)中的 $s$。本页只要求充分大的**固定**完整倍率。两次内部选列避免在每个二进内比例都假定统一的普通轴值比较。

## 终点实验及结论

令 $C$ 为边长 $R$ 的格胞，局部坐标以其中心为原点，长度除以 $R$，允许半格平移。$D_C$ 是固定倍数的加厚胞，$0\le J\le\beta_\chi$，在 $D_C$ 的充分大固定倍数盒内耦合不变。本文用的充分大倍率可先于 (1) 的常数选定。事实上只要辅助窗在完整区内且其普通二点至少为全格的一半即可，六面截断及逐点尺度比较给出只依几何的倍率。$w$ 在该盒外，记 $h_b=F^J_{wb}$，$H_C=\sum_{b\in C}h_b>0$。按
$$
                d\mathbb M_R=
             \frac1{H_C}\sum_{b\in D_C} d\mu^J_{wb}
$$
保留终点 $B$ 及实际时间 $\mathcal T_R$，仍以 $m_R=R^3 b_R$ 定标。可先以任意概率混合 $C,w,J$，允许附有紧空间的记录 $\omega$，并乘任一 $[0,1]$ 中的初始权。若图来自原链第一次进入大盒，$w$ 是当时的活动点，混合只用到达前缀及独立辅助随机数，$\mathcal T_R$ 只计这次到达以后的绝对时间。各局部图在内区半径仍为一，外端半径是每条后链共同的因子，在 $H_C$ 中相消。内区以外实际时间不参与本页。

取[壳信号](signal.md#可用的壳)的 $\varphi_t,I_t,Z_{t,R}$。有二进 $d_i\downarrow0$ 及 $0<u_{j+1}\le u_j/8\le 1/8$ 的二进数列，使任意固定 $m\ge1$ 有
$$
 \boxed{\quad
  \limsup_{i\to\infty}\limsup_R\int f(B)
       \left|\frac1m\sum_{j=1}^m Z_{d_i u_j,R}-1\right|^2
                                  d\mathbb M_R\lesssim_f 1/m .
 \quad}                                                             \tag{2}
$$
其中 $f$ 是紧支于 $D_C$ 定标内区的非负光滑窗，有固定边界余量。两列只由原共同极限选取，与图、混合、$m$ 无关。每个固定阶另有
$$
         \sup_j\limsup_{i\to\infty}\limsup_R
                   \int f(B) Z_{d_i u_j,R}^{p}\,d\mathbb M_R
                                          <\infty .                 \tag{3}
$$
用这些壳替换连续相邻的二进壳足以作[最后一枚标记的补偿](../height/chain.md#固定倍率的补偿)。在混合还有局部探针恢复时，将于末节得到全部有序矩。

## 二次选择普通增长半径

取 $1<\delta_2<\delta_1<\delta$。记 $X_G(t)=\int_{Q_t}G$，其中 $Q_t$ 取连续立方体。由 (1) 去掉任意小的内盒后用分离收敛，得
$$
             \frac{X_{\lfloor tR\rfloor}}{R^3g_R}\to X_G(t)
                                   \qquad(t>0\text{ 固定}).
$$
故 $X_G(t)\lesssim t^\delta$ 于 $t\le1$。在依次趋零的二进上限以下，最大化 $X_G(d)d^{-\delta_1}$ 取到 $d_i$。对每个已选 $d$，在充分大 $R$，$dR$ 满足 (1) 的 $\delta_1$ 版，常数独立于 $d$。确实对固定二进 $v\le1$，
$$
                  \lim_R X_{v d R}/X_{d R}\le v^{\delta_1}.
$$
小 $v$ 尾由 (1) 以 $C_d v^\delta$ 一致控制，所以在所有二进 $v$ 上用常数二即可，任意整数由单调性补齐。由[自动二荷合格 (2)](../ratio/record.md#结论)及[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)在这些尺度可统一取得 $X_{dR}\asymp(dR)^3 g_{dR}$、二荷合格性及固定倍率比较。

用 $dR$ 作为新长度，先让 $R$ 趋于无穷。新的极限记为
$$
       G^{[d]}(z)=G(dz)/G(d),\qquad
       K^{[d]}(z)=K(dz)/K(d),\qquad
       \alpha^{[d]}=\alpha G(d)/\sqrt{K(d)} .
$$
最后一式来自同一个三点的两种定标。沿 $d_i$ 取进一步子列，得到共同极限 $\widetilde G,\widetilde K,\widetilde\alpha$。这是合格列的紧性，或取 $R$ 充分大的对角列，$d_iR$ 有刚证的 $\delta_1$ 比较。因而 $X_{\widetilde G}(t)\lesssim t^{\delta_1}$。同样地在递减的二进上限以下最大化 $X_{\widetilde G}(u)u^{-\delta_2}$，强制每次上限至多为前一数的八分之一，得 $u_j$。

于是对每个固定 $j$，在 $i$ 充分大且再取 $R$ 充分大时，$d_i u_j R$ 有 (1) 的 $\delta_2$ 版，常数独立于 $i,j$。为核实小尾，在 $d_iR$ 上用统一的 $\delta_1$ 界，分母 $X_{d_i u_j R}/X_{d_i R}$ 对固定 $j$ 有正下界，故比 $v^{\delta_2}$ 的尾可统一舍去，有限个剩余比例用极限即可。特别地，[壳矩 (3)](signal.md#可用的壳)的证明应用于 $d_i u_j R$ 给出本页 (3)，终点与加厚盒的总质量比由[固定倍率 (2)](bound.md#固定倍率的准备)上控。没有声称 $d_iR$ 的所有二进内比例都享有这些统一常数。

## 先共同放大再对终点求和

固定 $u=u_j,v=u_k$，令 $d=d_i$。有
$$
 \begin{aligned}
  \int f(B) Z_{d u,R}\,d\mathbb M_R
        &=\int f(B)\,d\mathbb M_R+o(1),\\
  \int f(B) Z_{d u,R} Z_{d v,R}\,d\mathbb M_R
        &=J_{\widetilde G}(u,v)\int f(B)\,d\mathbb M_R+o(1),\\
  J_{\widetilde G}(u,v)
    &=\frac{\displaystyle\iint\varphi_u(y)\varphi_v(z)
            \widetilde G(y-z)[\widetilde G(y)+\widetilde G(z)]\,dy\,dz}
            {\widetilde I_u\widetilde I_v},
              \qquad \widetilde I_u=\int\varphi_u\widetilde G .
 \end{aligned}                                                       \tag{4}
$$
这里 $o(1)$ 的绝对值在先取 $R$ 后取 $i$ 的上极限为零。给出实际终点权的处理。取非负紧支光滑 $\zeta$，$\sum_{k\in\mathbb Z^3}\zeta(z-k)=1$。每个终点乘 $\zeta(B/d-k)$，把 $f$ 换成 $f(dk)$，误差由 (3) 支付。每个小盒用 $dk$ 作局部原点，长度 $dR$，归一为当地实际均值，完整倍率至少为 $c/d$。此时
$$
      m_{dR}/m_R\to d^3\sqrt{K(d)},\qquad
      I_{d u}=G(d) I_u^{[d]} ,
$$
因此 $Z_{d u,R}$ 在新长度上正是用 $\alpha^{[d]}, I_u^{[d]}$ 的壳读数，先固定 $d$ 令 $R$ 趋于无穷。用[大倍率全部有序矩 (2)](renewal.md)和[一访等号 (1)](signal.md)于该小盒。其误差一致于各小盒及图，理由是若存在违反的列，取 $i\to\infty$、各 $R$ 足够大，保留 $d_iR$ 的统一 $\delta_1$ 比较和各核的收敛，则局部图的完整倍率趋于无穷，取实际响应弱聚点立即矛盾。二阶式中允许 $u=v$，两标记碰撞处按[最大胞时间 (5)](bound.md#小胞最大时间)消去。

更明确地，对一枚或两枚壳标记，写相对终点的位移为 $y$ 或 $y,z$。将局部终点加上**时间次序最先**的那个位移作积分变量 $x$，唯一的局部响应因子恰为当地 $h(x)$。测试 $\zeta$ 于是换成
$$
                    \int\zeta(x-y')\,d\mathcal K(y').
$$
$\mathcal K$ 对一枚标记是 $\varphi_u(y)\widetilde G(y)\,dy/\widetilde I_u$，对两枚是 (4) 中两个次序的积分权分别投影到先出现的位移，质量为 $J_{\widetilde G}(u,v)$。因测试连续紧支，可在原格点上按实际 $h_b$ 乘这份卷积测试，所得误差仍为当地总质量的 $o(1)$。乘回当地质量，所有局部加厚胞有界重叠，故误差和可略。各整平移的卷积测试之和恒为 $\mathcal K(1)$，这里指总质量。再把 $f(dk)$ 换成 $f(B)$ 即得 (4)。这一计算未把 $h_b$ 在小胞内当成常量，也没有要求不同小胞上的弱极限相同。

当 $v\le u/8$ 为所选两比例时，有
$$
                 J_{\widetilde G}(u,v)=1+O(v/u).
$$
确实 $\widetilde I_u\asymp\widetilde G(u)$，$\widetilde G(u/4)\lesssim\widetilde G(u)$，均由第二次的合格尺度得到。由 Yukawa 混合逐质量求导，$|\widetilde G'(r)|\lesssim r^{-1}\widetilde G(r/2)$，故两壳间 $\widetilde G(y-z)=\widetilde G(y)(1+O(v/u))$。以 $z$ 在后的一项给一，以 $y$ 在后的一项至多 $C\widetilde I_u/\widetilde I_v\lesssim v/u$。对角用 (3)。因此 (4) 在 $m$ 个位置的平均给 (2)，因 $\sum_{j<k}u_k/u_j\lesssim m$。

## 早于外标记的终点壳

固定 $\epsilon>0$。对 $x$ 在内区、$|x-B|\ge\epsilon$，$y$ 为时间上较早的标记，仍有
$$
   \lim_{t\downarrow0}\limsup_R\int f(B)\!
       \int_{|x-B|\ge\epsilon}
        \frac{\varphi_t(y-B)}{\alpha I_t}\,
                              d\mathcal T_{R,<}(y,x)d\mathbb M_R=0.  \tag{5}
$$
这是[较早的终点壳 (5)](../height/terminal.md#较早的终点壳)。所用的普通二点下界、纯二荷上界和三点上界均在与 $R$ 成固定正比的距离，取决于 $\epsilon$，不取决于 $t<\epsilon/8$。$U_y^J(x,w)$ 对 $x,y$ 的和由[两位置求和 (7)](bound.md#外腿接一枚短辅助端)控制，$\varphi_t$ 在终点或在标记位置上的格点和至多 $C N$，先固定 $t$。故上极限至多 $C_\epsilon/I_t$ 即可。对 (2) 所选各壳还可乘任意固定次的内区时间，先截断总时间再以 (3) 及高矩去截断。

## 已加权的逐层入盒

具体采用[首次入盒 (1)](../height/stop.md#在一层上恢复邻域)的 $\tau_C,\mathbb Q_i,\mathbb M_i,W_C,P_i$。以下另以 $i$ 表主层编号，$R=s_i$，不要与 (2) 的内放大指标混淆。固定主层倍率 $M$ 及 $a<1$，令 $i,n-i\to\infty$。只要求当前所取的 $s_i$ 满足 (1)，允许常数依赖 $M$，此前任何祖先层不要求合格。在 $\tau_C$ 的资料中可保留 $\omega$ 及有界非负权。则该文的探针恢复 (2) 及[内区有序时间 (1)](../height/chain.md)仍成立，即
$$
 \boxed{\quad
  \lim_i \int\delta_{(\omega,B)}(d\omega,db)
                  \,d\mathcal T_{<}(x_1,\ldots,x_j)\,d\mathbb M_i
        = \alpha^j dH(\omega,x_1)
                  \prod_{\ell=2}^j[G(x_{\ell-1}-x_\ell)\,dx_\ell]\,
                                     G(x_j-b)\,db .
 \quad}                                                             \tag{6}
$$
$H$ 是同一混合及初始权下 $\omega,B$ 的联合弱极限，左边若另加初始权也相应计入。全部位置测试在共同的定标内区，$j\ge1$。式 (6) 还适用于满足探针恢复的任意前述混合。

先核实探针恢复。对[完整区外的损失 (3)](../height/margin.md#删掉任意弱外腿以后的局部探针)，所需普通近链在该固定窗口的任意阶矩，用[近链完整分格](../branch/chain.md#实际时间的幂)于 $R$ 即得。它在改图的证明同样成立，分离格点矩用 Ginibre 放大到全格，取 $\rho<5/2$ 后选足够大的奇数。未出盒比较及四点亏损的二次界不要求任何更大尺度的正规性。因此对 $a<\gamma<1$，该损失仍是 $O(L^{-\gamma})$，常数不依赖完整倍率 $L$，先取固定 $L$ 的格距极限。

按[向上追溯](../height/stop.md#从更早的祖先读一条完整外链)选早 $q$ 层的祖先 $A$，$L=M^q$。给定祖先记录，放宽筛选后在当前各胞 $C$ 上支付损失，需对 $C$ 的固定加厚胞中的实际终点响应求和。它们有界重叠，只覆盖 $A+Q_{cR}$，$c$ 固定。对祖先余图的实际响应 $h^A$ 有
$$
                  h^A(A+Q_{cR})\lesssim h^A(A)
$$
且常数与 $q$ 无关。确实每个 $C$ 上单独按[固定倍率 (2)](bound.md#固定倍率的准备)在长度 $R$ 作比较，比较盒在祖先到达时仍完整。对 $C\subset A$ 求和即可，不在 $LR$ 上调用比较。故全部损失上极限至多 $C L^{-\gamma}P_{i-q}/P_i\le C L^{a-\gamma}$ 的上极限。送 $q\to\infty$，证得恢复。

再按[停后换端 (6)](source.md#一访及停后的一枚标记)的证明，用刚恢复的普通二点和三点探针。删去随机异常位置时，各原始到达记录在 $R$ 上有[停后小集 (1)](adaptive.md)，其常数只需当前的充分大固定完整倍率。给定原始记录后应用，再对 $\mathbb Q_i$ 作 Jensen，故即使到达筛选很稀少仍得同一换端式。将任意多枚较早标记作已知资料，如[末标记 (5)](pair.md#留数和末标记)，得到各阶极限形状
$$
                    d\Lambda_j(\omega,x_1,\ldots,x_j)G(x_j-b)\,db .
$$
一阶时这也说明标记与真实终点没有对角质量。

最后乘入 (2) 中的壳平均。对 $j-1$ 枚有序标记的固定紧支测试，Cauchy 及全部相对矩使替换常数一的误差至多 $O(m^{-1/2})$。先要求第 $j-1$ 枚离终点至少 $\epsilon$，再以一阶无对角质量、(3) 及高矩去掉限制。保留距离时，壳标记若不在最后，由 (5) 可略。因此只剩最后一枚壳标记，对终点测试 $f$，它给出的积分为
$$
              \int f(b)\frac{\varphi_t(x_j-b)G(x_j-b)}
                                    {\alpha I_t}\,db
                                       \longrightarrow f(x_j)/\alpha
$$
在紧集一致。先取主列极限，再取 (2) 的内放大极限，最后送 $m\to\infty$。由 $j=1$ 得 $d\Lambda_1=\alpha dH$，由 $j\ge2$ 得
$d\Lambda_j=\alpha\,d\Lambda_{j-1}G(x_{j-1}-x_j)\,dx_j$。这证明 (6)。没有把第一次进入某个格胞与时钟下第一次具有正时间视作同一事件。
