# 任意纵横比的整数涡旋线，统一到每步有界余项

**研究推导，待复核。** 临界三维最近邻 XY，只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。以下加强[平滑管](tube.md)和[单格面涡旋](vortex.md)的首项。用实际 $\rho(h)$，无需磁盒和增长、线代价有界或横色真质量下界。首项退化时仍保留绝对余项。

## 两类测试

取正整数 $1\le s\le L\le n$，第一轴场 $0\le h\le C_0 H_s$。自由柱横截面 $[-4L,4L]^2$，时间 $z=1,\ldots,n$。写横坐标 $y\in\mathbb R^2$，固定根数 $k$，中心 $|b_i|\le L$，允许重合。记
$$
        r_i=|y-b_i|,\qquad d_{ij}=\max(s,|b_i-b_j|),\qquad
        \omega_i=d\arg(y-b_i)=\frac{J(y-b_i)\cdot dy}{r_i^2},
        \qquad J(y_1,y_2)=(-y_2,y_1).
$$
格边相位取线积分，时间边为零。采用[增压、实角代价、方差](cell.md)的记号 $P,D,V$。

* 对平滑管，$\gamma_i$ 为定义在实轴的实函数，$|\gamma_i^{(m)}|\le C_m L^{-m}$，$m=0,1,2$。令
  $$
          A^s=\sum_i\gamma_i(z) f(r_i/s)\,\omega_i ,
  $$
  其中 $f$ 为从 $1$ 到 $2$ 的固定光滑截断。则
  $$
    \boxed{\quad
       P(A^s),\quad D(A^s),\quad V(A^s)/2
          \ =\ \pi\rho(h)\sum_{z=1}^n\sum_{i,j}
                        \gamma_i(z)\gamma_j(z)\log(L/d_{ij})+O(n/s).
      \quad}                                                         \tag{1}
  $$
  若改取全格、$\gamma_i(z)=q_i v(z/L)$，$v$ 固定光滑紧支，另乘[原外截断](tube.md#测试与结论) $g(|y|/L)$，同式成立，将 $\sum_{z=1}^n\gamma_i(z)\gamma_j(z)$ 换为 $L\|v\|_2^2 q_i q_j$，余项为 $O(L/s)$。$q_i$ 在此可为任意有界实数。
* 对单格面，$b_i\in(\mathbb Z+1/2)^2$，$\gamma_i=q_i$ 为固定整数。令 $A=\sum_i q_i\omega_i$。实角扭转即逐点把正场方向改为 $\prod_i((y-b_i)/r_i)^{q_i}$。则
  $$
    \boxed{\qquad
       \frac{D(A)}n
                =\pi\rho(h)\sum_{i,j}q_i q_j\log(L/d_{ij})+O(1/s).
           \qquad}                                                   \tag{2}
  $$
  也可先取时间无限极限。没有对这份奇性表的实净流增压或方差作相同断言。

常数只依赖固定上界、管数、截断及模型。特别当 $\rho(h)\asymp1/s$ 时，一对 $q,-q$ 在 $d_{12}/s\to\infty$ 的代价为每步 $2\pi q^2\rho(h)\log(d_{12}/s)$ 加 $O(1/s)$，不论它们同时距外壁多远，只要满足上述位置约定。这一结论沿 $L/s$ 任意慢发散的序列成立。

## 分解并延拓

写 $m(y)=\min_i r_i$，令
$$
                 \chi_d(y)=\prod_i f(r_i/d).
$$
先处理有限柱。把平滑管分成 $\sum_d U_d$，指标 $d=s,2s,\ldots$ 至首次超过 $8L$。具体取 $(\chi_d-\chi_{2d}) A^s$，最小档还要加 $(1-\chi_s)A^s$。每档支在 $d\le m\le4d$，最小档只要求 $m\le4s$，全表在有限柱上精确复原。此处乘法先在连续系数上做，再取线积分。

每档分别延拓到全格，横向乘尺度 $L$ 的光滑截断，在原截面及其 $L$ 邻域等于一，支在 $[-8L,8L]^2$。轴向乘光滑截断，在 $[1,n]$ 等于一、支在 $[1-d,n+d]$、$l$ 阶导数至多 $C_l d^{-l}$。记对应全格表为 $\widetilde U_d$，总和为 $\widetilde U$。各档满足
$$
         |\nabla^l\widetilde U_d|\le C d^{-1-l}\quad(l=0,1,2),
         \qquad |\operatorname{supp}\widetilde U_d|\le C n d^2 .
                                                                    \tag{3}
$$
在最小档，逐根截断保证每一根在自身中心邻域消失，故同样成立。每档在柱外的平方和至多 $C d$ 加 $C n\mathbf1_{\{d\ge c L\}}$，因为两端各只延拓 $O(d)$ 层，横向超出只在最外固定几个档。各支撑有界重叠，故
$$
     \|\widetilde U\|_2^2
        =2\pi\sum_{z=1}^n\sum_{i,j}\gamma_i(z)\gamma_j(z)
                                    \log(L/d_{ij})+O(n).           \tag{4}
$$
确实每层的横向平方积分按[横向分部积分](tube.md#横向积分)计算，方柱外缘与该页外截断的差仅付 $O(1)$。连续积分换成格边线积分的平方和，在每档每层付 $O(1/d)$，因为局部平方差至多 $C d^{-3}$，面积 $O(d^2)$。在不同档交叠时取较小 $d$，相交档数有界。端层数按原离散和读取。

令 $V_\infty$ 表全格方差。由[齐次线性谱界](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)，全格任意表 $U$ 满足
$$
    |V_\infty(U)-\rho(h)\|U\|_2^2|
        \le C\int_{\mathbb T^3}|2\sin(p/2)|\,|\widehat U(p)|^2
                                      \frac{d^3p}{(2\pi)^3}.
$$
根号下用此积分得半范数。对 $\widetilde U_d$，积分由 (3) 及 Cauchy 至多为 $C\|\widetilde U_d\|_2\|\nabla\widetilde U_d\|_2\le Cn/d$。将平方根相加，故
$$
             V_\infty(\widetilde U)
                   =\rho(h)\|\widetilde U\|_2^2+O(n/s).             \tag{5}
$$
这里 $\rho(h)\le C/s$，由[齐次三次余项所用的尾界](cubic.md#常边表)及 $h M(h)\le C/s^3$ 即得，后者由[有限尺度磁增压](helical.md#一处尺度给两个全域上界)和场强单调性。

## 上下两个非负凸函数

取原有限柱或在其中再删去 $m\le3s$ 的全部点，记所得图为 $G$。以下把全格表在 $G$ 上的读数理解为限制到剩余普通边。定义
$$
       Q(U)=P_\infty(U)-V_\infty(U)/2,\qquad
       W(U)=V_\infty(U)/2-D_G(U).
$$
由[双定向 Hessian 比较](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)和增边性，两者均非负凸。对第二个，先用任意背景下 $D_G$ 的 Hessian 不超过 $V_G$，再用固定实表下 $V_G\le V_\infty$。证明
$$
                 Q(\widetilde U)+W(\widetilde U)\le C n/s .        \tag{6}
$$
令 $J_d=d/s\ge1$。对 $1\le t\le C_* J_d^{1/8}$，先证
$$
 \begin{aligned}
       Q(t\widetilde U_d)&\le C(n/d)t^3,\\
       W(t\widetilde U_d)&\le C(n/s)t^2
                 \left(J_d^{-1/2}[1+\log(2+J_d)+t]+d/L\right).
 \end{aligned}                                                       \tag{7}
$$
固定档，仅需 $d$ 大于某个绝对倍数的 $s$。其余档 $t$ 有界，第一式用[非梯度增压 (2)](cubic.md#非梯度增压)，第二式用 $D_G\ge0$ 和单档 (5)。第一式对大档直接取该增压估计的分块半径与 $d/t$ 同阶，所需格块数为 $O((n/d)t^3)$，由支撑处于固定根数的横向 $O(d)$ 管内。单块测试振幅乘分块半径为 $O(1)$，故成立。

证明第二式。取 $R$ 与 $\sqrt{ds}$ 同阶。只保留完全包含在 $G$ 内的边长 $R$ 格块，块内用中心处常向量 $v_Q$ 近似 $t U_d$，有 $|v_Q|\le Ct/d$。根据[自由块下界 (2)](breeze.md#自由块的常向量下界)，每块可得 $\tfrac12R^3\rho(h)|v_Q|^2$ 减去
$$
       C R^2 (t/d)^2 [1+\log(2+R/s)+Rt/d].
$$
由[块内平滑误差 (4)](breeze.md#下界的拼接)及平方根比较，常向量近似每块再付
$$
           C(t/d)^2(R/d)[R^3/s+R^2] .
$$
这里使用的是延拓后的方差估计，不要求 $R\rho(h)$ 很大。常向量的平方乘体积可同样换成该块内实际边值的平方和，跨块遗漏至多另付 $C\rho(h)R^2(t/d)^2$。含支撑或在其 $2R$ 邻域的块共至多 $C n d^2/R^3$ 个。靠挖孔的残块不触及测试，因为 $d\gg s$ 且 $R\ll d$。轴端和横侧的残块共占体积至多 $C n d R$，因各根所在 $O(d)$ 管的截面周长是 $O(d)$，时间端另有 $O(d^2 R)$。与全格单档主项比较时，按 (3) 后的柱外估计，损失另有
$$
        C t^2\big[d+n\mathbf1_{\{d\ge cL\}}\big]/s .
$$
由 $n\ge L$，此项至多为 $C(n/s)t^2 d/L$。再按单档 (5) 加上 $C t^2 n/d$ 的频率误差，以上逐项相加即为 (7) 的第二式。
给各档分配与 $J_d^{-1/8}+(d/L)^{1/8}$ 成正比的凸权 $\lambda_d$。归一化总和有固定正上下界，故
$$
             t_d=1/\lambda_d\le C_*\min(J_d^{1/8},(L/d)^{1/8}) .
$$
在两凸函数上用 Jensen 及 (7)，右侧除以 $n/s$ 后的各档上界为常数乘
$$
       J_d^{-1}t_d^2
         +J_d^{-1/2} t_d[1+\log(2+J_d)+t_d]
         +t_d\,d/L .
$$
前两项从内向外可和，最后一项从外向内可和。因此得到 (6)。这里在柱外延拓的能量用第二个方向的权控制，不会为最外档付随 $L/s$ 增长的费用。

由 $D_G\le D_{\rm cyl}\le V_{\rm cyl}/2\le P_{\rm cyl}\le P_\infty$，(4)–(6) 证明 (1)。全格外截断的版本直接选包含所有支撑的更大有限柱作下界，轴向总长 $O_v(L)$，上界在全格。各档增加的外截断仍满足 (3)。按[原横向积分](tube.md#横向积分)及 $\sum_z v(z/L)^2=L\|v\|_2^2+O(1)$ 即得该版本。

## 让单格面核心与远环同时存在

现在取整数 $q_i$，$\gamma_i(z)=q_i$。在原柱记 $B=A-A^s$。由[单格面核心 (2)](vortex.md#逐点转角)，
$$
                         D_{\rm cyl}(B)\le C n/s.                   \tag{8}
$$
该文在撤场时只用 $hM(h)\le C/s^3$，故此处场范围同样可用。取上节的挖孔图 $G$，其中 $B=0$。记 $E=V_\infty(\widetilde U)/2$，考虑实函数
$$
                         f(t)=D_{\rm cyl}(B+t A^s).
$$
由 (6) 及实相位增边性，
$$
                    f(1),\ f(-1)\ \ge D_G(A^s)\ge E-C n/s .
$$
另一方面任意背景的 Hessian 上界给 $f''(t)\le V_{\rm cyl}(A^s)\le2E$。于是
$$
             f(1)+f(-1)\le 2f(0)+2E .
$$
用 (8) 和 $f(-1)$ 的下界得到 $f(1)\le E+C' n/s$。这保留了与核心相互作用的整项，没有因对首项和核心使用平方根三角不等式而损失 $\sqrt{\log(L/s)}$。再用 (4)、(5) 即证 (2)。
