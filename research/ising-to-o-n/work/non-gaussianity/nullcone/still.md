# 首根保持正值时，短段的微观资料不改变跳后预报

**研究推导，待复核。** 在[真实时间的长度下界](duration.md)的三维零场最近邻单位球面、固定有限 $N\ge5$、周期磁化率端点的周期热力学极限、W 和 $3/2<\rho<2$ 的二荷纪录下，仍先取热力学极限。考虑 $w\to f$ 的普通桥，$c_t,P_t,d_t$ 及未定标的时间用该文记号。下面将[有界时段冻结](../returnpath/freeze.md#结论)换到较慢的钟
$$
       A_t=\int_0^{t\wedge\zeta} c_s\,ds
        =\int_0^{t\wedge\zeta}
             \frac{V_{q_s}(I_s,f)}{q_s(I_s)}\,ds.
$$
还可由终窗预报恢复整条可见续路。

## 两次报告

取真实停时 $u_R$，只计未读完且 $d_{u_R}\ge 2\delta$ 的成功部分，$\delta>0$ 固定。第二个停时 $v_R\ge u_R$ 最晚取到 $d_t\le\delta$ 或读完为止，可随格距改变，要求 $A_{v_R}-A_{u_R}$ 在成功测度下紧。特别可取
$$
                         v_R-u_R=O_{\Pr}(D_n)
$$
于任一固定 $n\ge2$，由[真实长度 (1)](duration.md#结论)即可。$u_R,v_R$ 可用已经过的停留及独立辅助随机数，不读终端和剩余停留。两次所报告的微观资料 $\omega_R,\omega'_R$ 可任取紧度量空间值，后者包括前者，均加入当时的定标时刻、真实位置和已走时空占用。另在两处加入以下可数个预报
$$
        L_t^f(h)=\frac{V_{q_t}(I_t,h)}{V_{q_t}(I_t,f)}
$$
对应于稠密的非负光滑紧支体窗 $h$，采用相同磁单位。可以用 $L/(1+L)$ 紧化，稠密指光滑函数按固定紧支撑上的一致范数逼近。

沿任一联合聚点，两时刻除以 $m_R$ 后同为一枚可见跳的时刻 $\sigma$，且 $0<\sigma<T$，$T$ 为极限寿命。写 $X$ 为可见的右连续代表，$X^\sigma$ 为跳后重新计时的轨迹，含起点 $Z=X_\sigma$。设聚点有正质量，归一后有
$$
  \boxed{\quad
    \mathcal L(T-\sigma,X^\sigma\mid\omega')
                =\mathcal L(T-\sigma,X^\sigma\mid\omega).
          \quad}                                                    \tag{1}
$$
特别地，即使在第二份报告中保留这段路上的任意微观筛选，给定第一份报告后，该筛选与跳后点及其可见后段条件独立。第一份报告必须保留所说的终窗预报。本结论没有断言可以只给跳前的可见轨迹。

## 在有限图上去掉钟中的平方根

先在[预报冻结](../returnpath/freeze.md)的有限图试验，额外要求 $\|f\|_\infty$ 一致有界，初图的 $f$ 方差一。用其记号，$0\le g\le f$，在活动点 $i$ 写
$$
  h=V(i,f),\quad c=h/q_i,\quad P(g)=V(g,f),\quad
  L(g)=V(i,g)/h,\qquad
  K(g)=P(f)P(g)-\tfrac13\langle X_g X_f^3\rangle .
$$
暂要求 $P(f)$ 有固定正的上下界。则有
$$
   q_i\big(|\partial_{q_i}P(g)|+|\partial_{q_i}K(g)|\big)
                       \lesssim h\{P(g)+L(g)\}.                      \tag{2}
$$

为证，置 $l_j=J_{ij}/2$，由[入射列的上下比较](duration.md#只付一份归一化响应的导数)，
$$
 c\lesssim1,\qquad V(i,l)\lesssim q_i,\qquad
  g_i+V(l,g)\lesssim cL(g),\qquad f_i+V(l,f)\lesssim c.
$$
用[有号径向导数 (7)](../schur/gram.md#零场下的有号半径导数)取 $j=f,b=g$。右端第一行显式项之和为 $O(hcL(g))$，三项误差依次至多为常数倍
$$
      \sqrt{c q_i h L(g) P(g)},\qquad
      \sqrt{h q_i c L(g)P(g)},\qquad
                 hc L(g) .
$$
其中用 $D_{fi}(g,g)\le P(g)hL(g)$，另两项同样直接舍去指定配对。这给出 $P(g)$ 的部分，也处理了 $K(g)$ 中的二点乘积。

四阶部分沿用[原四阶导数证明](../returnpath/freeze.md#一枚弱腿的四阶导数)的三组配对及平衡荷表 $C$。显式腿导数和 $i,j$ 分别接到磁腿的配对在按 $J_{ij}$ 求和以后，原式直接给 $O(hc(P(g)+L(g)))$。在 $i,j$ 互配的减项中，沿用 $B=(+f,-f)$，$E=(+i,-j)$，$D=(+g,-f)$ 的记法。注意
$$
           V(i,j)\lesssim q_i,\qquad
            C(B+E)\lesssim P(f)V(i,j)+hV(j,f)\lesssim q_i.
$$
第一项用初次停留比较，第二项用普通逐对上界、$h\lesssim q_i$ 和 $V(j,f)\lesssim1$。因此将 $V(i,j)$ 换成 $C(B+E)/C(B)$ 的误差，乘 $C(B+D)$ 后至多为 $C_0 P(g)\sqrt{q_i h V(j,f)}$，按 $J_{ij}$ 求和得 $O(hP(g))$。再按同一四标签三角，两个乘积 $C(B+E+D)C(B)$ 和 $C(B+E)C(B+D)$ 的平方根之差至多 $\sqrt{b_j}$，其中
$$
      b_j=C_1 h\big(V(j,g)+P(g)V(j,f)\big),\qquad
         \sum_j J_{ij} b_j\lesssim hc(L(g)+P(g)).
$$
后一个乘积至多 $C_2 q_i P(g)$，故从平方根恢复的误差付
$C_3(b_j+\sqrt{q_i P(g)b_j})$。按 $J_{ij}$ 求和再用 $q_i c=h$ 即得 (2)。

从而[冻结式 (1)](../returnpath/freeze.md#结论)可将原钟换成 $A$。具体在 $d_t\ge\delta$ 的一段，将[总变差对齐](../returnpath/align.md#结论)的统一误差记作 $\epsilon=o_{\Pr}(1)$，则对每枚子窗有
$\delta L_t(g)\lesssim P_t(g)+\epsilon$，这里已用[单根式](../spur/single.md)将首根换成 $d_t$。在 $A$ 的有界增量内，按 (2) 和 Gronwall，$P_t(g)+\epsilon\lesssim P_u(g)+\epsilon$。再按 (2) 对 $K_t(g)/(P_t(f)-1)^2$ 求导，即得[原证明的 (6)](../returnpath/freeze.md#磁测度上的共同上界)，只把右边的钟换成 $A$。其后的网格鞅比较不变。因此在两停时之间，$L_t$ 与末图行预报均在总变差中依概率一致不变。钟的增量只知紧时先停在固定上限，再放大上限。初图方差有正的上下界也可先作常数规范。

## 换到任意终窗

回到所给纪录。由[可见时间切口](../largefield/visible.md#结论)，$(v_R-u_R)/m_R\to0$ 依成功测度成立。确实在一座定标紧盒内，$d_t\ge\delta$ 的总定标时间趋零于一次均值；出大盒用六面反射。第二次停在读完的部分质量趋零，由 $d_t$ 连续及末图恢复。由[任意停法的跳跃结论](../largefield/jump.md#任意停法)，两次的极限时刻就是所说的 $\sigma$。

对每枚非负光滑紧支 $h$ 有
$$
           L_{v_R}^f(h)-L_{u_R}^f(h)\to0
                                  \qquad\text{依成功测度}.           \tag{3}
$$
先按裸前缀换窗，在首次 $L_t^f(h)>K$ 时停止，得
$$
           \Pr_{w,f}\{\sup_{t<\zeta} L_t^f(h)>K\}
               \le\frac{V_{\mathbf1}(w,h)}{K V_{\mathbf1}(w,f)}
                 \lesssim_h K^{-1}.
$$
也可先在稠密时刻与入步上依次检查首次超标。改用终窗 $F=f+h$。按[秩一方向](../spur/direction.md#结论)，
$d_t(f)=d_t(F)L_t^F(f)^2+o_{\Pr}(1)$ 在 $F$ 试验上对全部前缀一致，$d_t(F)$ 一致紧。在原试验上也成立，因 $f\le F$。在所选时段上，$d_t(F)\ge\delta/2$ 除去趋零质量，且 $F$ 的钟至多是 $f$ 的钟乘 $\sup_t(1+L_t^f(h))$。在 $F$ 试验上用上一节的冻结式，先将该钟停在任给固定上限并停在 $d_t(F)\le\delta/2$ 处。转回 $f$ 试验，放大上限，得 $L^F(f)$ 在两处之差趋零。由 $L^F(f)=1/(1+L^f(h))$ 即得 (3)。

## 两次相同的跳后分布

设 $\pi_0,\pi_1$ 分别为在两份报告下 $Z$ 的条件概率。由[含零时长分支的换窗](../largefield/jump.md#包含零时长的换窗)和[条件续路 (1)](../duplicate/visible.md#结论)，对每枚预报有
$$
    \lim L_{u_R}^f(h)=\int\frac{p_h(z)}{p_f(z)}\,d\pi_0(z),\qquad
    \lim L_{v_R}^f(h)=\int\frac{p_h(z)}{p_f(z)}\,d\pi_1(z).
$$
这里极限读作联合聚点的坐标，$p_h=G*h$。具体在 $F=f+h$ 试验上也沿同一规则取聚点，成功时刻的 $d(f)\ge\delta$ 迫使 $d(F)\ge\delta$ 且 $L^F(f)$ 有正底，故同样没有 $\sigma=T$ 分支。格点上的 $L^F(f)$ 与 $1-L^F(f)$ 分别将报告测度换回 $f,h$，两者之比与按条件续路换端的比相同。可同时取可数窗表。由 (3)，对几乎每份联合报告，两份正测度 $\nu_j(dz)=\pi_j(dz)/p_f(z)$ 满足
$$
                             G*\nu_0=G*\nu_1
$$
作为局部有限测度成立。局部有限性也可直接用[入口势的上界](../largefield/jump.md#任意停法)。

为严谨起见，$\nu_j$ 未必有限，下面核对势能确定它。设 $S_t$ 是参考换时布朗运动含死亡的半群，$R_s=\int_0^\infty e^{-st} S_t\,dt$，$R_0$ 的核为 $\alpha G$。由非负核的预解式
$$
                     R_s\nu_j+s R_s R_0\nu_j=R_0\nu_j ,
$$
得 $R_s\nu_0=R_s\nu_1$ 对每个 $s>0$ 成立。对非负连续紧支测试 $\phi$，有 $s\int R_s\phi\,d\nu_j\to\int\phi\,d\nu_j$。确实可取非负紧支 $\phi'$ 使 $S_v\phi'\ge c\phi$ 于 $0\le v\le1$，只须把支撑加厚足够多，利用有限时长内的位移紧性与正生存率。于是对所有 $t\ge0$，
$$
                    S_t\phi\le c^{-1}\int_t^{t+1}S_v\phi'\,dv
                             \le c^{-1}R_0\phi'.
$$
末项可积，右连续性及支配收敛给出所述极限。因此 $\nu_0=\nu_1$，也即 $\pi_0=\pi_1$。两份报告各自给定 $Z$ 后的可见后段都是同一参考律，故得 (1)。

这里尚未控制自大幅上冲开始直到回落到零所需的 $A$ 增量，也不能从 (1) 推断隐去的格路没有位移。
