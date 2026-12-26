# 稀疏一位与完整白表之间的 Fisher 比较

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 W、U，$q=2\Delta\in(1,3/2)$。以下在边长一的立方体 $D$ 上读[每格一位](bit.md)的试验。记 $\Phi$ 的单色二点为 $|x-y|^{-q}$。用 $K_e$ 运动及相应磁权，方向 $e$ 固定。下文比较的是整个联合律的得分，保留了同色相撞附近的核。只比较有限条大窗报告的运动导数不足以给出 Fisher 上界。

## 精度随格数增大

$D$ 等分为 $m^3$ 格，格心 $z_i$。各格均匀独立选色 $c_i\in\{1,2\}$，只在半径 $w/8$ 内问一个符号 $B_i$。给定磁场与选色，各符号独立且条件均值为
$$
          \phi\!\left(\sqrt{2\lambda}\,m^{-3/2}
                                    \Phi^{c_i}(\psi_{i,w})\right),
              \qquad w=m^{-\beta},\quad 1<\beta<3/q .
$$
$\phi$ 是[原来的光滑削顶](bit.md#试验)，$\psi_{i,w}$ 为质量一的光滑小窗。相对于该文只把 $d_m$ 改成 $\sqrt{2\lambda/(m^3w^q)}$。令 $J_{m,\lambda}$ 为全部符号与公开选色的 Fisher 信息，$J_\lambda(D)$ 为同一区域上 $\sqrt\lambda\,\Phi+W$ 的 Fisher 信息，$W$ 为独立标准双色白噪声。

有常数 $c,C>0$，使得对所有充分大的 $m$ 和 $1\le\lambda\le\log m$，
$$
             \boxed{\quad
            |J_{m,\lambda}-J_\lambda(D)|
                   \le m^{-c}\exp(C(1+\lambda)^C) .\quad}           \tag{1}
$$
因此存在 $\delta>0$，只要 $1\ll\lambda_m\le(\log m)^\delta$ 且 $\lambda_m\to\infty$，就有
$$
      \boxed{\qquad
            \lambda_m^{-1/(3-q)}J_{m,\lambda_m}\longrightarrow\rho .
          \qquad}                                                   \tag{2}
$$
$\rho$ 为[整盒单位体积极限](density.md#结论)，它为零当且仅当磁场共形。确实，令 $N=\lambda^{1/(3-q)}$，伸缩给 $\lambda^{-1/(3-q)}J_\lambda(D)=N^{-3}J_1(ND)$。取 $\delta$ 充分小即可。(2) 保留了同一个极限常数。它只给缓慢升高的精度，[精度按幂增长](bit.md)时这里尚无同精度比较。

以下 $B(\lambda)$ 统指 $\exp(C(1+\lambda)^C)$ 型上界，常数可逐式放大，可依赖固定阶数。所有 $m^{-c}$ 的指数可逐式减小。

## 比较用的有号多项式

对实参数 $t$，记场运动为 $\Phi_t$，取统一的小实区间。选
$$
       0<\kappa<\beta-1,\qquad q'=(1+\kappa)q<3/2,\qquad
                         \ell=m^{-1-\kappa}.
$$
按[高阶消矩换窗](bit.md#在增大窗口前保留一次信号)取
$$
      \widetilde\psi_i
        =\psi_{i,w}*[\delta_0-(\delta_0-\theta_\ell)^{*k}]
$$
以固定整数 $k$ 作辅助窗。它的绝对积分 $a_m$ 介于 $1$ 和 $C_k$，绝对值至多 $C_k\ell^{-3}$，支在 $B_{(k+1)\ell}(z_i)$。参考律 $\nu$ 下，符号和选色全部独立且均匀。用 $e_1,e_2$ 表颜色单位向量，写
$$
   X_i=\sqrt2 B_i e_{c_i},\qquad
   F_{m,t}(X)= E_\Phi \prod_i
       \left(1+\sqrt\lambda\,m^{-3/2}
                      X_i\cdot\Phi_t(\widetilde\psi_i)\right).      \tag{3}
$$
这是有号式。$p_{m,t}$ 表实际试验相对于 $\nu$ 的密度。对任意预定 $A>0$ 选 $k$ 充分大，可得
$$
          \sup_t\|p_{m,t}-F_{m,t}\|_{L^1(\nu)}\le C_A m^{-A}.        \tag{4}
$$
证明中允许 $\lambda$ 再乘一个预定的固定正数。只把原窗换到辅助窗且保留 $\phi$ 时，由[换窗 (5)–(6)](bit.md#在增大窗口前保留一次信号)知误差任意快降。具体地，换一格的线性误差至多 $C_k\sqrt\lambda\,m^{-3/2+\Delta-k\kappa}$，小窗和辅助窗的削顶误差分别至多 $C_k\exp(-c_k m^{3-\beta q}/\lambda)$ 和 $C_k\exp(-c_k m^{3-q'}/\lambda)$。本次不加该文的 $Z_j$。

剩下把辅助窗所有格的削顶同时撤去。写 $V=(m^{-3/2}\Phi_t(\widetilde\psi_i))_i$，包括两色，$\Sigma=E VV^\mathsf T$。对任意固定 $C_0$，
$$
                     E e^{C_0\lambda |V|^2}
                   \le B(\lambda)\exp(C\lambda m^{q'}).            \tag{5}
$$
先证此式。用标准正交格胞基把 $V$ 看作 $L^2(D)$ 中的分片常值向量。将其与单元平均 $V^0$ 比较，后者的第 $i$ 行为 $m^{3/2}\Phi_t(\mathbf1_{C_i})$。有
$$
  \operatorname{Tr}\Sigma\le C m^{q'},\qquad
  \|\operatorname{Cov}(V-V^0)\|_{\rm op}\le C m^{q'-3}.
$$
第一式逐格算二点。第二式用绝对行和，同格和近邻每项至多 $Cm^{q'-3}$，格心距 $d\ge 4/m$ 时至多 $Cm^{-5}d^{-q-2}$，与[求积误差](point.md#求积误差)相同。因 $q+2>3$ 可和。实共形运动不改变二点。

把 $D$ 分为 $s^3$ 个等盒，$s$ 为正整数，$P_s$ 为其平均投影。$V^0$ 正是 $\Phi_t$ 的 $P_m$ 投影。对 $G(x,y)=|x-y|^{-q}$ 及任意 $s\ge1$，
$$
             \|G-P_s G P_s\|_{\rm HS}\le C s^{-c}.
$$
例如在 $|x-y|\le s^{-1/4}$ 内用 $2q<3$，格胞均值由 Jensen 在略大的邻域估计，外面用一次导数。于是
$$
          \|\operatorname{Cov}((1-P_s)V)\|_{\rm op}
                           \le C(s^{-c}+m^{-c}).
$$
取 $s=\lceil C_1(1+\lambda)^{C_1}\rceil$，$C_1$ 充分大，使右端至多 $\varepsilon_0/\lambda$。对 $(1-P_s)V$ 及 $P_s(V-V^0)$ 用[有号源的二点次高斯界](../locality/covariant.md#实变形的二点范数)。若向量 $U$ 的协方差为 $A_0$，则把平方指数写成独立高斯线性源的平均，在 $\lambda\|A_0\|_{\rm op}$ 充分小时给
$$
           E e^{C_2\lambda |U|^2}
               \le\det(1-C_3\lambda A_0)^{-1/2}
               \le \exp(C_4\lambda\operatorname{Tr} A_0).
$$
所用两项的协方差迹均至多 $C m^{q'}$，可把 $\varepsilon_0$ 取得与 $C_2$ 相配。对 $P_s V^0$ 的每个归一坐标，测试窗经 $P_m$ 后上确界至多 $s^{3/2}$，场运动后换元也只多常数。由[有界体窗的严格次二次增压 (3)](../arm/power.md#结果)，第 $n$ 阶范数至多 $C s^{3/2} n^{1/2-\omega}$，某个 $\omega>0$。对 $2s^3$ 个坐标用平方和，再将指数逐阶相加，得 $E e^{C_2\lambda|P_s V^0|^2}\le B(\lambda)$。三项用 Hölder 合并即得 (5)。

若所有 $\sqrt{2\lambda}|V_i|\le1/4$，则 (3) 的被积式就是削顶后的条件密度。失败概率至多 $C m^3\exp(-c m^{3-q'}/\lambda)$。给定场后，有号乘积对 $\nu$ 的绝对积分至多
$$
               \prod_i\max(1,\sqrt{2\lambda}|V_i|)
                           \le \exp(C\lambda |V|^2).
$$
用 Cauchy 和 (5)，由 $3-q'>q'$ 得失败事件的总代价任意快降，证明 (4)。这一处先把小窗换大才使用整张有号式。

## 从磁核到高斯多项式

记 $S_{n,t}$ 为 $D$ 上的带色 $n$ 点磁核，位置用 Lebesgue 测度，颜色用计数测度。将各位置所在格编号写成 $i_j$，定义分片常值核
$$
   K_{n,t}(x_1,\ldots,x_n)
     =\mathbf1_{\{i_1,\ldots,i_n\ \mathrm{互异}\}}
              \int S_{n,t}(y_1,\ldots,y_n)
                   \prod_{j=1}^n \widetilde\psi_{i_j}(y_j)\,dy_j .
$$
省略未变的颜色。$n>m^3$ 时 $K_{n,t}=0$。有 $r>2$ 和 $\epsilon,c>0$，使 $n\ge1$ 时
$$
 \begin{aligned}
    \sup_t\|\partial_t^b(K_{n,t},S_{n,t})\|_r
           &\le C^n(n!)^{1/2-\epsilon},\qquad b=0,1,2,\\
    \sup_t\|\partial_t^b(K_{n,t}-S_{n,t})\|_2
           &\le m^{-c} C^n(n!)^{1/2-\epsilon},\qquad b=0,1 .
 \end{aligned}                                                       \tag{6}
$$
小实区间可略缩。下面给出细节，特别是不以小窗的 $L^2$ 范数估计测量算子。

* 令 $\mu$ 为 $D$ 的均匀概率或密度 $m^{-3}\sum_i|\widetilde\psi_i|/a_m$ 的概率。后一情形先限 $n\le m^3$。按 (5) 前的同一零质量行和估计及有号源界，
  $$
       \|\Phi_t^1(\mu)-\Phi_t^1(\mathbf1_D)\|_n
                           \le C\sqrt n\, m^{-(3-q')/2}
  $$
  对 $n\ge2$ 成立。故由有界体窗的严格增压，$\|\Phi_t^1(\mu)\|_n\le C n^{1/2-\epsilon_0}$，某个 $\epsilon_0>0$。运动后的权为正，磁核非负。对各色求和、积分，得到
  $\|S_{n,t}\|_{L^1(\mu^n)}\le C^n(n!)^{1/2-\epsilon_0}$，常数可放宽。这里与下文 $\mu^n$ 上的范数都包括颜色。
* 取 $r_1>2$ 使 $q'r_1<3$。有 $\iint |x-y|^{-qr_1}\,d\mu(x)d\mu(y)\le C$。同格至多付 $C m^{-3}\ell^{-qr_1}$，其余按中心距求和。逐项作[实色 Wick 上界](../../os/cluster.md#分量不等式)，得 $L^{r_1}(\mu^n)$ 范数至多 $C^n\sqrt{n!}$，与上项插值即在某个 $r\in(2,r_1)$ 得严格阶乘增益。
* 说明在该插值中保留固定阶 $t$ 导数。记 $d=\min(1,\min_{i\ne j}|x_i-x_j|)$，$W_n$ 为以 $|x-y|^{-q}$ 作边权的全 Wick 和。由[无条件的同步复邻域及实轴插值](../../ward/motion.md#直接推论)，每个固定阶 $b$ 都有
  $$
       |\partial_t^b S_{n,t}(\mathbf x)|
            \le C_b^n n^{C_b}(1+|\log d|)^{C_b} W_n(\mathbf x).
  $$
  只用该文 (5) 的无条件部分，谱输入为[欧氏重构](../../os/field.md)，不使用球面反射。实共形运动和权在小复盘解析，位移差的改变量至多为参数改变量乘原间距的常数倍。于是半径 $c n^{-3}$ 的复盘中用 $(Cn/d)^{Cn}$，实轴用 $C^n W_n$，按该文的 Chebyshev 截断便得此式。奇阶磁核为零。由上一项的距离矩和点对并界，$|\log d|$ 每个固定阶范数只付 $n$ 的多项式，故略减 $r_1$ 后固定阶导数也有 $C^n\sqrt{n!}$ 粗界。对 $t$ 用二次 Taylor 差商
  $$
                \sup\|f'\|
              \le C\big(\sup\|f\|+\sqrt{\sup\|f\|\sup\|f''\|}\big)
  $$
  先取 $f=S_{n,t}$ 再取 $f=\partial_t S_{n,t}$。这在较小实区间上保留严格阶乘增益，允许减小 $\epsilon$。对 $K_{n,t}$ 先取绝对窗，按格内 Jensen 只多 $a_m^n$，第一行得证。
* 证明实轴的差。令 $x_j$ 独立均匀，各给出所在格后按 $|\widetilde\psi_{i_j}|/a_m$ 独立取 $y_j$。任两 $x_j$ 距离小于 $m^{-1/2}$ 的事件概率至多 $Cn^2m^{-3/2}$，包括格号重复。该事件用第一行的 $L^r$ 界和 Hölder 得 $m^{-c}$ 增益。在余下部分格号互异，利用窗的有号积分为一，在积分内写 $S_{n,t}(\mathbf y)-S_{n,t}(\mathbf x)$。从 $x_j$ 向 $y_j$ 同步直线运动，令一个参数单位对应位移 $m^{1/2}(y_j-x_j)$。在固定小实区间内互距保留固定比例，故上项的同一插值适用于此参数的一次导数。具体地，可先对 $x_j+\tau m^{1/2}(y_j-x_j)$ 作 $g_t$ 变换，位移差的 $\tau$ 导数至多为原间距乘固定常数。实轴仍用 $C^n W_n(\mathbf x)$。实际只走 $m^{-1/2}$ 个参数单位，故差的二阶范数至多 $m^{-1/2} C^n\sqrt{n!}$。取绝对窗及 Jensen 后再与无小量的第一行插值，得第二行的 $b=0$。当 $n>m^3$，从第一行留一小部分阶乘增益便可吸收 $m^c$。最后对差用上式的 $t$ 差商即得 $b=1$。

令 $\gamma$ 是双色白噪声，取 $G_i=m^{3/2}W(\mathbf1_{C_i})$。各 $G_i$ 为独立标准二维高斯。用 $I_n$ 表以 $\sqrt{n!}$ 为二阶等距因子的对称 Wiener 积分。在同一噪声上有
$$
       F_{m,t}(G)=\sum_n \frac{\lambda^{n/2}}{n!}I_n(K_{n,t}),
         \qquad
       P_{\lambda,t}=\sum_n\frac{\lambda^{n/2}}{n!}I_n(S_{n,t}).
$$
第一式利用互异格号，第二式是白报告的实际密度，由[磁张量展开](../arm/moment.md#全阶与报告)或先对有限柱测试即可。写 $F_m=F_{m,0},P_\lambda=P_{\lambda,0}$，上点表零时的导数。由 (6) 及高斯超收缩，对每个固定 $p\ge2$，
$$
       \|(F_m,\dot F_m)(G)-(P_\lambda,\dot P_\lambda)\|_p
                     \le B(\lambda)m^{-c}.                         \tag{7}
$$
各自连同二次导数的 $p$ 阶范数至多 $B(\lambda)$。这里及下文用到
$\sum_n (C\sqrt\lambda)^n/(n!)^\epsilon\le B(\lambda)$，由阶乘下界及尾项比值即得。

把 $G_i$ 中任意一部分换回 $X_i$，对 $(F_{m,t},\partial_t F_{m,t},\partial_t^2 F_{m,t})$ 的同一矩界仍成立。事实上 $X_i$ 经固定正交变换成为两个独立公平号，单格只出现一次，所以各阶的二阶范数保持不变，逐位[公平号超收缩](../coboundary/tape.md#角权和负矩)和高斯超收缩仍只花 $C_p^n$。因而由 (4) 的实轴差商，
$$
              \|\dot p_m-\dot F_m(X)\|_{L^1(\nu)}
                                    \le C_A m^{-A}                  \tag{8}
$$
可达到任意预定 $A$，先在 (4) 用更大的指数。实际密度的二次导数 $L^1$ 界只付 $m$ 的固定幂，由[逐格微分 (8)](bit.md#将变差传给得分)即可。相同理由给实际得分 $S_m=\dot p_m/p_m$ 在真实律下的每个固定阶矩以 $m$ 的多项式上界，其幂与辅助选择 $k$ 无关。

## 小密度与实际 Fisher 信息

先有
$$
        E_\nu [p_m |S_m|^4]+
        E_\gamma[P_\lambda|\dot P_\lambda/P_\lambda|^4]
                                         \le B(\lambda).            \tag{9}
$$
白表一项由[升剂后降剂的负矩](../arm/report.md#整盒报告的负矩)和正矩即得。该证明取较高精度为 $\lambda$ 的充分大固定倍数，故负矩也只付 $B(\lambda)$。

对符号表，任给 $h>0$，在 $m^{-1}\le u\le1$ 有
$$
                        \nu\{p_m<u\}\le B(\lambda)u^h.              \tag{10}
$$
固定 $0<\alpha<1$ 充分小，给定选色对所有符号独立翻转，相关系数为 $\alpha$，记此算子为 $N_\alpha$。用星号表示精度 $\lambda/\alpha^2$ 的试验。由 (4)、(6) 及超收缩，对每份选色都有
$$
                \|p_m^*-F_m^*\|_{L^1(B)}\le C_A m^{-A},
                  \qquad \|F_m^*\|_{L^2(B)}\le B(\lambda).
$$
前式的换窗与有号乘积上界对指定选色一致。后式在 (6) 去掉颜色求和只需在各格按指定颜色取核值，另付 $2^{n/2}$。故在 $p_m^*\le C B(\lambda)^2$ 上至少留有一半质量，放大常数即可。确实超出该值的质量至多为 $L^1$ 误差加 $\|F_m^*\|_2$ 乘相应参考概率的平方根。于是 $\|p_m^*\|_{1/2}\ge B(\lambda)^{-1}$。用[逐符号反超收缩](../coboundary/tape.md#角权和负矩)，$\|N_\alpha p_m^*\|_{-h}\ge\|p_m^*\|_{1/2}$。另一方面 $N_\alpha F_m^*=F_m$，故 $\|p_m-N_\alpha p_m^*\|_1\le C_A m^{-A}$。用 $2u$ 检验前一个负矩，误差至多 $C_A m^{-A}/u$，取 $A$ 充分大得 (10)。

实际律下 $E[|S_m|^8]\le C m^{C_*}$，故取 $h$ 与 $b$ 足够大，可在四阶矩中舍去 $p_m<m^{-1}$ 或 $|S_m|>m^b$，代价至多 $B(\lambda)$。在保留集 $E$ 上以 $\mathbf1_E S_m^3$ 测 (8)，取 $A>3b+1$，由 Hölder 得
$$
   \int_E p_m S_m^4\,d\nu
     \le 1+
       \left(\int_E p_m S_m^4\,d\nu\right)^{3/4}
       \left(\int_E |\dot F_m|^4p_m^{-3}\,d\nu\right)^{1/4}.
$$
由 (10) 取 $h>6$ 及 $\dot F_m$ 的八阶矩，末项的积分至多 $B(\lambda)$。这证明 (9)。所有 $A,b,h$ 都可先于 $k$ 固定，不要求实际符号密度的全局负矩。

对 $0<d<1$ 取光滑函数 $\chi_d(u)$，在 $u\ge2d$ 时为 $1/u$，在 $u\le d$ 时为零，满足 $0\le u\chi_d(u)\le1$ 及 $\|\chi_d^{(j)}\|_\infty\le C_j d^{-1-j}$。置 $H_d(u,v)=\chi_d(u)v^2$。由 (9) 和实际律在密度低于 $2d$ 处至多有 $2d$ 的质量，白表一项及符号表一项都可用 $H_d$ 代替 $v^2/u$，误差至多 $B(\lambda)\sqrt d$。这里 $v$ 为各自的实际密度导数。

在符号表一端要把 $(p_m,\dot p_m)$ 换成 $(F_m,\dot F_m)(X)$。为此在 $H_d$ 的第二变量乘光滑截断，$|v|\le m$ 时为一，$|v|\ge2m$ 时为零，导数至多 $C/m$。设 $d\ge m^{-1/4}$。实际表上截掉的误差至多为
$$
           E_\nu[p_m S_m^2;\ |\dot p_m|>m].
$$
这个量也至多 $B(\lambda)m^{-c}$。事实上 $|S_m|>\sqrt m$ 的部分直接用 (9)。若 $p_m>\sqrt m$，由 (4) 和 $\|F_m\|_2$ 有实际概率至多 $C_A m^{-A}+B(\lambda)m^{-1/4}$，再用 (9) 即可。对有号式，撤截断只须用 $C d^{-1}$ 乘 $\dot F_m$ 的四阶矩除以 $m^2$。截断后的测试函数 Lipschitz 常数至多 $C m^2d^{-2}$，故 (4)、(8) 适用。至此得到
$$
 \left|J_{m,\lambda}-E_\nu H_d((F_m,\dot F_m)(X))\right|
                   \le B(\lambda)(\sqrt d+m^{-c}).                 \tag{11}
$$

## 逐格换成高斯

记 $Z=(F_m,\dot F_m)$。在任意混合输入下，将第 $i$ 格置零所得多项式为 $Z^{\setminus i}$。令
$$
       a_i=\sup\|Z-Z^{\setminus i}\|_6,
$$
上确界取全部混合输入。则
$$
             \sum_i a_i^2\le B(\lambda),\qquad
                       \max_i a_i\le B(\lambda)m^{-c}.             \tag{12}
$$
确实，各齐次项先用超收缩付 $C^n$，再在二阶计算。删一格的差对应 (6) 的核限在至少一枚变量属于该格的部分。逐格求二阶平方之和，每项恰计 $n$ 次，取平方根再逐阶求和即得第一式，包括对输入取上确界。对单格用 (6) 的 $r>2$ 及 Hölder，因该部分位置体积至多 $n m^{-3}$，得第二式。

一次只换一个 $X_i$ 为 $G_i$。给定其余输入，$Z-Z^{\setminus i}$ 是该格的线性函数，故在 $Z^{\setminus i}$ 展开 $H_d$ 时，一、二阶项的条件均值前后一致。三阶导数至多 $C d^{-4}(1+|v|^2)$，由 Hölder 和统一矩界，Taylor 余项的期望至多 $B(\lambda)d^{-4}a_i^3$。按 (12) 合计至多 $B(\lambda)d^{-4}m^{-c}$。在全高斯端由 (7) 和一次导数界可换成 $(P_\lambda,\dot P_\lambda)$，代价同阶。结合 (11) 及白表的小密度误差，取 $d=m^{-\xi}$，$0<\xi<\min(1/4,c/4)$ 即证 (1)。

## 原格真号的次序极限

同一常数也能用[六邻点的格差标记](../paths/mark.md#局部标记)检验。为与本页归一相同，置
$$
       a_R^2=E[s_0^1 s_{Re_1}^1],\qquad
       M=\left\lfloor\left(\frac{\pi\sqrt\lambda}{4a_R}\right)^{2/3}
                                                      \right\rfloor .
$$
在 $D$ 等分的 $M^3$ 格上按[一枚远根的试验](../paths/root.md#固定试验)各读两枚互离原格真号，两色各一，不加根，不抽优先数。$L_{R,\lambda}$ 为全表的该格差标记之和对全部真号的条件均值，取同一方向 $K_e$ 和磁权。则
$$
         \lim_{R\to\infty} E L_{R,\lambda}^2=J_\lambda(D),\qquad
         \lim_{\lambda\to\infty}\lambda^{-1/(3-q)}
                       \lim_{R\to\infty} E L_{R,\lambda}^2=\rho .
$$
第一式就是[原格四个多项式的联合极限](../paths/root.md#由原格取极限)只取无根的两项，令全部优先数入选。对每个固定 $\lambda$，格距下界仍为 $c_\lambda X_R^{1/3}$，归一与盒单位只差有正有限极限的因子，真号第一谐波给 $(4/\pi)a_R M^{3/2}\to\sqrt\lambda$。故两项极限为 $P_\lambda,\dot P_\lambda$，由[原格得分全矩](../paths/mark.md#局部标记)及正密度可取真实二阶矩。第二式仍用体积极限。原格这里使用的是格差标记的二阶矩，未假设它来自连续统计模型，也未将 (1) 的速率传给原格。
