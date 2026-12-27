# 有限谱总质量下首达点的同单位近场下界

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期极限。假设 W，沿 $3/2<\rho<2$ 宽二荷纪录的共同子列。用[原首达近场](../replica/earlyrow.md#结论)的真入步停法和定标。以下对有限总质量的任意 Yukawa 谱给出所求近场下界，包括多种质量。没有以此证明谱总质量必有限。

## 结论

取非负非零光滑紧支起窗 $w$、终窗 $g$，分别在开负侧和开正侧。先热力学后格距，最后缩小定标半径 $r$。在首达报告上记 $y$ 为定标入点，$q$ 为尚未扣去该次停留的余表，$d\nu$ 为裸前缀。失败时所有测试置零。$S=\{x_1=0\}$，取非负非零连续紧支函数 $\chi$ 于 $S$。设
$$
  G(x)=\int\frac{e^{-\sqrt t |x|}}{4\pi |x|}\,\mu(dt),\quad
  p_w=G*w,\qquad \Phi(r)=\alpha\widehat G(r^{-1}e_1).
$$
取有界非负窗 $\eta$ 支在半径二的球内，限制在开正侧时光滑，负闭侧取零，且
$$
        c_\eta=\int\frac{\eta(u)}{4\pi |u|}\,du>0,\qquad
                H_{r,y}(x)=\eta((x-y)/r).
$$
$H_{r,y}$ 作磁端时按 $R^{-3}/\sqrt{g_R}$ 取格点权，作时间窗时 $L(H)$ 为实际占时除以 $m_R=R^3 b_R$。若 $M=\mu([0,\infty))<\infty$，则
$$
 \boxed{\begin{aligned}
  &\liminf_{r\downarrow0}\liminf_R
       \frac1{\Phi(r)}\int \chi(y)V_q(Ry,H_{r,y})\,d\nu\\
  &\hspace{22mm}\ge\frac{2c_\eta}{\alpha M}
                    \int_S\chi(y)(-\partial_1p_w)(y)\,dy>0 .
 \end{aligned}}                                                       \tag{1}
$$
特别在原 $w\to g$ 桥概率下，
$$
 \boxed{\begin{aligned}
  &\liminf_{r\downarrow0}\liminf_R
      \mathbb E_{w,g}\left[\chi(y)\frac{L(H_{r,y})}{\Phi(r)}\right]>0,\\
  &\liminf_{r\downarrow0}\liminf_R
      \mathbb E_{w,g}\left[\chi(y)
             \frac{V_q(Ry,\pi_{r,y})}{V_q(Ry,g)}
                       \frac{r^3}{\Phi(r)}\right]>0 ,
 \end{aligned}}                                                       \tag{2}
$$
其中 $\pi_{r,y}=H_{r,y}/(r^3\int\eta)$，可预先把 $\eta$ 支撑缩到单位球。两式也可把 $\chi$ 换成含非空相对内部的固定紧集的指示，选择一枚被该指示支配的 $\chi$ 即可。还存在 $c,C>0$，使充分小的固定 $r$ 都有
$$
       \liminf_R\Pr_{w,g}
            \left\{y\in\operatorname{supp}\chi,\
                     c\le L(H_{r,y})/\Phi(r)\le C\right\}> c .
                                                                    \tag{3}
$$

## 真接触部分

令 $z$ 为真首达以后可见续路的初始点，$Y$ 为实际首达点的极限。取[可见右点的分解](normal.md#两侧的势) $d\Lambda$，保留 $Y,z$，记 $z$ 在面上的限制测度为 $\lambda_S$。对固定 $r$，任一聚点都可进一步取出这份测度，有
$$
       \int\chi(y)V_q(Ry,H_{r,y})\,d\nu
           \ \longrightarrow\
       \int \chi(Y)\,(G H_{r,Y})(z)\,d\Lambda .                     \tag{4}
$$
先将体窗支撑限制到开正侧内部。此时没有空续路，可用有限和的连续乘积测试逼近 $(Y,x)$ 的联合窗。撤掉靠面的窄带截断时，只需放开筛选后以全格普通桥的终点质量控制，因 $r$ 固定、$p_w$ 在面附近有界。由同样的支配也可预先选择 $\eta$ 为半球截断的光滑整球窗。

在 (4) 右边只留 $z\in S$。由[横向位置等同](excursion.md#结论)，此时 $z=Y$。平移后所需因子不再依赖位置，且
$$
       \frac{G H_{r,0}(0)}{\Phi(r)}
         = \frac{r^2}{\Phi(r)}
            \int\frac{\eta(u)}{4\pi |u|}
                       \int e^{-r\sqrt t |u|}\,\mu(dt)\,du
             \ \longrightarrow\ \frac{c_\eta}{\alpha} .
$$
用[法向二差 (1)](normal.md#结论)的 $\lambda_S$ 下界即得 (1)。这份下界对所有共同聚点一致，所以允许每个固定 $r$ 分开取下极限。

若沿同一聚点取遍固定半径，再令 $r\downarrow0$，(4) 右侧除以 $\Phi(r)$ 后恰趋于
$$
                  \frac{c_\eta}{\alpha}\int \chi\,d\lambda_S .
$$
事实上有限总质量给 $G(x)\le M/(4\pi|x|)$，被积核在任一固定紧集上一致有界，且 $z\ne Y$ 时逐点趋零。$\lambda$ 在紧集有限，远处由[横向平滑时的远处比较](normal.md#横向平滑再作法向二差)用 $O(r)p_g(z)$ 支配。

## 回到同一条桥

按[一访换窗 (2)](../replica/witness.md#设置和结论)，(2) 的第一行分子在未归一桥上等于
$$
             \alpha\int\chi(y)V_q(Ry,H_{r,y} p_g)\,d\nu+o_R(1).
$$
固定 $r$ 的移动窗用有限分片和时间矩逼近。$p_g$ 在所用紧区有正下界。第二行用裸前缀约掉 $V_q(Ry,g)$，两项都用 (1) 即得。由[整球各阶矩 (1)](whole.md#结论)及 $r/\sqrt{\Phi(r)}$ 有界，有统一的二次矩上界。截去过小和过大的时间后，留下的部分仍有固定的一次矩下界，得到 (3)。

若 $M=\infty$，由[近场上界 (1)–(2)](../continuation/first.md#结论)，上述同一窗的两种归一读数都趋零。故在 W 的同一宽纪录子列上，近场正底与谱总质量有限等价。仍须排除无限总质量时的真格步穿越，或用其它方法排除该谱。有限总质量也未保证单一质量。
