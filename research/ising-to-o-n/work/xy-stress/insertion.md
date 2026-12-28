# 角流在重叠磁窗上的插入

**研究推导，待复核。** 取三维最近邻零场铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的无限体积自由态。对正向键 $e=(x,x+e_i)$，写
$$
 \begin{aligned}
    p_e&=a(x+e_i/2),\qquad D_e\theta=\theta_{x+e_i}-\theta_x,\\
    j_e&=\beta_\chi\sin(D_e\theta),\qquad J_{a,i}(p_e)=a^{-2}j_e,\\
    \Phi_a^c(ax)&=z(a)s_x^c,\qquad
    \Phi_a(f)=a^3\sum_x f(ax)\cdot\Phi_a(ax).
 \end{aligned}
$$
每条键只计一次。$z(a)>0$ 为确定性磁单位。取任一实格距列 $a\downarrow0$，设 $\Phi_a$ 沿该列有一份非零共形磁极限 $\Phi$，实分量二点为 $\delta_{cd}|x-y|^{-2\Delta}$。用[互离点的角流](noether.md)及[逐场定标](../xy-cft/oddgain/fixed.md#真角流)，记同列正向键给出的流为 $J$，$1/2<\Delta<3/4$。

## 单流的涂抹极限

固定 $m$ 个磁标签和实分量 $c_1,\ldots,c_m$。令
$$
 K_{a,i}(p_e;\mathbf{y})=
 \left\langle J_{a,i}(p_e)\prod_{l=1}^{m}\Phi_a^{c_l}(y_l)\right\rangle,
 \qquad
 K_i(p;\mathbf{y})=
 \left\langle J_i(p)\prod_{l=1}^{m}\Phi^{c_l}(y_l)\right\rangle .
$$
左侧 $y_l\in a\mathbb{Z}^3$，右侧先只在互异点取值。把左侧按每个槽各自的中心格胞作分片常值延拓，记为 $\widetilde{K}_{a,i}$。在给定磁极限的**原列**上，
$$
 \boxed{\qquad
       \widetilde{K}_{a,i}\longrightarrow K_i
       \quad\text{在 }L^{12/11}_{\mathrm{loc}}
                 \big((\mathbb{R}^3)^{1+m}\big)\text{ 中强收敛}.
       \qquad}                                                     \tag{1}
$$
格胞和极限核在固定紧集内、任意两点相距至多 $\epsilon$ 的带上，绝对积分均为 $O(\epsilon^{1/4})$。直接格点求和时为 $O((\epsilon+a)^{1/4})$。故单流核用通常的局部可积延拓，无额外的流磁或磁磁对角测度。

特别地，对任意连续紧支联合测试 $F$，
$$
 \lim_{a\downarrow0}
 a^{3(m+1)}\sum_{x,x_1,\ldots,x_m}
   F(p_e;a\mathbf{x})K_{a,i}(p_e;a\mathbf{x})
 =\int F(p;\mathbf{y})K_i(p;\mathbf{y})\,d^3p\,d^{3m}\mathbf{y} .        \tag{2}
$$
这也适用于有界紧支、几乎处处连续的 $F$。若在格胞内取测试平均，可用任意紧支 $L^{12}$ 测试。原子和在 (2) 中按测试收敛，(1) 的范数结论针对格胞密度。位置差商在联合光滑紧支测试上按分布收敛到相应导数，由格点分部求和即可。点态的全阶差商收敛仍限互离紧集。

**证明。** 置 $L=\lfloor 1/a\rfloor$，$G(x)=\langle s_0\cdot s_x\rangle$，$X_s=\sum_{|x|_\infty\le s}G(x)$。由[磁场紧性及归一化](../xy-cft/normalization.md#只需要哪一种唯一性)，沿给定列 $z(a)^2\asymp L^3/X_L$。确实，固定探针的方差单位场相对紧且每个聚点的探针方差为一，故相对它的倍数不能有趋零或无穷的子列，每个极限倍数都等于给定场的探针标准差。这一步不要求全列单点性。

由[全尺度柱曲率 H](../xy-cft/cofinal/bound.md)及[原格混合点核 (1)](../xy-cft/channel/mixed.md)，每枚流的费用为 $a^{-2}d^{-2}$，每枚磁点为 $z(a)d^{-3/2}\sqrt{X_d}$，其中 $d$ 是各自到另一标签的最近格距与一的较大者，按键起点计。由[原格两侧幂 (1)](../xy-cft/aperture/kernel.md)，某个 $\gamma<3/4$ 满足
$$
  \frac{X_d/d^3}{X_L/L^3}\le C(L/d)^{2\gamma}
                     \qquad(1\le d\le L).
$$
这里可用该式中的 $g_d/g_L\lesssim(L/d)^{3/2-2\alpha}$。$L\le d\le C_0L$ 用固定倍率界。将 $\gamma$ 取在 $[\Delta,3/4)$ 内即可。键中点及格胞取整只移动 $O(a)$。在固定紧集上，对各槽位置 $u_0=p,u_l=y_l$ 记 $r_l=\min_{k\ne l}|u_l-u_k|$，有
$$
       |\widetilde{K}_{a,i}|
       \le C (a+r_0)^{-2}\prod_{l=1}^m(a+r_l)^{-\gamma}
       \le C r_0^{-2}\prod_{l=1}^m r_l^{-\gamma}.                   \tag{3}
$$
$m=0$ 时单流均值为零，奇数 $m$ 也由内部反号消失。

取 $q=12/11$。在几乎每个构形上，从每个点向唯一最近点画一条有向边。环只能是两点互指，因为沿其余路径边长严格递减。按有限种图形分区，在每一区将右端的 $q$ 次幂写成边权的乘积，再扩大至整个乘积盒积分。反复积分没有入边的点，只须单边指数小于三。剩下的每对互指点合计指数至多 $q(2+\gamma)<3$。故 (3) 的末项局部属于 $L^q$。互离点收敛及支配收敛得 (1)，碰撞带的体积为 $O(\epsilon^3)$，用 Hölder 即得绝对积分估计。格点碰撞带只须把宽度扩为 $\epsilon+Ca$。将 $F$ 换成按格胞中心取值的阶梯测试即得 (2)。

同证允许**任意多枚彼此有正距的流**，其余磁点及流磁之间均可碰撞。此时 (3) 中每枚流各带指数二。图中若有互指的两枚流，该边因正距而有界，先将这项换成常数再扩大积分域即可。纯磁核也有同一收敛结论，只用各腿指数 $\gamma$，单磁点的均值为零。

## 固定流心与连续点裂

也可以固定流心，移动整个磁格。令 $b_i=(0,e_i)$，采用[单键公式](../ising-iii/current.md#单流与全部磁阶的共同极限)
$$
  K_{a,i}(p;\mathbf{f})=a^{-2}
   \left\langle j_{b_i}\prod_l
      \left[a^3z(a)\sum_x f_l(p+a(x-e_i/2))\cdot s_x\right]\right\rangle .
$$
相对流心的磁坐标用 $a(x-e_i/2)$ 作格胞中心。在这个坐标中，(1) 也在 $L^q_{\mathrm{loc}}(d^{3m}\mathbf{y})$ 强收敛，流心固定于零。确实 (3) 末项在固定流心下的局部可积性可将所有点同时平移，在单位球内平均流心，再用已证的联合积分界。相对格胞核仍在互离构形上收敛。因此 $K_{a,i}(p;\mathbf{f})$ 对连续紧支磁窗在 $p$ 的紧集上一致趋于 (2) 中的逐流心积分。光滑磁窗时在 $C^\infty_{\mathrm{loc}}(dp)$ 收敛，每次微分只须对各平移窗求导。于是[单流的共同子列](../ising-iii/current.md#单流与全部磁阶的共同极限)在此无需另取子列。

同一极限还可从**连续场的定向点裂**得到。取单位向量 $n$，$h>0$，$v_\pm=p\pm hn$，在磁核内定义
$$
  J_h(n,p)=
   \frac{(2h)^{2\Delta-2}}{8\pi B_J}
   \left[\Phi^1(v_-)\Phi^2(v_+)-\Phi^2(v_-)\Phi^1(v_+)\right].
                                                                    \tag{4}
$$
这里 $B_J$ 取[反对称四磁腿量 (2)](../ising-iii/internal.md#自旋一的下界与双磁模板)。按[互离极限 (2)–(3)](noether.md#反对称化及定号)，(4) 在互离处趋于 $n\cdot J(p)$。确实，令 $Z=(\Phi^1+\mathrm{i}\Phi^2)/\sqrt{2}$，则[径向投影](../xy-cft/pole/current.md#正交投影与通量)中 $[Z(v_-)\overline{Z}(v_+)-Z(v_+)\overline{Z}(v_-)]/(2\mathrm{i})$ 是 (4) 方括号的负二分之一。故 (4) 正好乘上规范流的系数 $-1/(4\pi B_J)$。

令 $K_h(n,p;\mathbf{y})$ 为将 (4) 与 $m$ 枚磁点配对所得的核。则
$$
          K_h(n,p;\mathbf{y})\longrightarrow
          \sum_i n_i K_i(p;\mathbf{y})
              \quad\text{在 }L^q_{\mathrm{loc}}\text{ 中强收敛},    \tag{5}
$$
可固定 $p$，也可和 $p$ 一起积分。证明分两区。

* 若 $r_0\ge 8h$，以 $p$ 为心取半径 $R=r_0/2$ 的分隔球。记 $D$ 为径向能量。(4) 在球内的径向范数至多 $C R^{-2}$，由缩至单位球后的 $(4h/R)^{D-2}$ 传播及能量至少二得到。外磁词的径向范数至多 $C\prod_l r_l^{-\Delta}$。为此令 $p=0$，对反演平方用[同色 Wick 界 (2)](../os/cluster.md#分量不等式)。同侧配对把反演权计入后仍是 $|y_j-y_l|^{-2\Delta}$。跨球配对的有效距离为
    $$
      \frac{|y_j|}{R}\left|y_l-\frac{R^2y_j}{|y_j|^2}\right|
          \ge \frac{|y_j|\,|y_l|}{2R}
          \ge \max(|y_j|,|y_l|).
    $$
    所以每一对都可分给两个标签各 $r_j^{-\Delta},r_l^{-\Delta}$，同标签的镜像配对也成立。对平方开根即得所需外范数。径向 Cauchy–Schwarz 给出 (3) 末项的上界，常数可依赖紧集。
* 若 $r_0<8h$，对 (4) 两项分别用同色 Wick 界。两端异色，必须各自配到一枚不同的外磁标签。每个配对的 $q$ 次幂仅含独立的二点因子，幂为 $2q\Delta<3$。指定一条磁腿位于 $B_{8h}(p)$，先积分该腿，其搭档无论是哪个点，费用至多 $C h^{3-2q\Delta}$。其余积分一致有界。连同 (4) 的系数，在这个区域得到
    $$
        \int_{r_0<8h}|K_h|^q\,d^{3m}\mathbf{y}
           \le C h^{q(2\Delta-2)}h^{3-2q\Delta}
           = C h^{3-2q},
    $$
    积分限制在固定紧集内。此量趋零。

合并即证 (5)。估计对方向一致。用球面概率 $d\omega(n)$ 作 $3\int n_i J_h(n,p)\,d\omega(n)$，再按[双磁模板](../ising-iii/internal.md#自旋一的下界与双磁模板)对 $p+hu,ht$ 作固定的中心、半径平均，便是该文的 $-h^{-2}X_{h,i}/(4\pi B_J)$。由 (5)、平移在局部 $L^q$ 中连续及有界平均，这一模板也给出同一个涂抹极限。

## 移动的原格点裂

取 $\xi\in\mathbb{Z}^3$，$r=|\xi|\to\infty$，$w=ar\to0$，$n=\lceil r\rceil$，$d=\xi/r$。用[原格点裂](splitting.md#直接的原格单位)的记号
$$
 \begin{aligned}
   C_{J,k}&=-k^4\langle j_{(0,e_i)}j_{(ke_i,(k+1)e_i)}\rangle,\\
   K_\xi(x)&=\frac{4\pi C_{J,n}}{r^2G(\xi)}
                    \det(s_x,s_{x+\xi}).
 \end{aligned}
$$
固定 $i$，不求和。令 $\widetilde{H}_{a,\xi}(p;\mathbf{y})$ 为以 $a(x+\xi/2)$ 作中心，将 $a^{-2}K_\xi(x)$ 与 $m$ 枚 $\Phi_a$ 配对的格胞核。则在任意固定紧集上
$$
   \boxed{\qquad
      \left\|\widetilde{H}_{a,\xi}-\sum_i d_i K_i\right\|_{L^q}
                    \longrightarrow0 .
          \qquad}                                                   \tag{6}
$$
方向 $d$ 可随格距改变。也可像上节那样固定流心。除 $r\to\infty,w\to0$ 外不限制两尺度的关系。用到所引文的互离核极限和 $m_s(K_\xi)\le C s^{-2}$ 于 $s\ge16n$。后者取[自由盒的一阶预测](../xy-cft/stress/gate.md)，即在 $Q_{4s}$ 自由图上取给定 $\partial Q_s$ 的条件均值的 $L^1$ 范数。这里的互离识别在逐场版另用 [X1081](../xy-cft/equator/global.md#结论) 处理点对自身尺度的聚点。

先设 $r_0\ge C_* w$，其中 $C_*$ 是充分大的固定常数。以 $x$ 为心取 $s=\lfloor c r_0/a\rfloor$，使 $s\ge16n$，所有磁点在 $Q_{16s}$ 外。给每枚磁点以各自最近距离的固定小倍数取格盒，半径 $\ell_l\asymp 1+r_l/a$，相互有隙并避开 $Q_{8s}$。格距太近或同址的标签直接用自旋上界一，选盒时令所有其余盒也避开这些点。由最近邻条件独立性，各盒内磁点可同时换成给定本盒壁的预测。每项绝对值至多 $C\sqrt{X_{\ell_l}/\ell_l^3}$，由[任意边界与全正比较 (3)](../ising-ii/annulus/twist.md#任意角度与全对齐比较)和[全正磁化的逐尺度界](../xy-cft/aperture/kernel.md#两阶接线)取得。盒半径有界时上界一也符合此式。

再将点裂插入投到 $\partial Q_s$，按[单切口比较 (2)](../xy-cft/stress/trim.md#一步截断)切去 $Q_{4s}$ 出边。外部各预测的上确界不变。因此
$$
  |\widetilde{H}_{a,\xi}|
   \le C a^{-2}m_s(K_\xi)
             \prod_l z(a)\sqrt{X_{\ell_l}/\ell_l^3}
   \le C r_0^{-2}\prod_l r_l^{-\gamma}.
$$
这一步只用流的自由盒一阶范数。由 (3) 的可积性及互离极限，远区在 (6) 中的误差趋零。

在 $r_0<C_*w$ 时，直接将两枚端点也写成归一磁点。置 $U=z(a)^2G(\xi)$，$\Gamma_a(t)=z(a)^2G(t/a)$，其中 $t\in a\mathbb{Z}^3$。由[混合点核 (1)](../xy-cft/channel/mixed.md)中两枚流的估计，$C_{J,n}$ 一致有界，故两磁点的系数至多 $C w^{-2}U^{-1}$。由[轴值与任意方向的比较](../infrared/scale.md#自由态与两个方向的反射)及前述两侧幂，在固定紧集内
$$
 \Gamma_a(t)\le C(a+|t|)^{-2\gamma},\qquad
 \frac{\Gamma_a(t)}{U}\le C\max\left\{1,
             \left(\frac{w}{a+|t|}\right)^{2\gamma}\right\}.
$$
因此对任意 $b\in a\mathbb{Z}^3$，在半径 $O(w)$ 的任一球 $B$ 内求和有
$$
         a^3\sum_{y\in a\mathbb{Z}^3\cap B}\Gamma_a(y-b)^q
                  \le C w^3 U^q ,
$$
由 $2q\gamma<3$ 对距 $b$ 至多 $w$ 的部分分壳即可。对整个紧集求和则由第一界得到固定常数。

和 (5) 内区一样，同色 Wick 的每一配对中，点裂的两个端点不能相配。指定落入近球的磁标签，先对它求和，再对剩余配对求和。搭档若还须求和，其权已消去，求和只付固定体积。格胞移动只将球扩为半径 $O(w)$。于是近区的 $q$ 次积分至多
$$
                  C w^{-2q}U^{-q}w^3 U^q=C w^{3-2q}\to0.
$$
(3) 也使极限核在同一区域的 $q$ 次积分趋零，证得 (6)。特别地，沿三个坐标分别取正向移动点裂时，三个宽度可独立选取。涂抹后所得的梯度等式与单键相同。

## 梯度与接触

记 $R_0(v_1,v_2)=(-v_2,v_1)$，
$$
  Y_a(A)=\sum_e \alpha_e(A)j_e,\qquad
  \alpha_e(A)=\int_{ax}^{a(x+e_i)}A .
$$
对紧支连续一形式 $A$，(2) 的中点权 $a A_i(p_e)$ 换为沿键积分 $\alpha_e(A)$，误差至多为固定常数乘 $A$ 在尺度 $a$ 的连续模，由 (3) 的绝对积分界即得。对连续紧支的两分量磁窗，记 $K_i(p;\mathbf{f})$ 为将核 $K_i(p;\mathbf{y})$ 乘 $\prod_l f_l^{c_l}(y_l)$ 后对各磁点积分、对各颜色求和。于是
$$
  \lim_{a\downarrow0}\left\langle Y_a(A)\prod_l\Phi_a(f_l)\right\rangle
    =S(A;\mathbf{f})=\sum_i\int A_i(p)K_i(p;\mathbf{f})\,d^3p .
$$

对实 $\xi\in C_c^1(\mathbb{R}^3)$，有限盒内角变分 $\delta\theta_x=\xi(ax)$ 作用于对数权给 $-Y_a(d\xi)$，作用于磁窗给 $\Phi_a(-\xi R_0 f)$。盒含支撑及相邻键后可送自由极限。故对任意连续紧支磁窗，取 (2) 及纯磁矩的极限得
$$
 \boxed{\quad
  S(d\xi;\mathbf{f})
   =\sum_{l=1}^m
      \left\langle\Phi(-\xi R_0 f_l)
                     \prod_{k\ne l}\Phi(f_k)\right\rangle .
 \quad}                                                            \tag{7}
$$
这里不限制各窗交叠。等价的分布恒等式为
$$
 \sum_i\partial_{p_i} K_i(p;\mathbf{y})
   =-\sum_l\delta(p-y_l)
        \left\langle(R_0\Phi)^{c_l}(y_l)
                \prod_{k\ne l}\Phi^{c_k}(y_k)\right\rangle .
                                                                    \tag{8}
$$
右侧按纯磁核把 $p$ 置于 $y_l$，其余磁点照常积分。乘积测试的等式由 (7) 给出，联合测试由光滑乘积和的稠密性得到。接触出现在**散度**中。第一色在 $x$、第二色在 $y$ 时，(8) 是 $[\delta(p-x)-\delta(p-y)]|x-y|^{-2\Delta}$，故在[三点式 (1)](../ising-iii/internal.md#自旋一的下界与双磁模板)中系数为 $-1/(4\pi)$。取包住第一色窗而避开第二色窗的截断，(7) 右侧正是负的同色二点配对。

## 多流的相位源

对紧支 $C^1$ 一形式 $A$ 和连续紧支磁源 $f$，用[共同生成泛函](../xy-cft/screen/source.md#两种源)
$$
 \mathcal{Z}_a(A,f)=
 \left\langle\exp\left\{\Phi_a(f)+\beta_\chi
     \sum_e[\cos(D_e\theta-\alpha_e(A))-\cos(D_e\theta)]\right\}\right\rangle .
$$
在原点沿各流、磁方向取混合导数。按 [X573](../xy-cft/oddgain/current.md#结论)，这些量在给定磁极限原列上有唯一极限。整数分辨率 $L$ 换到实格距 $a$ 时，置 $\lambda=aL$，测试改为 $\lambda A(\lambda\,\cdot)$、$\lambda^3 f(\lambda\,\cdot)$，磁单位仍取 $z(a)$。这是沿键积分和磁点和的精确换元。在 $1/L$ 网格上该磁单位给同一磁极限，由 $\lambda\to1$、磁窗一致矩界和逆换元即知。源的局部一致导数界允许将上述两测试换回 $A,f$。

一枚流时导数就是 $\langle Y_a(A)\prod_l\Phi_a(f_l)\rangle$。多枚流窗彼此正离时也只有真实角流乘积，极限由 (1) 的多流版本积分，磁窗仍任意。一般情形按[相位微分的分拆公式](../xy-cft/screen/source.md#任意重叠时的内部-ward-等式)取值，每一块 $B$ 给
$$
       \beta_\chi\sum_e
          \cos\left(D_e\theta-\frac{\pi}{2}|B|\right)
               \prod_{j\in B}\alpha_e(A_j).
$$
例如两枚流在乘积外还须扣去 $\beta_\chi\sum_e\cos(D_e\theta)\alpha_e(A_1)\alpha_e(A_2)$，连同磁窗一起取期望。带扣除的导数满足同一 (7)，在两侧保留其余全部流方向。这由 $\mathcal{Z}_a(A+d\xi,f)=\mathcal{Z}_a(A,\exp(-\xi R_0)f)$ 微分得到，此处可取 $\xi\in C_c^2$。

纯二流的极限源核为
$$
       \frac{C_J}{4}(\delta_{ij}\nabla^2-\partial_i\partial_j)
                         |p-p'|^{-2},
       \qquad C_J=\frac{1}{16\pi^2 B_J}.                              \tag{9}
$$
这里可逐场使用[整数流协方差 (2)–(3)](../xy-cft/stress/chargesource.md#整数流的协方差)的证明。确实 (9) 在互异点有规定的二点核，又无散度。在两测试同缩至半径 $\rho$ 的盒时，它的费用为 $O(\rho^2)$，与[局部对角阶数 (1)–(4)](../xy-cft/screen/diagonal.md#局部对角阶数)相同。两者之差只允许至多一阶的对角项，平移及中心反演去掉一阶，零散度去掉零阶。这里仅用给定列上的互离识别和原格界。

扣除在普通矩中不可省略。取非零光滑紧支实一形式 $A$，令 $\tau=\beta_\chi\langle\cos D_e\theta\rangle>0$，正号由[余弦比较](../os/cluster.md#分量不等式)保留一条键即得。于是
$$
  \langle Y_a(A)^2\rangle
     =\tau\sum_e\alpha_e(A)^2+\left.\partial_t^2\mathcal{Z}_a(tA,0)\right|_{t=0}
     =\frac{\tau}{a}\int |A|^2+O(1).                              \tag{10}
$$
第二项有 (9) 的有限极限，首项用中点求积。甚至 $Y_a(A)$ 没有紧的子列。由[真实角流的次高斯界](../xy-cft/channel/mixed.md#原始权与投影后的权)，四阶矩至多 $C_A a^{-2}$，用 (10) 对平方作 Paley–Zygmund 即得 $\mathbb{P}(|Y_a(A)|\ge c_A a^{-1/2})\ge c'_A>0$。故 (2)、(7) 是单流与磁窗的配对收敛，(9) 是源导数。两者均不要求原格欧氏角流按守恒单位有普通随机分布极限。

## 格距的范围

* 给定一份归一化共形磁聚点时，以上结论沿每条实现它的原列成立。收敛与定标只用这份 $\Phi$，没有从一份聚点推断其它聚点相同。
* 假定非零全格距磁极限 W 时，由[方差单位和伸缩律](../xy-cft/normalization.md#标度和指数)及[不动场的共形性](../xy-cft/surplus/rigid.md#结论)，换成每个实分量二点系数一后，结论对全部正实格距 $a\downarrow0$ 成立。
* 从上述临界自由模型出发，[X1462](../xy-cft/uniqueness.md#结论)给出 W。此层依赖该单点性推导，前两层均不调用它。没有使用格点二点的纯幂振幅或不同温度阈值的等同。
