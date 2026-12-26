# 固定质量下任意长波的磁通下界

**研究推导，待复核。** 沿用[大正质量的有限层记号](heavy.md#量词)。这里将观察长度的上端去掉。关键在于先精确积分每个坏区的一个共同相位，容许测试势在不同坏区取不同的常数。所用变分是良区的粗键平移，最后作分部积分的测度仍是实际增广律的边缘。限定整个观测区域都良好的做法会随体积失去控制。

## 结论

取 GG 一份单位荷复标量、全部闭整数面扇区及原固定中心，$\kappa,d,e$ 固定。在高度 $N$ 的作用上加 $t_h\epsilon^2\sum_x\rho_x^2/2$，其中
$$
    a=d5^{-h},\qquad g=e\sqrt a,\qquad \ell=-\log g,\qquad
    t_h=2Be^2/a,\qquad s=5^{N-h},\qquad \epsilon=a/s .
$$
按[正分解的选数](../guard/hole.md#结论)，先取任意充分大的常数 $B$，再取锐窗常数 $K'$ 充分大，最后取 $h$ 充分大。$N>h$，每层容许环面足够大。可用原有限体积配平，或[换冻结层时所容许的中心误差](../convex/action.md#任意固定的质量增量与锐窗)。物理质量在送 $N$ 时固定。

给定任一实 $f\in C_c^\infty(\mathbb R^3)$ 和一轴 $i$，令 $k=\operatorname{curl}(f e_i)\ne0$。允许任意 $L\ge1$，只须有限环面能容纳以 $L$ 放大的固定测试盒及截断余地。按整数格点记粗键与实面，$D$ 不除格距，
$$
      r=a/L,\qquad w^0_{x,j}=\sqrt r\, f(rx)\mathbf1_{j=i},\qquad
      v^0=Dw^0,\qquad X_h=s^{-1/2}\mathcal Q_{N-h}\mathfrak f .
$$
$\mathfrak f$ 为最细动能归一真面。则有
$$
 \boxed{\quad
     \big(\|v^0\|_2^2-o(1)\big)^2
      \le \mathbb E_{t_h}(X_h,v^0)^2
          \left[(w^0,H_sw^0)+C_f/B+o(1)\right].
       \quad}                                                       \tag{1}
$$
$H_s$ 是[纯 Maxwell 的粗键核](../gauge/probe.md#读数与结论)。$C_f$ 与 $B$ 无关，$o(1)$ 在固定 $B,K'$ 后随 $h\to\infty$ 趋零，对 $L,N$ 和足够大的容许体积一致。特别允许先固定 $h$，送体积、送 $N$，再令 $L\to\infty$。在[连续质量轴](coulomb.md)上将使用这个次序。

## 非负分解与另外两枚标记

在[孔密度 (1)](../guard/hole.md#结论)中用 $S_0$ 表该页的种子表 $S$，保留 $J,n$ 和保留标签。终点记为 $Z,U$。$S_0$ 决定活动积分结构。下面增添的标记**不改变**这个结构。分割物理边长 $d$ 的半开盒，每边有 $n_0=5^h$ 步。取 $m=\lceil\ell^4\rceil$，将各盒分成边长 $m'=5^{\lceil\log_5 m\rceil}$ 的格立方 $D'$，这里 $m\le m'\le5m$ 且 $m'\mid n_0$。定义
$$
    z_{D'}=|D'|^{-1}\sum_{x\in D'}|Z_x|^2,\qquad
    x_{D'}=|D'|^{-1}\sum_{p^-\in D'} |X_p^{\rm pr}|^2,\qquad
    X_p^{\rm pr}=g^{-1}\arg U(\partial p).
$$
给定原历史，每块独立加两枚 Bernoulli，成功概率分别取
$$
       e^{-P_{D'}},\qquad b_{D'}=\chi(x_{D'}/S_X),\qquad
       P_{D'}=g^2|D'| F(z_{D'}).
                                                                    \tag{2}
$$
取[平坦光滑乘子](../guard/hole.md#终点角切口的导数) $\chi$ 及[块惩罚](../convex/action.md#块平均与软惩罚) $F$。$F$ 在 $[0,S_Z]$ 为零，斜率常数取足。$S_Z,S_X$ 为充分大的固定常数，均先于 $B$ 选定。用 $S$ 记 $S_0$ 与有任一新增失败的所有 $d$ 盒之并。

对任意指定的不同盒组 $E$，
$$
                  \Pr(E\subset S)\le e^{-c\ell^3 |E|}.              \tag{3}
$$
原种子用[孔密度 (3)](../guard/hole.md#结论)。新增失败必须有某块 $z_{D'}>S_Z$ 或 $x_{D'}>S_X$。前者用[多盒守卫 (2)](../guard/sparse.md#结论)，后者用[面块尾 (10)](../convex/curvature.md#真实面与主值面的坏块)。为与原块长一致，每个 $D'$ 可由至多 $5^3$ 个边长 $m$ 的内含立方覆盖，代价为一固定阈值因子。从各指定盒选一块求并，至多每盒 $C n_0^3$ 种。不同 $d$ 盒中选出的块不交。对三种类型指定后用 Hölder，再求并，有 (3)。后文的强凸性与软惩罚在 $m'$ 上使用，因为其块长条件只用 Poincaré 常数 $O(m^2)$ 及 $g^2\ell^6m^2=o(1)$。

## 冻结的标量与可变的键

用[压平梯度](mask.md#两个格子)的几何。取固定 $D_1$ 足够大，使 $S_0$ 所生成的全部移除区及其 $4r_h$ 邻域、出发键端点、所有保留点的终点祖先均在离 $S_0$ 至多 $D_1-12$ 的盒内。此处 $r_h=\mathrm{rh}(h)$，有 $a r_h=o(d)$，由[孔的构造 (4)](../guard/hole.md#先在实际历史上选区域)可取这样的固定数。连边半径为 $10(D_1+4)$，以 $C$ 表 $S$ 的连通分量。以下距离都按盒格的周期最大范数。

* 冻结离 $S$ 至多 $D_1-6$ 的盒内全部终点标量。按最近的分量分团。其余站组成 $\Lambda$，连同原圆盘和通过的软惩罚一起积分。所有新增失败的标量因子均在冻结端。
* $\mathcal I$ 包含起点离 $S$ 严格大于 $D_1-4$ 的全部键，只改变这些键。所碰到的面和曲率块都通过光滑乘子。全部失败因子不读这些键。$\Lambda$、$\mathcal I$ 及其 $C_0 r_h$ 邻域中有 $|Z|\le\ell^3$、$|X^{\rm pr}|\le2\ell^3$，在 $\Lambda$ 每块还有 $x_{D'}\le2S_X$。常数 $C_0$ 按[局部导数](../gauge/smooth.md#结论)先固定。
* 对每个分量 $C$，令 $\lambda_C$ 在距 $C$ 不超过 $D_1-2$ 的盒取一，别处取零。$\chi_C=D\lambda_C$ 支在 $\mathcal I$。每个冻结团的保留复标签按终点祖先与这一团的冻结标量一起转动。团为空或包住整个环面均可沿用，若 $S$ 为空则没有这些角。

先固定离散表及未旋转的外围数据。按[同步相位的精确换元](../convex/phase.md#同步相位与正测度)加入独立的团角 $\alpha_C$，再积分 $\Lambda$ 内的标量。外围乘子与这些角无关，所有需要重放的检查保持。用 $\Psi(U,\alpha)$ 表该页的负对数，$\nu_U$ 是相应的角条件律，$\Psi_{\rm eff}$ 是再积分全部 $\alpha$ 后的负对数。于是给定其它数据，$\mathcal I$ 中的键相对于 Haar 的密度正比于
$$
       e^{-\Psi_{\rm eff}(U)}
                \prod_{p\ {\rm 受影响}}\chi_p
                \prod_{D'\ {\rm 受影响}} b_{D'} .                  \tag{4}
$$
$\chi_p=\chi(X_p^{\rm pr}/\ell^3)$，受影响指相应因子读到 $\mathcal I$ 的键。全程有正号，未截去含大团的历史。记 $H^{\rm f}$ 为[折叠纯角核](../convex/response.md#结论)，中心按[固定相位公式 (1)](../convex/phase.md#所用变量与输入)包括所有读到 $\Lambda$ 或 $\mathcal I$ 的项。导数 $\partial$ 按角单位计。

## 角二次型中的抵消

按[压平公式 (2)](mask.md#两个格子)取 $\lambda_0(x)=x_i\zeta(rx)$，$\zeta$ 在 $\operatorname{supp}f$ 的固定邻域取一。压平到距每个分量不超过 $D_1$ 的整组盒，令
$$
         u=D\lambda,\qquad f_r(x)=f(rx),\qquad w=\sqrt r\,f_r u .
$$
$u,w$ 支在 $\mathcal I$，选择只读离散表。$\lambda$ 在各冻结团分别为常数。取 $K_{\rm eff}=\partial^2\Psi_{\rm eff}-g^{-2}H^{\rm f}$，则由[积分各团后的 Ward 公式 (13)](../convex/phase.md#共同相位积分后的-ward-等式)有
$$
 \begin{aligned}
  g^2 K_{\rm eff}(w,w)
      &=g^2r\,\mathbb E_{\nu_U}
            [K_\alpha(f_r u,f_r u)-K_\alpha(u,f_r^2 u)]\\
      &\quad+\tfrac12g^2r\sum_{b,b'\in\mathcal I}
             (f_r(b^-)-f_r(b'^-))^2 u_b u_{b'} C_{bb'},\\
  K_\alpha&=\partial^2\Psi-g^{-2}H^{\rm f},\qquad
  C_{bb'}=\operatorname{Cov}_{\nu_U}(\partial_b\Psi,\partial_{b'}\Psi).
 \end{aligned}                                                       \tag{5}
$$
实际上 $K_{\rm eff}(u,f_r^2u)=0$。对尚未积分各团的 $K_\alpha$ 则只使用二次差。

第一行的绝对值再取全期望，用[固定相位估计 (6)](../convex/phase.md#在角方向保留二次系数)，$\mu^2=B g^2$，得到上界
$$
 C_f g^2 r\,\frac{r^2}{\mu^2}
    \mathbb E\sum_x (|u_x|^2+\mu^{-2}|\nabla u_x|^2)
                                (1+[|Z|^2]_x)
       \ \le\ C_f/B .                                               \tag{6}
$$
这里 $[\,\cdot\,]$ 表固定指数卷积。对内标量和团角的条件期望已按原正律还原。模长不随团角变化，[正半轴点矩](../guard/half.md#结论)使 $[|Z|^2]_x$ 二阶矩一致有界，故可用[压平估计 (5)](mask.md#在长波测试中的用法)。无需给定孔形后的统一标量模长矩。

第二行用[相位递推 (3)](mixing.md#几何和假设)。验证其输入，取 $F_b=\partial_b\Psi$。由[相位导数 (9)](../convex/phase.md#把孔的导数移到良域)，$\partial_{\alpha_C}\Psi=\sum_b\chi_C(b)F_b$，各边界键可派给固定盒距内的一枚 $C$ 中的盒，每盒至多 $C' n_0^3$ 键。由[固定相位导数 (3)](../convex/phase.md#固定相位的导数)，
$$
    |\partial_{\alpha_C}F_b|
       \le C'g^{-3}\sum_{b'\in\operatorname{supp}\chi_C}
                                    e^{-c\mu d_{\rm lat}(b,b')}
       \le g^{-A}\sum_{z\in C}e^{-\delta d_\square(b,z)} .
$$
$d_{\rm lat}$ 用粗格步，$d_\square$ 用盒格。第二式因 $\mu n_0\to\infty$ 成立，$A,\delta>0$ 固定。再用 (3) 和 $u_b u_{b'}$ 的一致二阶矩，得到 $\mathbb E|u_b u_{b'} C_{bb'}|\le C_j g^j e^{-\delta' d_\square(b,b')}$ 对每个 $j$ 成立。于是[压平估计 (6)](mask.md#在长波测试中的用法)使 (5) 第二行的全期望绝对值小于 $g$ 的任意固定幂。

最后由[纯角比较 (2)](../convex/response.md#结论)与[压平估计 (4)](mask.md#在长波测试中的用法)，$\mathbb E\|Dw\|_2^2\le C_f$，且
$$
    \mathbb E (w,H^{\rm f}w)=(w^0,H_s w^0)+o(1).
$$
综上，
$$
      g^2\mathbb E\,\partial^2\Psi_{\rm eff}(w,w)
                \le(w^0,H_s w^0)+C_f/B+o(1).                      \tag{7}
$$

## 两种角乘子

按 $U\mapsto Ue^{i\tau g w}$ 取导数 $\partial_\tau$，只对 (4) 的正密度部分计算对数。用完整概率求期望，有
$$
   \mathbb E\left[\sum_p|\partial_\tau^2\log\chi_p|
                 +\sum_{D'}|\partial_\tau^2\log b_{D'}|\right]
                =o(1) ,                                            \tag{8}
$$
和只取 (4) 中的乘子。先看逐面项，导数为 $g^2(Dw)_p^2\partial_{\phi_h(p)}^2\log\chi_p$。由[逐面矩界 (11)](../guard/hole.md#终点角切口的导数)及 $(Dw)_p$ 的四阶矩界，每面绝对期望至多 $C_j g^j r^3$，$j$ 任意。至多 $C_f r^{-3}$ 面受影响。

对块项，写 $\eta=x_{D'}/S_X$。在切口的变化带 $1\le\eta\le2$ 上，
$$
     |\partial_\tau\eta|^2+|\partial_\tau^2\eta|
             \le C |D'|^{-1}\sum_{p^-\in D'} |(Dw)_p|^2 .
$$
在变化带外两次对数导数均为零。对 $k=1,2$，完整概率下，
$$
       \mathbb E\left[\mathbf1_{\{D'\ {\rm 通过角检查}\}}
                      |(\log\chi)^{(k)}(\eta)|^2\right]
                       \le C\Pr(x_{D'}\ge S_X)
                       \le C e^{-c m^3}.
$$
第一步是回到未分解的实际历史，固定历史后对这枚 Bernoulli 求和。平坦函数满足 $\chi|(\log\chi)^{(k)}|^2\le C$。此处去掉了是否在可变区的限制，随机方向先用 Cauchy–Schwarz 分出，故未在改变检查结果后沿用旧的 $u$。第二步用曲率块尾。块平均的二阶矩平方根至多 $C_f r^3$，块数至多 $C_f r^{-3}$，得 (8)。同法以一阶导数的四次矩处理，固定有限体积下每个角乘子的对数一阶导数均平方可积。

## 两次分部积分

在 (4) 上令 $D_w$ 为全密度负对数的 $\partial_\tau$ 导数，$H_w$ 为二次导数。给定离散表和外部量，方向恒定。原读数 $O=(X_h,v^0)$ 与内标量和共同相位无关。由[真面差额 (2)](../guard/hole.md#结论)，受平移的面主角在正密度域内不跨支，差额与保留的整数均不动，故
$$
          \partial_\tau O=(Dw,v^0),\qquad
          \mathbb E\,D_w O=\mathbb E(Dw,v^0),\qquad
          \mathbb E D_w^2=\mathbb E H_w .                           \tag{9}
$$
后两式左端的 $D_w$ 是随机实数。说明边界。固定该条件积分时，可变域的限制只来自两种光滑角乘子。终点硬圆盘已积分或冻结。每个可变键附近所有受影响的面角在切口闭支撑内远离 $\pi$。有[活动塔的余地](../gauge/tower.md#初始条件和记号)，可在该闭支撑邻域取稍放宽的点界调用局部光滑性。与可变键无关的其它因子固定。故 (4) 乘以 $O$ 或单取 (4)，在支撑外延零可分别作一次或两次 Haar 分部积分。乘子在零值边界平坦，其余部分在有限条件积分的该支撑上光滑。具体地，若密度为 $p$，则 $\partial_\tau p=-pD_w$、$\partial_\tau^2p=p(D_w^2-H_w)$。在密度零处延成零，用 Haar 平移不变性即得 (9)。每次只在固定体积使用，乘子矩由上节给出。其余角导数由[固定相位界 (3)–(5)](../convex/phase.md#固定相位的导数)及有限和控制，$O$ 的二阶矩也有真面次高斯界。因而可以再对外部积分。

由 (7)–(8)，$\mathbb E H_w\le (w^0,H_s w^0)+C_f/B+o(1)$。[压平的真面误差](mask.md#在长波测试中的用法)给 $\mathbb E(Dw,v^0)=\|v^0\|_2^2+o(1)$，其中 $\|v^0\|_2^2=\|k\|_2^2+O_f(r)$。在 (9) 用 Cauchy–Schwarz 得 (1)。所有用到的辅助标记原先都按条件概率加入，分解求和完整恢复原 GG 环面上的左侧真面读数及其二阶矩。
