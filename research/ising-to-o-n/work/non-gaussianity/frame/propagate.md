# 可积纪录上的弱桥时间，允许先读旧路

**研究推导，待复核。** 采用[两张图的矩恢复](inside.md#结论)的三维最近邻零场球面、$N=3,4$、偶周期磁化率端点原温度周期热力学极限、W、可积纪录、向外幂和有效尺度。$q$ 是看过旧路后选定的图，前方半空间完整，$W$ 是在这张图上任取的非负磁端，归一为 $V_q(W,f)=1$。用 $\nu=\mu^q_{W,f}$，$p$ 表读完后图。$B$ 为真实终点，$L$ 为定标位置的时间测度，空间除以 $s$，时间除以 $m_s=s^3 b_s$。沿[真实终点与二访](restart.md#结论)取响应极限 $h$，在 $D\Subset\{f>0\}$ 有 $\nu[B\in dz]\to h(z)f(z)\,dz$。

## 结论

置 $p_l=G*l$，$G$ 是定标极限磁核，$\alpha=1/\sqrt2$。在 $D$ 中，对任意固定 $n\ge1$，有
$$
 \boxed{\begin{aligned}
   \lim_s\int \prod_{j=1}^n L(dx_j)\,\mathbf1_{\{B\in dz\}}\,d\nu
       &=\alpha^n\sum_{\pi\in\mathfrak S_n}
           h(x_{\pi(1)})\!
            \prod_{j=1}^{n-1}G(x_{\pi(j)}-x_{\pi(j+1)})
                    G(x_{\pi(n)}-z) f(z)\,d\mathbf x\,dz .
 \end{aligned}}                                                    \tag{1}
$$
极限按连续紧支测试读取。若时间位置在 $D$ 内而终点只用 $l/f$ 测试，$|l|\le C f$ 为固定光滑窗，则末项换为 $p_l(x_{\pi(n)})$。于是对 $v\ge0$ 连续紧支于 $D$，
$$
 \boxed{\begin{aligned}
   \lim_s\int e^{-L(v)}\mathbf1_{\{B\in dz\}}\,d\nu
       &=f(z)\left[h(z)-\alpha\int_D h(x)v(x)G_v(x,z)\,dx\right]dz,
                         && z\in D,\\
    G_v&=G-\alpha G\sqrt v(I+\alpha\sqrt vG\sqrt v)^{-1}\sqrt vG.
 \end{aligned}}                                                    \tag{2}
$$
可以保持终点与时间位置之间的关系，包括取以真实终点为中心的移动势。以下直接定出无序时间，不需要先让[奇异占时](partial.md)消失。

## 只拆出带弱端的那条路

用[矩恢复](inside.md)的磁窗 $\mathbf X$ 及张量 $D_T$。在一张实颜色平面中选正交单位向量 $e_1,e_2$。每一处 $x_j$ 取
$$
       T_j=u_j u_j^\top,\qquad u_j=e_1\pm\mathrm i e_2,\qquad
                           \xi=e_1\pm\mathrm i e_2
$$
各自选号。令 $M$ 为对应的 $n$ 个 $D_{T_j}$ 的乘积，保留其位置变量，$P$ 表按[分离 Wick 式](rigid.md#分离词)计算的移位后矩密度，移位为
$$
    \mathcal X(x)\longmapsto\mathcal X(x)+
                                  t e_1 p_f(x)+r e_2 p_g(x).
$$
这里 $g$ 是 $|g|\le C f$ 的实光滑窗。以 $P_A$ 表只取标签集 $A$，$I$ 是全体标签，$P=P_I$。用 $u\cdot v=u^\top v$ 作双线性内积。相应的格点读数为
$$
   E_s=\exp\{t e_1\cdot\mathbf X(f)+r e_2\cdot\mathbf X(g)
                  -(t^2 V_q(f,f)+r^2 V_q(g,g))/2\},
$$
$$
    P_s=\langle M E_s\rangle_q,\qquad
    Q_s=\langle(\xi\cdot\mathbf X(W))M E_s\rangle_q.
$$
在格点以 $s^{-3}$ 倍计数读密度。$P_s\to P$ 在各处第一坐标互离的紧区逐点一致，源参数取复紧集。确实每个磁阶使用[带窗角词](chamber.md#结论)。对源级数尾可以把所有源改成足够大的正 $e_1$ 源，逐腿取模，按[有限磁阶](../saturation/weak/bound.md#让磁场转到平面外)只需有限阶系数一致有界。省略的高斯因子各自在紧集有界。

对 $A\subset I$ 和它的一种次序 $\pi$，令 $L_\pi$ 是在弱桥上按该次序的时间位置测度，$A=\varnothing$ 时为一。置
$$
          c(z)=t e_1+r e_2\, g(z)/f(z).
$$
对 $Q_s$ 取位置测度的极限，有
$$
  Q(t,r)=
     \sum_{A\subset I}\sum_{\pi\in\mathfrak S_A}
         \lim_s\int L_\pi(d\mathbf x_A)
             \xi^\top T_{\pi(1)}\cdots T_{\pi(|A|)}c(B)\,d\nu
                  \ \cdot P_{I\setminus A}(t,r)\,d\mathbf x_{I\setminus A}.
                                                                  \tag{3}
$$
以下涉及的有序位置测度先取共同子列。保持真实终点，也可对有限或可数个 $g/f$ 一起记录。格上 $f=0$ 的位置不收费用。式 (3) 中 $A$ 非空时，总次数至多为 $2n+1-2|A|$。

事实上对互离小盒作乘积测试。由[矩阵切口 (1)](../tensor/cut.md#原格点恒等式)，从唯一的弱腿出发，终止在源标签之一。选择该标签恰抵消指数中的相应阶乘，得到 $c(B)$，空乘积为单位矩阵。剩下全部标签和源在 $p$ 读，故取极限前 (3) 中最右因子为 $\langle M_{I\setminus A} E_s\rangle_p$，此处指数中的中心项仍用 $q$。按[末图的全部阶 (2)](inside.md#结论)及[弱桥时间高矩](restart.md#多添普通桥)，对每个固定磁阶可在与其余时间相乘以前按条件一次绝对误差作替换，得 (3)。正源指数尾也可直接用 Cauchy、末图的张量高矩及[单弱腿同窗指数矩](../unmarked/extra/weak.md#同窗磁矩)。具体地，在位置求和的绝对值上界中将 $g$ 改成 $C f$，色向量各项按模放大，余图平面两荷展开的系数非负，合并位置窗后才用这些矩。再放大一次源得到几何尾。故可由乘积测试延伸至紧支连续测试，且位置测度总变差在复紧集一致有界。这里只替换已按位置窗积分的末图读数。

## 在最高项读取常数

用[实锥管](../insert/phase.md#同一纵轴和多种横向零向量)，在 $r$ 实、$\Re t>0$ 时，
$$
                       \Re(Q_s\overline{P_s})\ge0 .
$$
若 $g$ 有号，横场仍为实，纵场可先在每点补小正值。固定每处的两枚零方向标签再插入弱腿，取对数导数即得。两个量用同一高斯中心项。取极限时只需 $P_s$ 的一致收敛及 $Q_s$ 的测度收敛。

在互离紧区，以体积加上 (3) 各个无权时间位置边缘与剩余位置体积的积为共同控制测度 $\Lambda$，$w$ 记体积相对于 $\Lambda$ 的密度。以下 $Q$ 用对 $\Lambda$ 的密度，$P$ 仍用普通位置函数。可先对可数稠密参数、测试取极限，再取任一固定有限维族中的实线性组合。因此 $\Lambda$ 几乎处处可按位置令
$$
                    p_g(x_j)=0\qquad(j=1,\dots,n).
$$
此时 $P$ 及所有 $P_{I\setminus A}$ 与 $r$ 无关。式 (3) **本身已经是 $r$ 的仿射式**。故对所有实 $r$ 有
$$
               \Re\!\left(\frac{Q(t,r)}{P(t)}\right)\ge0
                   \qquad(\Re t>0,\ P(t)\ne0).
$$
于是 $[r]Q/P$ 是取纯虚值的全纯函数，必为常数。最高次 $t^{2n}$ 只来自 $A=\varnothing$，而 $[t^{2n}]P=\prod_j(\alpha p_f(x_j)^2/2)$。所以
$$
         [r]Q=(\xi\cdot e_2)h(g) w P,
               \qquad h(g)=\lim_s\int (g/f)(B)\,d\nu .              \tag{4}
$$
这里 $D$ 外的 $h(g)$ 只需有共同子列。这个判断使用了末图矩在弱桥完整报告下的绝对误差，因而比[从最高两级识别留数](../arrival/general.md#总留数计算)少用一层。没有对给定 $q$ 要求反射正性。

## 缩去末端的一枚标记

在 (4) 取 $t=0$，对 $\xi$ 和每个 $T_j$ 分别线性组合，改成 $\xi=e_2$，$T_j=e_2e_2^\top-e_1e_1^\top$。在 (3) 中，$[r]$ 项的有序时间对全部排列的系数相同，因每一枚 $T_j$ 都在 $e_2$ 方向取一。令
$$
           M_g^{(n)}=\lim_s\int (g/f)(B)\prod_{j=1}^n L(dx_j)\,d\nu .
$$
$n=1$ 时所求式由[真实终点](restart.md#结论)成立。设低于 $n$ 阶已证，$A=\varnothing$ 的项由 (4) 扣掉。每个非空真子集都有一个末端因子 $p_g(x_j)$，故在上述位置条件下为零，得到
$$
                p_g(x_j)=0\ (j\in I)
                       \quad\Longrightarrow\quad
                dM_g^{(n)}/d\Lambda=0 .                            \tag{5}
$$
低阶公式可同时用在稠密测试的有限线性组合上。各互离紧区满足 (5) 即可。确实按[有序二访](restart.md#结论)，时间对落在同一高度的联合极限质量为零，故任一固定阶的时间测度也不给两处同一高度正质量。这里可在共同聚点取整个 $L$，其固定阶乘积用高矩放开截断。

照[终点有限维判别](../arrival/order.md#末端位置的有限维判别)，在小盒积上可写
$$
               M_g^{(n)}=\sum_{j\in I} p_g(x_j)\,dA_j(\mathbf x)
$$
其中 $A_j$ 为局部有限有号测度。具体可在各标记附近选一枚固定光滑终窗，核在该点发散，在其它点附近有界，使 $n$ 阶系数矩阵满秩。在小盒上逆矩阵有界，解出 $A_j$。可取可数族盒和终窗。

取终点在第 $j$ 盒内的光滑权 $\chi$，另在其它盒取任意乘积测试。在第 $j$ 个时间位置用[终点壳](restart.md#只用极限中的二阶壳平均)的 $k_r(x_j-B)=\varphi_r(x_j-B)/(\alpha I_r)$，壳支撑落在本盒。用 $g$ 还原 $(\mathbf x,B)$ 的联合测度后，第 $i\ne j$ 项至多付 $C/I_r$，第 $j$ 项给 $(\chi f)(x_j)/\alpha$ 对 $A_j$ 的积分。这里各个 $A_i$ 与终点变量无关，故可直接先在终点积分。对左边先取极限再取壳的算术平均，由同一壳公式的二阶收敛及总时间高矩，得到少去第 $j$ 枚后的 $M_{\chi f}^{(n-1)}$。所求 (1) 的参考密度恰有相同的缩去公式，亦即将每一排列按其末位分类后，删去末位只少一个因子 $\alpha$。故所有 $A_j$ 均已确定，归纳完成。无须决定每一种排列的单独系数。

## 取负轴

在 $D$ 内的固定紧集，$G$ 行和有界，$h$ 可积。由 (1) 的正矩，$L(v)$ 的每份极限都有小正指数矩。对 $t$ 在零的邻域，$e^{-tL(v)}$ 的展开按预解式求和得 (2) 中的 $G_{tv}$。由[负轴势的延伸](../arrival/clock.md#负轴势)沿 $\Re t>0$ 的全纯性取到一。这里只在 $\operatorname{supp} v$ 上反演，核 $G$ 的行二阶范数由可积纪录一致有界。对非负连续紧支 $v$ 及终点的连续权，可以在期望中用有界连续逼近，误差由一次时间矩支付。任意依终点连续选取、共同紧支的非负时间势用终点分割和有限个固定势一致逼近即可。这证明 (2) 的移动版本。

## 以真实终点为中心的锥势

取非负光滑 $\chi$，$D$ 内可容纳 $\operatorname{supp}\chi$ 的闭二邻域。设 $0<\xi<1/4$。对单位向量 $e$ 和 $d=2^{-j}$，写
$$
        Y_{d,e}(b)=\{x:d\le|x-b|_2<2d,\ e\cdot(x-b)>cd\}.
$$
存在 $V<\infty$ 和 $c>0$，使任意固定二进 $0<r<1/4$ 均有
$$
 \boxed{\quad
   \limsup_s
    \frac{\displaystyle\int\chi(B)
      \sup_{|e|=1}\exp\!\left[-V\sum_{r\le d\le1}
               \frac{X_s}{X_{\lfloor ds\rfloor}}L(Y_{d,e}(B))\right]d\nu}
         {\sqrt{X_{\lfloor rs\rfloor}/X_s}}
             \le C_\xi r^{-\xi}.
       \quad}                                                      \tag{6}
$$
这里 $X_l$ 是磁盒和。常数可依赖固定几何、$f,\chi$ 和纪录常数。极限在先固定 $r$ 后取，允许依据整条路径选择方向。

具体地，对支在半径小于 $3/2$ 内的连续非负势 $v$，令
$$
          H(x)=\int (\chi f)(z-x) h(z)\,dz\qquad (|x|\le 2).
$$
由 $\int f h\le1$ 于 $D$ 及内区正底，$H$ 的各固定阶导数一致有界。以 $B$ 为中心用 $v(\cdot-B)$。由 (2) 的移动版本及[首标记公式](../growth/cone.md#常数项与首个时间标记)，
$$
       \lim_s\int \chi(B)e^{-L(v(\cdot-B))}\,d\nu
                =H(0)-\mathbb E_0[H(Z_\tau);\ \tau<\partial].
$$
其中 $Z$ 为[势核](../passage/whole.md#时间律) $\alpha G$ 的各向同性过程，$\partial$ 允许常数死亡，$\tau$ 为按 $v$ 的首次响铃。等式也可将 (1) 中的标记位置倒序，以 $x_{\pi(1)}-B$ 为最后位移直接求和。

令 $\widehat{\alpha G}(k)=1/\psi(|k|_2^2)$，$\Phi(l)=1/\psi(l^{-2})$。按[盒和与势的比较](../growth/cone.md#在当前尺度读连续时间)，$\Phi(1)\asymp1$，
$\lim_s X_{\lfloor ds\rfloor}/X_s\asymp\Phi(d)$，
$(l/d)^2\le\Phi(l)/\Phi(d)\le1$ 于 $0<l\le d$。前两个比较用[宽纪录](../twoplane/regular.md#结论)的盒和收敛，最后一个由正质量混合。于是[比较到达和死亡](../growth/cone.md#比较到达和死亡)的连续计算原样适用。为每个固定方向取该处连续势，限制到 $r<|x|<3/2$ 和 $e\cdot x>2c|x|$ 中，$c$ 充分小。势在各二进档至多为 $C_\xi/\Phi(d)$。该计算只用 $H$ 的光滑截断和上列尺度界，给首标记公式右侧至多 $C_\xi r^{-\xi}\sqrt{\Phi(r)}$。取 $V$ 足够大使格点剂量支配这份连续势。再用固定有限个方向作间距小于 $c/2$ 的网，任意所选方向的格点锥都包含其中一份势的支撑。上确界由有限和支付，得 (6)。

由[两张图](inside.md)的可积纪录条件 (1)，还可用 $\Phi(r)\lesssim r^{3-\rho_0}$。因此在这些尺度上，完全不入某一侧锥的代价已按固定幂下降。是否能在所需的全部长段取得此输入，仍取决于尺度选择和旧路留给内盒的区域。
