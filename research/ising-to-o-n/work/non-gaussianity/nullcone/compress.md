# 真首达以后自选一层终点的总变差

**研究推导，待复核。** 用[一访的符号](negative.md#结论)的全部设定。特别是三维最近邻球面，$N\ge3$，偶周期磁化率端点及周期极限态，W 和采用指数 $\rho<2$ 的二荷纪录。先热力学、后格距，再缩小连续窗。在面 $S$ 上，起窗 $w$ 来自开负侧，$k=\theta w$，$\omega$ 是从 $w$ 出发第一次到面时的全部入步报告，$h$ 是固定光滑紧支非负面终窗。以下 $a_\omega$ 是[条件 (1)](negative.md#结论)的实格点磁权。

## 结论

令 $p$ 为 $w\to k$ 整条跨面桥 $\gamma$ 的末图，$q,u$ 为刚首达时的余图和真格点，$d\nu$ 为裸前缀。则
$$
 \boxed{\begin{aligned}
    \int V_p(a_\omega,a_\omega)\,d\mu_{w,k}(\gamma)
                                  &\longrightarrow0,\\
    \int |V_q(u,a_\omega)|\,d\nu(\omega)
                                  &\longrightarrow0 .
 \end{aligned}}                                                      \tag{1}
$$
第一式允许两枚面腿用同一份首达报告。第二式用在 $w\to h$ 真实桥，选择终点权只用入步以前的真实资料，包括恰到哪一格。对 $w\to h$ 的概率桥令 $\sigma_R$ 为 $h_j$ 归一的面格点分布，$\mathcal F_R$ 为首达资料，$j$ 是实际终点，置
$$
           p_\omega(j)=\frac{\Pr(j\mid\mathcal F_R)}{\sigma_R(j)}
                =\frac{V_q(u,j)}{\sum_l\sigma_R(l)V_q(u,l)}
$$
于正权点。给任一随 $R$ 变化的确定分格，其最大定标直径趋零，$P_R$ 为按 $\sigma_R$ 在每个胞内取平均的算子。则
$$
       \boxed{\qquad
          \mathbb E_{w,h}\|p_\omega-P_Rp_\omega\|_{L^1(\sigma_R)}
                              \longrightarrow0 .
                 \qquad}                                            \tag{2}
$$
甚至可以先固定分格取上极限，最后才让最大直径趋零。因而[面终点相对面积的上尾](../overlap/face.md#真面终点相对独立面积的密度尾)在这里可加强为用固定有限个粗胞的条件概率逼近整行，精度按总变差计。本页取固定光滑体积起窗。

## 在每枚终点周围使用正定窗

取平面上非负径向光滑函数 $\psi$，支在单位圆盘内，在原点有正值，核 $\psi(x-y)$ 正半定。例如取非负小窗与自身的卷积，窗取径向。仅对 $0<r\le1$ 写
$$
 \begin{aligned}
      c_r&=\int_S\psi(x/r)G(x)\,dx,&
      u_r(j,x)&=\psi((x-j)/r)/c_r,\\
      A_r(j)&=\int_S u_r(j,x)\,dL_S(x).
 \end{aligned}
$$
$dx$ 是面元，$j$ 在极限式中指连续面点。$G$ 是径向不增正 Yukawa 混合，$G(x)\le C|x|^{-\rho}$ 在所用紧区的短距成立。因此
$$
       0<c_r\asymp\int_{S\cap B_r(0)}G(x)\,dx,\qquad
          \sup_y\int_S u_r(j,x)G(x-y)\,dx\le C .
                                                                    \tag{3}
$$
第一项用中心小圆盘与径向性，第二项由平移圆盘的核积分在中心取最大得到。又因 $G(re_1)\to\infty$，有 $r^2/c_r\to0$。

以 $\mathcal C$ 表以下任一未归一正极限律。只保留面终点 $j$、另一端 $l$ 和面上紧区内的时间测度 $L_S$。一端用 $h$，另一端用固定非负面窗 $h$ 或体窗 $w$。也允许事先多读一条 $w\to k$ 跨面桥，在它的末图上读所要的那条桥，并在此后忘掉旧桥资料。于是两端联合测度是 $h(j)\,dj\,G(j-l)\,d\beta(l)$ 乘固定常数，其中 $d\beta$ 为另一端相应的窗测度。另一端的势在紧区连续有界。给定 $j,l$ 后，面时间的前两矩为
$$
 \begin{aligned}
    \mathbb E_{jl} L_S(v)
        &=\frac{\alpha}{G(j-l)}\int v(x)G(j-x)G(x-l)\,dx,\\
    \mathbb E_{jl} L_S(v)L_S(v')
        &=\frac{\alpha^2}{G(j-l)}\iint
              (v(x)v'(y)+v'(x)v(y))G(j-x)G(x-y)G(y-l)\,dx\,dy .
 \end{aligned}                                                       \tag{4}
$$
这只须用[薄端定理 (2)](../replica/roughend.md#结论)，对两端分别乘连续函数并极化时间窗，结合高矩和非负性即可。若先作旧桥积分，固定常数多乘 $G(w,k)$。面钟只需在含有 $\operatorname{supp}h$ 的两倍单位邻域的固定大紧区读取，可先乘一枚在该邻域为一的固定连续紧支窗以免边界约定。

在此正极限律有
$$
                \boxed{\qquad
                 A_r(j)\ \rightharpoonup\ \alpha
                    \quad\text{于 }L^2(\mathcal C)\quad(r\downarrow0).
                      \qquad}                                      \tag{5}
$$
确实二阶范数一致有界。用 (4) 先积去 $l$，再对 $y$ 用 (3)，最后对 $x$ 用 $c_r$ 的定义。类似地，由另一端势连续，$\int A_r\,d\mathcal C\to\alpha\int d\mathcal C$。

固定 $s>0$，计算 $\int A_r A_s\,d\mathcal C$，仍先积去 $l$。$r$ 钟早于 $s$ 钟时，最左边的测度 $u_r(j,x)G(j-x)\,dx$ 是趋向 $\delta_j$ 的概率。后续的积分对 $x$ 连续，由 $\rho<2$ 及截去对角小邻域即可。因此该项趋于 $\alpha\int A_s\,d\mathcal C$。$s$ 钟早于 $r$ 钟时，对后钟积分用 (3)，当先钟位置 $x\ne j$ 时这个积分为 $O_x(r^2/c_r)$，故由支配收敛这一项趋零。在 $L^2(\mathcal C)$ 中，所有 $A_r$ 都属于常数和 $\{A_s:0<s\le1\}$ 的闭线性张成，刚才的配对极限及一致二阶界正好给 (5)。

(5) 属于极限律。用法是先取固定 $r$ 的格距极限，再送 $r\downarrow0$。若未归一有号格点律的变差受上述正格点律控制，任何共同弱极限的变差也受 $\mathcal C$ 控制，故 (5) 同样允许用这一有号律积分。固定 $r$ 时带钟的积分由一致高矩传极限。这里没有把 $A_r$ 本身当作依概率收敛的读数。

## 两枚自选腿

用 $\mathcal C$ 的双面端和事先多读一条跨面桥的情形。另取有号律 $\mathcal M_R$，保持前面跨面桥不动，把两枚面端均换成 $a_\omega$。格点上取两端位置及第二条桥的面钟。按支配取共同弱极限 $\mathcal C,\mathcal M$，于是 $|\mathcal M|\le\mathcal C$。$\mathcal M$ 的两端边缘 $U(dj,dl)$ 是正半定核测度。确实对任意实连续 $f$，格点相应积分为
$$
                    \int V_p(af,af)\,d\mu_{w,k}\ge0.
$$
故对每个固定 $s$ 有
$$
                    \int u_s(j,l)\,dU(j,l)\ge0 .                    \tag{6}
$$
这也可直接在格点用两个半正定矩阵的逐项积仍半正定。

在两变量实连续测试 $F(j,x)$ 上定义对称型
$$
    \mathcal B(F,H)=
            -\int d\mathcal M(j,l,L_S)
                    \int F(j,x) H(l,x)\,dL_S(x).
$$
所有测试可在上述固定紧区使用。这也是正半定型。对 $F=H$，按 $x$ 取小胞非负单位分拆并在每片以中心 $x_b$ 的 $F(j,x_b)$ 代替原函数。于是每项是[一访符号 (2)](negative.md#结论)的负值，因为 $a_j F(j/R,x_b)$ 仍满足该文 (1)。分片误差由正律的一阶紧区时间控制，故 $\mathcal B(F,F)\ge0$。

$\mathcal B(u_r,u_r)$ 一致有界。确实可用 $\mathcal C$ 放大，再按 (4) 第一式积掉两端，每端都给 $\int h(j) u_r(j,x)G(j-x)\,dj\le\|h\|_\infty$。另一方面，由 (5) 对任意固定 $H$ 有
$$
           \lim_{r\downarrow0}\mathcal B(u_r,H)
                         =-\alpha\int H(l,j)\,dU(j,l).               \tag{7}
$$
应用 (5) 时用 $(\int H(l,x)u_r(j,x)\,dL_S(x))-H(l,j)A_r(j)$ 的绝对值至多为 $H$ 的连续模乘 $A_r(j)$。

在 $\mathcal B$ 的 Hilbert 完备化中，取 $u_r$ 的一个弱聚点 $u$。对每个固定 $s$，由 (6)、(7) 有 $\mathcal B(u,u_s)\le0$。沿同一个弱收敛子列再送 $s\downarrow0$，得 $\mathcal B(u,u)\le0$，故 $u=0$。由 (7) 取 $H=1$ 得 $\int dU=0$，证明了 (1) 首行。这里利用了一访的**非正**号以及未加权二点的**正**号，二者分别作用于不同的型。

## 回到首达的那一条桥

仍用[双腿反射](../overlap/prefix.md#有限图的标记比较)中的 $A_a$，两根实色不同。写 $\omega_L,\omega_R$ 为整条跨面桥从两头得到的入步报告，右边逆读且反射。于零场有
$$
    \|A_a\|_{\theta,0}^2
      =\int V_p(a_{\omega_L},a_{\omega_R})\,d\mu_{w,k}
      \le\int V_p(a_{\omega_L},a_{\omega_L})\,d\mu_{w,k}\to0 .
$$
不等式用磁型 Cauchy、平方和及反射对称，面上格点由反射固定。取紧支于开正侧的一枚光滑体钟 $v$，与 $A_a$ 配对的两色二荷窗反射范数有界，因为两份二荷隔开。由反射 Cauchy、一次切口及 $a_j=h_j H(\omega,j)$，得到
$$
               \int H(\omega,j)L(v)\,d\mu_{w,h}\to0 .
$$
允许先将 $H$ 乘任一固定连续终点函数，因不破坏条件 (1)。若 $h_j=0$，置 $H=0$。用[面钟的逼近](face.md#让钟落到一格)换成任一连续面钟。对每个固定 $r$，用有限乘积和一致逼近 $u_r(j,x)$ 即有
$$
              \int H(\omega,j) A_r(j)\,d\mu_{w,h}\to0 .
$$
对 $H\,d\mu_{w,h}$ 读出两端和面钟的极限有号律。其变差受 (5) 的单面端正律支配，由 (5) 它的质量必为零。这样 $\int H\,d\mu_{w,h}\to0$。允许 $a_\omega$ 另乘 $\operatorname{sgn} V_q(u,a_\omega)$，得到 (1) 第二行。

最后取 $H_0(\omega,j)=\operatorname{sgn}(p_\omega(j)-P_Rp_\omega(j))$，$H=(H_0-P_R H_0)/2$。此时 $|H|\le1$，$a=h H$ 的逐胞和为零，故满足 (1) 所用的居中条件。$P_R$ 在 $L^2(\sigma_R)$ 自伴，积分恰为 (2) 左端乘整桥质量的一半。固定分格后再缩胞的说法由对角选择即得，因为上述论证允许任意随格距变化的网格及报告。这给出全部结论。

本页控制用真首达报告选出的终点小集合，未将相对独立面积的密度和从真入点产生的 Green 核相等同。特别是即使 (2) 成立，以真实入点为中心的缩小圆盘仍有待证明势核量级的下界。
