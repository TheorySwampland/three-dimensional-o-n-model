# 非均匀纵场用平均剂量换到齐次横向质量

**条件原格推导，待复核。** 在三维最近邻自由 XY、$\beta_\chi$ 下假设[标准柱曲率 H](../../os/vector/twist.md)。用[单环比较](../operator/pivot.md)的几何和记号。$w\ge0$ 支在 $A_r=Q_{6r}\setminus Q_{2r}$，$F_r(w)$ 是自由环内外两组硬端的混合对数密度，$T_r(w)$ 是它们同钉正时的直接混合曲率。$m_T(b)$ 是[全格齐次场下的横向指数质量](../operator/mass.md)。另加[全格距非零磁极限 W](../normalization.md)时取 $H_r=1/(r^3a_r)$。

## 结论

置 $b_p(w)=(r^{-3}\sum_i w_i^p)^{1/p}$。存在固定 $\epsilon_0,c,C>0$，使对任意充分大的 $r$、任意 $1<p\le2$ 同时有
$$
 \boxed{\qquad
   T_r(w)\le\epsilon_0\quad\Longrightarrow\quad
                   r\,m_T(C b_p(w))\ge c(p-1).
     \qquad}                                                       \tag{1}
$$
也可用 $F_r(w)\le\epsilon_0'$ 作前提。[单环比较 (1)–(2)](../operator/pivot.md#结论)给按最大剂量计费的版本。这里的 $C$ 在 $p\downarrow1$ 时不变。若零场也满足前提，可先加任意小的齐次中间场再用下文推导，对每个正齐次场均得同一下界；实际上 H 及磁化率发散排除此情形。

加 W。对每个固定 $\beta>0$，
$$
 \boxed{\quad
   T_r(w)\le\epsilon_0/2\quad\Longrightarrow\quad
    1+a_r\sum_i w_i\big[1+\log^+(w_i/H_r)\big]^\beta
                   \ge c_\beta\, [r m_T(H_r)]^{-\beta/(1+\beta)} .
  \quad}                                                           \tag{2}
$$
$\log^+x=\max(0,\log x)$，零剂量项取零。特别在[普通桥大纪录 (1)](mass.md#结论)的每个候选半径上，右边至少是 $M$ 的固定正幂。因此在整个区间上，对每个满足
$$
     a_r\sum_i w_i\big[1+\log^+(w_i/H_r)\big]^\beta
                           \le M^{\delta\beta/[2(1+\beta)]}
$$
的场都有 $F_r(w)\ge c_0>0$。这里 $M=\Lambda_{\le s}\to\infty$，$\delta$ 取自所引结论，对数可以取任意小的固定正次幂。这个条件容许有些点的场远大于 $H_r$ 的固定倍。

## 先把小穿越率平铺

对每个平移类 $a\in\{0,\ldots,r-1\}^3$，置
$$
              W^a_i=\sum_{v\in a+r\mathbb Z^3} w_{i-v}.
$$
每点只有有界项，且
$$
                 r^{-3}\sum_a (W_i^a)^p\le C b_p(w)^p .             \tag{3}
$$
若 $T_r(w)\le\epsilon_0$，在充分大的有限自由盒 $\Lambda$ 上有
$$
             K^\Lambda_{W^a}(0,x)
              = E^\Lambda_{W^a}[Y_0Y_x]\le C e^{-c|x|_\infty/r}.
                                                                    \tag{4}
$$
事实上按[两横号的连接率与混合曲率 (1)](../operator/pivot.md#结论)，连接率至多 $C\epsilon_0$。对每个格点中心 $v\in a+r\mathbb Z^3$，其 $Q_{8r}$ 内两壳间都至少有平移的 $w$。因此[给定外表的小穿越及格块链](../smoothing/mass.md#给定外表后仍有小穿越概率)适用同一上界。该处只在比较时撤去额外的非负纵场，实际场无需在格盒内均匀。取 $\epsilon_0$ 足够小，沿平移的格块链求和即得 (4)。对固定 $x$ 只须自由盒含 $Q_{3|x|_\infty+200r}$。下文先固定 $r,w,p$，盒长与 $x$ 可变。

## 同一批边界弧上所有坐标都实正

下面的解析构造只用有限张非负坐标表 $v_i^a$，$a=1,\ldots,N$。设 $b>0$ 且 $N^{-1}\sum_a(v_i^a)^p\le b^p$ 对每个 $i$ 成立。可在单位盘上同时构造解析函数 $z_i$，光滑到边界，闭盘上实部严格正，并满足
$$
 \begin{gathered}
                0<z_i(0)\le C b,\qquad z_i(0)\text{ 为实数},\\
        |E|\ge c(p-1),\qquad
        \theta\in E\ \Longrightarrow
        \exists a,\quad z_i(e^{\mathrm i\theta})\in[v_i^a,\infty)
                                           \quad\text{对全部 }i .
 \end{gathered}                                                     \tag{5}
$$
$|E|$ 是归一弧长。关键是小弧上所有坐标同时实正，且使用的是**同一个** $a$。

取圆周上偶对称的 $N$ 对互离闭小弧 $J_a$，每对总长度 $\asymp1/N$。在各对上取偶光滑截断 $\psi_a$，值在 $[0,1]$ 中，弧上等于一，支撑仍互离且长度 $O(1/N)$。以
$$
        b^p+\sum_a(v_i^a)^p\psi_a(\theta)
$$
作解析函数 $f_i$ 的边界实部，取 $f_i(0)$ 实。可由 Poisson 延拓及调和共轭直接构造。则 $b^p\le f_i(0)\le C b^p$，且闭盘上 $\Re f_i\ge b^p$。取主支的 $\log f_i$，边界虚部 $\phi_i=\arg f_i$ 光滑奇对称，$|\phi_i|<\pi/2$。用圆周 Hilbert 变换 $\mathcal H$，其第 $k$ 个 Fourier 乘子为 $-\mathrm i\,\operatorname{sgn}k$，有
$$
                     \log |f_i|=\log f_i(0)-\mathcal H\phi_i .
$$

选一只偶光滑函数 $0\le\chi\le1$，均值 $1/p$，在一段长度至少 $c(p-1)$ 的弧上等于零，且 $\|\mathcal H\chi\|_\infty\le C$ 一致。具体在周期一的坐标中取一只偶光滑函数 $\zeta$，支在 $(-1/2,1/2)$，取值 $[0,1]$，在中心固定正长区间为一，积分 $m>1/2$。取
$$
               \chi(t)=1-\zeta(t/\rho),\qquad
                       \rho=(1-1/p)/m<1
$$
再作周期延拓。删掉平均项后 Fourier 系数绝对值受 $C\rho(1+\rho|k|)^{-2}$ 上盖，故有上述一致界。使用角坐标时按 $t=\theta/(2\pi)$ 换回。

令 $g_i$ 的边界虚部为 $\chi(n\theta)\phi_i(\theta)$，在中心取实值 $p^{-1}\log f_i(0)+C_1$，其中 $n$ 为大整数。乘积是奇函数，故中心虚部确实为零。对固定这些光滑函数有
$$
   \mathcal H[\chi(n\,\cdot)\phi_i]
       =p^{-1}\mathcal H\phi_i
           +\phi_i(\mathcal H\chi)(n\,\cdot)+o(1)
                           \qquad(n\to\infty)                       \tag{6}
$$
一致成立。确实对 $\chi$ 的非零频率 $k$ 和 $\phi_i$ 的频率 $l$，只要 $|l|<n$，就有 $\operatorname{sgn}(kn+l)=\operatorname{sgn}k$。余项受 $\phi_i$ 的绝对 Fourier 尾和乘 $\chi$ 的绝对系数和的两倍上盖。因为坐标表有限，可使每个余项至多一。取绝对常数 $C_1$ 充分大，由 (6) 得 $\Re g_i\ge p^{-1}\log|f_i|$ 于边界，且 $|\Im g_i|<\pi/2$ 在闭盘上成立。

取 $z_i=\exp g_i$。在 $\chi(n\theta)=0$ 的弧段与 $J_a$ 的交上，$z_i$ 实正且至少为 $|f_i|^{1/p}\ge v_i^a$。把 $n$ 再取足够大，这些交集的总长度至少为 $c(p-1)$，由每个固定小弧内周期的计数即得。中心值由 $f_i(0)$ 的界控制。证得 (5)。

## 圆盘中心的衰减

在 (5) 取 $v_i^a=W_i^a$，坐标 $i$ 只需每个模 $r$ 格点的一份。按 (3) 可用 $b=C b_p(w)$。把 $z_i$ 周期延拓到整格。对每个有限自由盒，
$$
                \zeta\longmapsto K^\Lambda_{z(\zeta)}(0,x)
$$
在盘内解析且有上界 $C_{r,w,p}$，上界不随 $x,\Lambda$ 改变。说明一致性。用[正负荷变量的右半平面估计](../../lee/slit.md#复场的一致有界性)，一阶对数偏导实部非负。任给正实部场表 $z$，置 $d_i=(z_i-1)/(z_i+1)$，取 $\max_i|d_i|<q<1$。以 $(1+\tau d_i/q)/(1-\tau d_i/q)$ 同时代入每处两种变量，$|\tau|<1$。在 $\tau=0$ 每个一阶对数偏导在 $[0,1/2]$，故在 $\tau=q$ 由半平面 Schwarz–Pick 只能增至模 $C_q$。再对任一单独变量用微分形式，二阶对数偏导模至多 $C_q/\min_i\Re z_i$。横向一阶均值为零，二阶偏导的固定线性组合给所需二点。这里闭盘上只有有限种场函数，可统一选取 $q<1$ 与正的最小实部。

在 $E$ 上由 (5)、实场横向核单调性和 (4)，模至多为 $C e^{-c|x|_\infty/r}$。用解析函数模的对数次调和性在中心取值，再把中心正场逐点加到齐次的 $C b_p(w)$，即得
$$
     0\le K^\Lambda_{C b_p(w)}(0,x)
          \le C'_{r,w,p}\exp[-c(p-1)|x|_\infty/r] .
$$
固定 $r,w,p$ 送自由穷竭，前因子不影响质量，得 (1)。若 $b_p(w)=0$，可用任意 $b>0$ 作 (5) 的上界，在零场的 (4) 本身就与磁化率发散冲突。

## 对周期场本身的推论

更一般地，给有限批具有共同周期格的非负场 $W^a$，若实轴上直接知道每份场在充分大的有限盒中满足
$$
               K_{W^a}^\Lambda(0,x)\le C_a e^{-m |x|_\infty},
                 \qquad m>0 ,
$$
则不需要单环前提，仍有
$$
           m_T\left(C\max_i
                (N^{-1}\textstyle\sum_{a=1}^N(W_i^a)^p)^{1/p}
                                             \right)\ge c(p-1)m .
$$
只须从 (5) 开始，(4) 的 $c/r$ 用 $m$。各场的前因子可以任意依赖周期与自身，须与盒子和 $x$ 无关。对一张周期场取全部格移，即可用一个周期胞上场强的 $p$ 次平均。这里只需有限铁磁图的右半平面性、实轴单调性和齐次场的穷竭。

## 丢掉大剂量尾部

对任一拆分 $w=w'+d$，$w',d\ge0$，有
$$
                 0\le T_r(w')-T_r(w)\le C a_r \sum_i d_i .          \tag{7}
$$
令两硬端先用非负有限场 $u,v$，取 $h=u+v+w'$。在[相位 Rayleigh 三组比较 (4)](../../lee/phase/rayleigh.md#标签相位与重定向)中用两组 $u$ 与 $v+w'$，新增场取 $d$。横向核逐项随场减小，故
$$
   u^{\mathsf T}(K_h-K_{h+d})v
     \le u^{\mathsf T}(K_h-K_{h+d})(v+w')
     \le u^{\mathsf T}K_{h+d}d
     \le u^{\mathsf T}K_u d .
$$
末项按 Ward 及全正一臂至多为 $C a_r\sum_i d_i$，因为 $d$ 的支撑距 $u$ 至少为固定正倍 $r$。可先经 Ginibre 补到完整格，最后送硬即得 (7)。把 $w'$ 并入第二组使这里无须上盖 $w'$ 引起的局部磁化。

记 (2) 左边为 $L\ge1$。取 $A=C_\beta L^{1/\beta}\ge1$，只保留 $w_i\le H_r e^A$ 的部分作 $w'$。则 $a_r\sum_i(w_i-w_i')\le L A^{-\beta}$。若 $T_r(w)\le\epsilon_0/2$，固定 $C_\beta$ 充分大，(7) 给 $T_r(w')\le\epsilon_0$。取 $p=1+1/A$，有
$$
       b_p(w')^p\le (H_r e^A)^{p-1}r^{-3}\sum_i w_i
                          \le e L H_r^p .
$$
故 $r m_T(C L H_r)\ge c/A$。由[正实轴割线比较 (1)](../../lee/slit.md)，
$$
                    r m_T(H_r)\ge c/(L A) .
$$
这就是 (2)。最后用[曲率给压强下界 (1)](../operator/pivot.md#结论)即得所述大纪录上的结论。对于单环前提，另由[先在齐次背景平移试验](../operator/average.md)可直接只付总剂量。上文圆盘方法的周期场推论只要求给定指数衰减，不需要先有单环比较。
