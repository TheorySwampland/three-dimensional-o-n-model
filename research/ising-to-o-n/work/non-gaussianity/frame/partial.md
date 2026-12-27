# 停下以后能再读到常规时间的那部分终点

**研究推导，待复核。** 沿用[另开桥的逐格方向](column.md)的条件。三维最近邻零场球面，$N=3,4$，先在偶周期磁化率端点取原温度的周期热力学极限。假设 W，取 $3/2<\rho<2$ 的宽二荷纪录、有向外幂的[有效尺度](baseline.md#如何取有效尺度极限)。旧路没有改到前方半空间。在旧路后选定图 $q$，按 $\nu=\mu^q_{W,f}$ 取一条归一弱桥，$W$ 可任意弱。以下停法和时间都指这条**新弱桥**。它可以进入整个测试区。

## 结论

取 $D\Subset\{f>0\}$ 为开盒，含闭包的小邻域仍可使用[有序二访](restart.md#结论)。取任意真实停法 $\sigma$，$B$ 为弱桥终点除以 $s$，$\omega$ 表在停止时已知的资料，保留终点的条件律 $L$。停下以后的位置测度按 $m_s=s^3 b_s$ 除。沿用[一访 (4)–(5)](column.md#回到弱桥前缀)的
$$
  C_j=\mathbb E_\sigma B_j^p(f,f),\qquad
  m_j=\mathbb E_\sigma T_j^{>\sigma},\qquad
  \theta_j=\frac{C_j}{C_j+m_j}.
$$
$p$ 是整条弱桥走完的图，$T$ 是原始时间。零分母取零。每个后段时刻在 $D$ 内除位置外再带上**停下时**该处的 $\theta_j$。在任一联合极限中，按 $\theta>0$ 和 $\theta=0$ 分为常规和奇异两份位置测度，分别记 $R,S$。置
$$
             H=\{R(D)>0\},\qquad p_a=G*a,\qquad \alpha=1/\sqrt2 .
$$
$\omega$ 在极限中可包含任意给定可数族有界报告的极限以及 $L$。只要求各有限图上这些报告在停止时已知，零时间后段也保留。则
$$
 \boxed{\qquad
 \mathbb E[R(dx)\,\psi(B)\mid\omega]
       =\alpha\frac{p_{f\psi}(x)}{f(x)}
             \Pr\{B\in dx,\ H\mid\omega\},\qquad x\in D .
       \qquad}                                                     \tag{1}
$$
这里 $\psi$ 可以是任意有界可测函数，右侧子概率在 $D$ 中对体积绝对连续。常规时间是否为正只在极限里判断。此式没有假定后段一定有常规时间。

## 先有常规时间再有奇异时间

用 $I_t$ 表在定标时间 $t$ 的位置，已除以 $s$。同时取两次位置的有序测度的极限，也保留两处的 $\theta$。只取常规在先、奇异在后的部分，记作 $U(dJ,dY)$。设 $J,Y$ 所在的两座闭子盒在第一坐标互离。存在一份依赖盒子的有限正测度 $\Lambda(d\omega,dJ,dY)$，使
$$
 \boxed{\quad
     \mathbb E[\mathbf1_{\{\omega\in d\omega,\ B\in dz\}}U(dJ,dY)]
               \le L(dz)\Lambda(d\omega,dJ,dY).
       \quad}                                                       \tag{2}
$$
右端 $L$ 是保留在 $\omega$ 中的坐标。以下只用按 $L$ 计的小球质量，不要求 $\Lambda$ 对位置有密度。

说明[两枚反号插入](../duplicate/predecessor.md#混合插入)如何在这里使用。固定早处 $j$ 有 $\theta_j\ge\delta>0$，晚处 $y$ 限在 $\theta_y\le\epsilon_s$，$\epsilon_s\downarrow0$ 足够慢使之读出 $\theta=0$ 的部分。可以先沿子列在无原子的截点取极限再作对角选择。晚处 $\sum C_y/m_s$ 的一次均值趋零，因为它至多是 $\epsilon_s/(1-\epsilon_s)$ 乘相应的 $\sum m_y/m_s$。对 $0\le a\le f$ 置 $\chi_a=a(B)/f(B)$，并记
$$
       A_{jy}(a)=\mathbb E_\sigma[T_{j,y}^{>\sigma}\chi_a],
$$
其中两次原始时间先 $j$ 后 $y$。以下保留整个 $A_{jy}(a)$，不在 $y$ 换终点。

按[两枚标记的费用](../duplicate/predecessor.md#两枚标记的费用)取闭圈系数 $H_n(a;b)$。即在 $p$ 的 $\bar z_y^2 z_j^2 e^{z_a+u\bar z_b}$ 中只留 $j,y$ 四腿彼此接完的项，乘 $\chi_a$ 取 $\mathbb E_\sigma$ 后读 $u^n$。用
$$
    U_j^0=m_j+C_j,\qquad
    W_{jy}=A_{jy}(f)+U_j^0 U_y^0+\sum_{n=0}^2 H_n(f;f)
$$
作分母和加权测度的权，先对报告积分再作两盒的和除以 $m_s^2$。有以下三项输入。

1. 费用的总量一致有界。$A,U^0$ 用[时间高矩](restart.md#多添普通桥)和条件 Jensen。$H_n$ 放开两处筛选，按第三色 $X$ 的指定配对由
   $\langle \bar z_y^2 z_j^2 X_W X_f^{2n+1}\rangle_q$
   的固定倍数上控。给出振幅后该平面外的读数随该平面振幅递减，故由[两块比较](../saturation/weak/passive.md#一份正实部不等式)可将磁腿单独提出。其矩有界，由[一根弱腿](../unmarked/extra/weak.md#同窗磁矩)及 $V_q(W,f)=1$。二荷对在两盒内均由[分离角词](chamber.md#结论)以上界 $C b_s^2$ 支付。
2. 若 $b\le f$ 支在半径 $r$ 的固定小球，$a\le f$，则
   $$
       \limsup_s\frac1{m_s^2}\mathbb E
                  \sum_{j/s\in V,\,y} H_1(a;b)
          \ \le C|V|\left(r^3+\int b h\right)                     \tag{3}
   $$
   对任意固定子盒 $V$ 成立，$h$ 为[弱端响应](restart.md#结论)。因为第一项中的磁腿改为 $X_W X_a^2 X_b$ 后，普通配对只付 $C[V_q(a,b)+V_q(W,b)]$。前者用磁窗的行和，后者取极限为 $\int b h$。这里允许 $h$ 无界。
3. 对一枚早处，用 $\ell_J(b)=p_b(J)/p_f(J)$。[早处的一访](column.md#尚未消去的量)给 $\mathbb E_\sigma T_j^{>\sigma}\chi_b\simeq m_j\ell_{j/s}(b)$。同页 (1) 给
   $\mathbb E_\sigma[\chi_a B_j^p(b,b)]\simeq
     \mathbb E_\sigma[\chi_a B_j^p(f,f)]\ell_{j/s}(b)^2$。
   两项的误差按 $j$ 求和除以 $m_s$ 后在一次均值消失。末图普通磁系数恢复，另开普通桥的晚处筛选时间可略，均可带上固定次的总时间。这用[末图估计](../arrival/linear.md#结论)、第 1 项的时间高矩及晚处的 $\sum C_y/m_s\to0$。无标记额外对最后读，任意固定数目的磁矩用同一包络 $f$ 支付。

对上述加权测度取聚点。$A(a),H_n$ 表除以 $W_{jy}$ 后的极限。$m,C,D_0(a)$ 分别是 $m_j,C_j,\mathbb E_\sigma[\chi_a B_j^p(f,f)]$ 除以 $U_j^0$ 以后的极限。仅需在 $A(f)>0$ 处计算。此处 $m>0$，因为按 $A_{jy}(f)$ 积分的早处边缘对 $m_j$ 的边缘一致绝对连续，只多一份可截断的总时间。$C\ge\delta$。第 3 项在此也适用，正如[费用截断](../duplicate/predecessor.md#两枚标记的费用)，可以先在早处将 $\sum_y W_{jy}/(m_s m_j)$ 截在固定大数，去掉部分按 $m_j$ 计由总费用控制，按 $A$ 计再用上述绝对连续性。晚处同理。取可数张稠密窗，包含下文用到的正局部窗。

于是沿用[混合插入 (6)–(8)](../duplicate/predecessor.md#混合插入)，在该处有关于两组磁源 $a,b$ 的实稳定式
$$
 \begin{split}
       & L(\chi_a)-u D_0(a)\ell_J(b)^2+2u m\ell_J(b)\\
       &\hspace{15mm}
           +uv\{R_0(a)-P(a,a;b)+Q(a,a,a;b,b)\},\\
       &R_0(a)=4A(a)+H_0(a),\qquad 0\le P(a,a;b)\le H_1(a;b)
                                        \quad(a,b\ge0).
 \end{split}                                                        \tag{4}
$$
$L(\chi_a)$ 表对终点变量积分。$u,v>0$ 为两枚二荷的系数。事实上将当前点活动腿取负，早处插入正二荷、晚处插入负二荷，主桥使用两枚的项有四种标号，消去末图普通指数后恰为 $4A(a)$。其余展开和交错次数不变。未使用该文关于较晚一枚的式 (4)。

令 $u\to0$，保持 $uv$ 为任意小正数，沿正射线看根的判别式，必有 $Q=0$。固定实 $b$ 满足 $\ell_J(b)=1$，以 $a$ 的正倍数作自变量，实根要求 $P(a,a;b)$ 在该仿射平面下有界，故
$P(a,a;b)=P(a,a;f)\ell_J(b)$。用边长 $r$ 的胞盖住早处，每胞取邻域中的一枚 $b\le f$，在胞上等于 $f$。此胞 $\ell_J(b)\ge c r^3 G(c' r)$。按 (3) 和重叠有界性，在所用聚点测度上
$$
              \int P(a,a;f)
                \le \frac{C(1+\int_D f h)}{G(c'r)}
                        \longrightarrow0 .
$$
各盒可稍扩使支撑仍在 $D$。在取弱极限前可用稍大的胞作连续分割。故 (4) 只余 $R_0$。按[最后的 Rayleigh 比较](../duplicate/predecessor.md#较晚位置不能有较早的常规访问)，$D_0(f)>0$ 迫使 $R_0(a)=R_0(f)L(\chi_a)$。于是
$$
                       4A(a)\le R_0(f)L(\chi_a).
$$
可取 $a=f\psi$，对 $\psi$ 用紧支空间上的连续测试。令 $\delta\downarrow0$ 就得到 (2)，因为未限制 $\theta_j$ 的 $4A_{jy}(f)+H_0(f)$ 在两盒上已有统一总量。这里也可一开始就在带两枚 $\theta$ 的聚点上限制 $\theta_j>0$，逐个正下界应用比较。

## 终点小壳由常规部分支付

由[逐格方向 (5)](column.md#尚未消去的量)，先在 $\theta\ge\delta$ 上计算再令 $\delta\downarrow0$，得
$$
  \mathbb E[R(dx)\mathbf1_{\{B\in dz\}}\mid\omega]
       = \mathbb E[R(dx)\mid\omega]\,
                        G(x-z)f(z)\,dz/p_f(x).                     \tag{5}
$$
同一限制下，条件平均的常规位置测度由 $\delta^{-1}\alpha p_f(x)^2 dx$ 控制。确实 $\sum C_j/m_s$ 乘固定连续位置窗由[末图一访 (5)](restart.md#多添普通桥)及条件 Jensen 给出确定极限。令 $\delta\downarrow0$ 得条件平均对体积绝对连续。另由 (5)，按 $\mathbf1_H$ 计的终点律在给定报告后对体积绝对连续，因为 $R(D)>0$ 在此处处成立。

在 $D$ 内选定非负连续紧支窗 $g$。用[终点壳](restart.md#只用极限中的二阶壳平均)的
$$
       k_r(x)=\varphi_r(x)/(\alpha I_r),\qquad
       Z_r=\int k_r(x-B)\,dT(x),
$$
$T$ 是全程定标时间测度。在 $g(B)d\nu$ 下取 $r_i\downarrow0$，使前 $n$ 项的算术平均 $\bar Z_n$ 在二阶趋于一。$\bar k_n$ 表相同平均。令
$Z^R_n=\int_D\bar k_n(x-B) R(dx)$。

断言
$$
              Z^R_n\longrightarrow\mathbf1_H
                      \quad\text{在 }g(B)d\nu\text{ 的一次范数}.        \tag{6}
$$
先乘 $R(D)$ 考察 $\bar Z_n-Z^R_n$。可将常规位置 $J$ 限在内紧区且 $|J_1-B_1|>\eta$，误差随内紧区穷竭、$\eta\downarrow0$ 一致消失。事实上由 (5) 等高的加权质量为零，丢掉的常规时间在二阶趋零，另用 $\bar Z_n$ 二阶有界。这样，除去有限个大壳，壳位置 $Y$ 与 $J$ 在第一坐标有固定间隙。

* 壳时间早于这份常规时间时，放开两处的全部筛选，由[有序二访 (1)](restart.md#结论)该积分至多为 $C_\eta/I_r$。两枚核 $G(Y-J),G(J-B)$ 均有界，对 $B$ 积分 $\varphi_r$ 即可。这包括在停止之前出现的壳时间。
* 壳时间较晚时，它属于 $S$。按 $R(D)g(B)d\nu$ 计，几乎处处
  $$
          \sup_{a>0} a^{-3}L(B_a(B))<\infty .
  $$
  这是 (5) 与有限测度的微分定理。可以限在该上确界至多为 $M$ 的集合，误差一致小，因为 $R(D)$ 乘去掉部分的指示在二阶趋零。对每份报告，在保留的终点集合与 $B_{2r}(Y)$ 相交时，整个交集在某一保留终点的 $4r$ 球内，因而其 $L$ 质量至多 $64 M r^3$。用有限对互离子盒覆盖，按 (2) 支付每对上的 $k_r(Y-B)$，费用至多 $C_\eta M/I_r$。

平均后两项都给零。故 $\mathbb E[g(B)R(D)(\bar Z_n-Z^R_n)]\to0$。先限 $R(D)\ge\epsilon$ 再令 $\epsilon\downarrow0$，用 $0\le Z^R_n\le\bar Z_n$ 及 $\bar Z_n$ 的二阶界，就得 (6)。固定 $r$ 的算式都在联合极限内作，涉及的有序测度的边缘恒等式由连续测试取极限。时间相同的对在格上已有零测度。

最后在 (5) 中积分 $g(z)\bar k_n(x-z)$。对 $x$ 的乘子由近似恒等核 $G\varphi_r/I_r$ 趋于 $g(x)f(x)/(\alpha p_f(x))$，且在所用紧区一致有界。与 (6) 合用，允许另乘有界报告，得到
$$
         \Pr\{B\in dx,H\mid\omega\}
            =\frac{f(x)}{\alpha p_f(x)}\mathbb E[R(dx)\mid\omega].
$$
再代回 (5) 得 (1)。

## 再按一次实际时间抽取停法

有一种抽样能使 (1) 另给剩余部分的等式。取非负光滑 $\chi$ 紧支于 $D$，用
$$
                  d\mathbb M=\chi(I_\sigma)d\sigma\,d\nu
$$
在整路中取一枚真实时间。可以先把 $D$ 中累计时间截在固定 $M$，在 $[0,M]$ 均匀选后按首次累计到达该值停止，最后用总时间高矩放开。所用 $\chi$ 只在停下后读，不改变后段。记 $J_0$ 为这枚位置。取任意联合聚点，按 $\mathbb M$ 积分，另可乘 $J_0$ 的任意有界可测函数。则
$$
    \boxed{\quad
     \mathbb M[S(dx)\,\psi(B)]
        =\alpha\frac{p_{f\psi}(x)}{f(x)}
                    \mathbb M[\mathbf1_{H^c}\mathbf1_{\{B\in dx\}}],
                         \qquad x\in D .
        \quad}                                                      \tag{7}
$$
确实左端换成 $R+S$，右端去掉 $H^c$，两边由[有序二访与一访 (1)](restart.md#结论)都等于
$$
    \alpha^2 p_{f\psi}(x)
          \int \chi(y) h(y)G(y-x)\,dy\,dx.
$$
两式相减即得 (7)。若另保留 $J_0$，只需保留 $y$ 的测度。上述去截断也可在共同聚点上先对每个整数 $M$ 保留所抽时刻的累计时间，再穷竭。给定整路这项累计时间有有界密度，故固定截断边界无质量。

因此对任意这类时间抽样，要消去 $S$，只须证明终点在 $D$ 而停下以后**没有任何常规时间**的部分为零。这个条件也必要。尤其不能只由未筛选的有序二访就把 (7) 右端另加依赖整个报告的筛选。
