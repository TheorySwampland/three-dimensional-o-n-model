# 用割的一侧二点求和，容许高秩匹配的总强发散

**研究推导，待复核。** 改进[磁响应归一化的拼接](ports.md)。这里即使在两块间作一一匹配，边强之和也容许增长。关键是先消掉自由块的纯磁场配分，再对任意多枚外插入作矩估计。外插入个数为 $n$ 时，必须把损失压到 $C^n n^{n/2}$，才能在另一侧用同阶的二点配对估计求和。

## 定理

沿用[自由块记号](ports.md#结论)。固定整数 $N\ge3$，各个自由块单泡常数至多为 $C_0$，不同块间加作用 $\sum_e\lambda_e M_{a_e}\cdot M_{b_e}$，所有列和系数非负，将 $A_P(a_e)=A_Q(b_e)=1$ 的归一化因子吸收入 $\lambda_e$，去掉零项。令
$$
 u_{PQ}=\sum_{e:\,P\leftrightarrow Q}\lambda_e a_e,\qquad
 \sigma_P(v)=G^P(v,v)^{1/2},\qquad
 d_{PQ}=\max\{\sigma_P(u_{PQ}),\sigma_Q(u_{QP})\}.
$$
方向按需要互换，$a_e$ 取 $P$ 侧，故 $u_{QP}$ 是同一批边的 $b_e$ 加权和。若
$$
                       \max_P\sum_Q d_{PQ}\le\epsilon_N              \tag{1}
$$
对足够小的 $\epsilon_N>0$ 成立，则整图有至多 $C(N,C_0)$ 的单泡常数。

按 $\sigma_P(a_e)\le C_N$，(1) 覆盖[前稿的弱耦合条件](ports.md#结论)，至多调整小常数。它还允许**任意块间非负矩阵**，取每个点对为一项即可。此时按 $1\le A_P(\mathbf1_i)\le C_N$，只需在自由二点的范数下计算各块之间边强矩阵的行和列和，常数允许依赖 $N$。

## 小复磁场下的外插入矩

固定一个自由块，省略块标。取 $g\ge0,\ J(g)=1$，$X_g=\sqrt N M_g^1$，允许 $G(g,g)$ 很大。对非负列 $c_j$ 满足 $A(c_j)\le1$，颜色 $\alpha_j$ 任取。存在 $r_N>0$，对 $|z|\le r_N$，
$$
 \boxed{\displaystyle
   \left|
   \frac{\mathbb E e^{-\mathrm i z X_g}
                     \prod_{j=1}^n M_{c_j}^{\alpha_j}}
        {\mathbb E e^{-\mathrm i z X_g}}
   \right|\le C_N^n n^{n/2},\qquad n\ge1 .}                         \tag{2}
$$

用[加边相对界证明](ising.md#加边时四阶亏损的相对界)的实锥、$p_k$ 及 (5)。令 $v=(g,0)$，$u$ 为任一锥方向，其时间列 $a$ 满足 $A(a)\le1$。记 $Z$ 为自由配分，归一到 $Z(0)=1$。这里
$$
  p_4(v)=1/(N+2),\quad G(g,a)\le1,\quad G(a,a)\le C_N .
$$
沿 $v+t u$ 由该文 (5) 积分知 $p_4(v+t u)\le C_N$ 对 $0\le t\le1$ 成立。对每个 $k\ge4$，实稳定逼近的实根倒幂和给
$$
   |\partial_{v+t u}^k\log Z(0)|\le(k-1)!\,p_4(v+t u)^{k/4}.
$$
对奇数阶亦成立，也可直接用零场奇矩消失。左边除绝对值外是次数至多 $k$ 的多项式，其每个系数至多 $(k-1)!\,C_N^k$。例如在 $j/k$、$0\le j\le k$ 插值，各 Lagrange 基的系数绝对值和之和至多 $2^k k^k\sum_j[j!(k-j)!]^{-1}\le (4e)^k$。从而在一个只依赖 $N$ 的小圆盘 $|z|\le 2r_N$ 内，$Z(zv)$ 无零点，且
$$
                |\partial_u\log Z(zv)|+|\partial_u^2\log Z(zv)|\le C_N .
$$
确实先沿 $v$ 看对数级数收敛半径，再对后两式逐项展开，$k\ge4$ 用刚才的一次、二次系数，二阶只需混合二点与 $u$ 自身二点。这里从未用 $G(g,g)$ 控制误差。

接下来保留固定 $z$，先设 $\operatorname{Im}z\ge0$。取[实稳定逼近](../../../continuity/cone-source.md#实铁磁图)中的多项式 $P$，在足够靠后的逼近上，前述两个对数导数在 $zv$ 仍有界，$P(zv)\ne0$。所有关于 $s$ 的根 $\rho$，
$$
           \frac{P(zv+s u)}{P(zv)}=\prod_\rho(1-s/\rho),
$$
都在闭下半平面。对边界方向可先补一个趋零的内锥虚部，再用 Hurwitz。于是 $\operatorname{Im}(1/\rho)\ge0$，且
$$
 \sum_\rho |1/\rho|^2
   \le\left|\sum_\rho 1/\rho^2\right|
        +2\left|\sum_\rho 1/\rho\right|^2\le C_N .
$$
末步恰用上面的一、二阶对数导数。由 $|1-w|\le\exp(-\operatorname{Re}w+|w|^2/2)$ 乘回各因子，取逼近极限，对下半平面用共轭，得
$$
                |Z(zv+s u)/Z(zv)|\le e^{C_N(|s|+|s|^2)} .
$$
在 $|s|=\sqrt n$ 作 Cauchy，重复 $n$ 次的方向导数除以 $Z(zv)$ 至多 $C_N^n n^{n/2}$。极化到任意 $n$ 个此类锥方向时，把任一子集之和先除以 $n$，时间列仍满足约束，因为 $A$ 次可加。容斥极化多付 $2^n n^n/n!\le(2e)^n$。最后每个纯色列均是至多两个这样的锥方向的线性组合，系数绝对值至多一，证明 (2)。

## 逐块切开

以下在任何诱导块集合里切出块 $P$，其余图为 $R$，所有穿割项调向 $a_e\in P,b_e\in R$，记 $U$ 为穿割作用，$\mathbb E_0$ 为两侧自由乘积，$G^R$ 为余图的二点。由块数归纳先证
$$
              G(g,g)\le2G^P(g,g)\qquad(0\le g\text{ 支在 }P).
                                                                      \tag{3}
$$
单块为起点。归纳假设用于 $R$，故
$$
    \delta=\left\|\sum_{e\text{ 穿割}}\lambda_e b_e\right\|_{G^R}
           \le\sqrt2\sum_Q\sigma_Q(u_{QP})\le\sqrt2\,\epsilon_N ,
$$
其中 $\|c\|_{G^R}=\sqrt{G^R(c,c)}$。将 $U^n$ 展开成有序的 $n$ 枚标记。余图一侧每个混色矩由单色矩上控，因球面配对系数非负。由[单色配对估计](../next/bubble.md#任意源和权的低精度展开)，每一对标记贡献 $G^R(b_e,b_d)$，另付 $C_N^n$。将所有指标按 $\lambda$ 求和，每一配对贡献 $\delta^2$。自由块侧用 Hölder 和同一偶矩估计，绝对矩至多 $C_N^n n^{n/2}$，因为 $\sigma_P(a_e)\le C_N$。计入颜色数与配对数，即得对偶数 $n\ge2$
$$
                    \mathbb E_0 U^n\le (C_N n\delta)^n .
$$
从而 $\|e^U-1\|_{2,0}\le C_N\delta$，分母至少为一。$|M_g|^2$ 用四矩界与 Cauchy 即闭合 (3)，同[前稿](ports.md#切出一块)。由分子正系数和分母至多二，有 $G^P(i,j)\le 2G(i,j)$ 与 $G^R(i,j)\le 2G(i,j)$，各用于所在侧。

若 $J_P(g)=1$，上面 $U^n$ 的估计在自由块一侧按 (2) 换成小复磁场的归一化矩仍然成立，奇数阶由余图奇矩为零消失。因此在 $|z|\le r_N$，
$$
             \left|\frac{\mathbb E_0 e^{U-\mathrm i z X_g}}
                              {\mathbb E_0 e^{-\mathrm i z X_g}}-1
                   \right|\le C_N\delta^2 .
$$
在此圆盘取对数再以 Cauchy 估计原点四阶导数，按齐次性恢复，得全图律
$$
             |J(g)-J_P(g)|\le C_N\delta^2 J_P(g).                    \tag{4}
$$

## 保留两端的配对

取 $u,g\ge0$ 支于 $P$，$k\ge0$ 支于 $R$。有
$$
 \begin{aligned}
 G(u,g)&\le C_N G^P(u,g)+C_N \delta^2\sigma_P(u)J_P(g)^{1/4},\\
 G(u,k)&\le C_N\sigma_P(u)\,\sigma_P(w),\qquad
            w=\sum_{e\text{ 穿割}}\lambda_e G^R(b_e,k)\,a_e .
 \end{aligned}                                                       \tag{5}
$$
第一式在 $\mathbb E_0[X_u X_g U^n]$ 中两侧均用配对估计。$n$ 偶时，$P$ 侧若 $u,g$ 自成一对则给 $G^P(u,g)$，若各与标记配对则 $n\ge2$，有
$$
       G^P(u,a_e)G^P(g,a_d)\le C_N\sigma_P(u) J_P(g)^{1/4}.
$$
其余 $P$ 侧配对均有界，$R$ 侧按上节求和得 $\delta^n$。所有配对、颜色和指数级数的 $1/n!$ 共至多 $C_N^{n+1}$，故得第一式。

第二式只剩奇 $n$，在 $R$ 一侧指定与 $k$ 配对的那枚标记 $e$。先对这个位置求和，便把 $P$ 侧对应列替换为 $w$，因该列在配对中只出现一次。其它 $P$ 侧标记的 $\sigma_P$ 范数有界，对每条配对都用二点 Cauchy，总代价至多 $C_N^{n+1}\sigma_P(u)\sigma_P(w)$，包括 $u,w$ 直接相配的情形。$R$ 侧余下的配对给 $\delta^{n-1}$，计数同前，得第二式。

## 传回全图

对 $f,h\ge0$，写 $g_P=f\mathbf1_P,\ h_P=h\mathbf1_P$。置
$$
 T_P=\max_{e\text{ 接 }P} G(a_e,f)
$$
其中 $a_e$ 仍取在 $P$ 侧，空集最大值为零。在 (5) 取 $k=f-g_P$，由 $G^R(b_e,k)\le2G(b_e,f)\le 2T_Q$ 及逐项非负性，
$$
                       \sigma_P(w)\le2\sum_Q d_{PQ}T_Q .
$$
令 $u$ 逐个取为端点列，(5) 两行给
$$
                 T_P\le C_N J_P(g_P)^{1/4}+C_N(dT)_P .
$$
由对称行和，$d$ 在 $\ell^4$ 上的范数至多 $\epsilon_N$，选得足够小吸收。由 (4) 及全图亏损超可加，
$$
                 \sum_P T_P^4\le C_N\sum_P J(g_P)\le C_N J(f).
$$

最后在 (5) 令 $u=\sqrt{h_P}\,v$（逐点乘），$v\ge0,\ \|v\|_2\le1$。此时 $\sigma_P(u)^2\le B_P(h_P)\le 2 B(h_P)$，因为加权二点的算子范数不超过 Hilbert–Schmidt 范数。第一式的首项用自由块单泡界估计。对 $v$ 取上确界即得
$$
   \|\sqrt{h_P}\,G f\|_2\le
        C(N,C_0) B(h_P)^{1/2}
                 \left[J(g_P)^{1/4}+(dT)_P\right].
$$
平方求和，用 Cauchy 与 $\sum_P B(h_P)^2\le B(h)^2$ 就是所求单泡界。

## 例子及缺口

每块为 $k$ 个点的固定边强自由链，块图的度数有界。链内二点按距离几何衰减，自由单泡界由[路径宽度稿](../further/foursite.md)给出。在每对相邻块间作任意一一匹配，每边强 $c/\sqrt k$，则 $d_{PQ}\le C_N' c$，常数还依赖固定链边强。于是 $c$ 足够小时定理适用。每个割的总强 $c\sqrt k$ 发散，跨块矩阵秩为 $k$，不需要在匹配边之间添加任何额外连边。

若块间是完备二部图，每边改为 $c/k$，块上全一列的磁响应至多 $C k^{3/4}$，见[磁响应稿](ports.md#尺度)。只用一个乘积并归一化后，$d_{PQ}$ 至多 $C c k^{1/4}$，故取每边 $c/k^{5/4}$ 即满足条件，界面总强可达 $c k^{3/4}$。

对于三维立方格按平面分层，固定正强度的一一匹配割仍有 $d_{PQ}\ge c\sqrt k$，单靠对角二点就可见。这里收获的是用方差替代一侧的总质量，以及复磁场下任意高阶的统一插入上界。尚未证明对三维临界全格的尺度一致下界。

## 高度数块图的改进

(1) 中行和还可改为
$$
                           \|d\|_{\ell^4\to\ell^4}\le\epsilon_N .     \tag{6}
$$
例如有 $m$ 个叶块的星形图，设所有非零 $d_{PQ}=t$，则此范数为 $m^{3/4}t$，而最大行和为 $mt$。取 $t=c m^{-3/4}$ 时，中心行和也可以发散。

由于 $d$ 对称，$\ell^2$ 范数也至多 $\epsilon_N$。例如直接将对应谱半径的特征向量代入 (6)。把 (3) 的归纳命题加强到**跨块的任意非负总列**，
$$
        G(f,f)\le2\sum_P \sigma_P(g_P)^2,\qquad g_P=f\mathbf1_P .
$$
于是对任何 $P$，由余图的归纳假设，
$$
      \delta\le\sqrt2\left(\sum_Q\sigma_Q(u_{QP})^2\right)^{1/2}
                \le\sqrt2\|d\|_{\ell^2\to\ell^2}.
$$
这已足以进行上文到 (5) 为止的全部计算，且 $G(g_P,g_P)\le(1+C_N\epsilon_N)\sigma_P(g_P)^2$。基本情形为单块，所有子图的块矩阵都是主子阵。

为闭合加强的归纳，在本次归纳的图中记 $s_P=\sigma_P(g_P)$。沿用 $T_P$，在每个块中对 $u=a_e$ 用单块二点 Cauchy 估计内源，(5) 第二式估计外源，得
$$
         T_P\le C_N s_P+C_N(dT)_P,\qquad
         \|T\|_2\le C_N'\|s\|_2.
$$
再在 (5) 第二式取 $u=g_P$ 并求和，得到
$$
 G(f,f)\le (1+C_N\epsilon_N)\|s\|_2^2+C_N\langle s,dT\rangle
                     \le(1+C_N'\epsilon_N)\|s\|_2^2 .
$$
取足够小的 $\epsilon_N$ 即可。其后从 (5) 向单泡界传递的证明只使用 (6)，故结论成立。

## 对单个磁窗直接使用复插入界

(2) 的时间列条件 $A(c_j)\le1$ 实际上只用到了
$\sigma(c_j)\le C_N$ 与 $G(g,c_j)\le1$，这里 $J(g)=1$。因此不要求自由图有单泡界，就得到任意有限图上局部观测的高阶混合累积量控制。举例，非负 $g,c$，令 $W=M_c^\alpha$。对 $n\ge1,\ k\ge1$，
$$
 \left|\partial_t^k
        \left.\frac{\mathbb E[e^{tX_g} W^n]}{\mathbb E e^{tX_g}}
                  \right|_{t=0}\right|
 \le k!\,C_N^{k+n} n^{n/2} J(g)^{k/4}
      \left[\sigma(c)+\frac{G(g,c)}{J(g)^{1/4}}\right]^n .
$$
取 $g\ne0$，由齐次化后在 (2) 的圆盘上作 Cauchy 得到。这里微分保留整项 $W^n$ 作为一个累积量槽位。对于单点 $c$，方括号有一致上界，与 $G(g,g)$ 无关。

## 在三维全格上，W 对稀有磁化事件的一个后果

取[磁化率端点、偶周期极限态 $\nu$ 及 $\Phi_R$](../README.md#阈值态与单位)，固定非零、非负光滑紧支实测试 $f$。令
$$
 Y=\frac{\Phi_R^1(f)}{\sqrt{\nu(\Phi_R^1(f)^2)}}=X_g,\qquad
 \eta=J(g)^{1/4}
      =\left[\frac{N+2}{2}\Delta_R(f)\right]^{1/4}.
$$
这里 $g$ 已按本页 $X_i=\sqrt N s_i^1$ 的单位换算。由[四点 Wick 假设 W](../README.md#必须再证什么)，$\eta\to0$。下述推论只需这个单窗条件。对 $1\ll x=x_R\ll \eta^{-1}$（即 $x\to\infty,\ \eta x\to0$）有
$$
 \begin{aligned}
  \nu(Y\ge x)&=(1+o(1))\frac{e^{-x^2/2}}{\sqrt{2\pi}\,x},\\
  \nu(F\mid Y\ge x)-\nu(F)&=o(1).
 \end{aligned}                                                       \tag{7}
$$
$F$ 可为任意固定个格点自旋的固定连续函数，误差对点的位置一致，包括随 $R$ 选择，允许重合。不需假定这些格点之间解耦。

先在有限图上证明一致界。写
$$
      \log\mathbb E e^{tY}=t^2/2+L(t).
$$
实根倒幂和给 $|L(t)|\le C_N\eta^4 |t|^4,\ |L'(t)|\le C_N\eta^4|t|^3$ 于复盘 $|t|\le c_N/\eta$。确实纯时间方向的四次倒幂和为 $\eta^4/(N+2)$，高次按该量的 $k/4$ 次幂控制。若 $F$ 为固定次数的坐标单项式，$|\!F|\le1$，取 $P=1$ 或 $P=1+F$。由 (2) 与 Cauchy，
$$
          R_P(t)=\frac{\mathbb E[P e^{tY}]}{\mathbb E e^{tY}},
   \quad |R_P(t)|\le C,\quad |R_P'(t)|\le C\eta
                        \quad(|t|\le c_N/\eta)
$$
减小 $c_N$ 即可。这里取 $g/\eta$ 作 (2) 的源，单点列只需除以统一常数。有限支撑的这些解析估计均可传到 $\nu$，因为每个固定窗有界，偶周期近似下矩母函数及其导数紧一致收敛，方差和 $J$ 收敛，非零正窗的 $J$ 有单点正下界，盘内无零性由上面的对数界传递。

在 $e^{xY}$ 归一倾斜下，以 $P$ 加权取 $Y-x$ 的有限正测度 $\mu$。取 $\gamma$ 为质量 $R_P(x)$ 的中心标准高斯测度。则
$$
 \widehat\mu(u)=e^{-u^2/2+L(x+\mathrm i u)-L(x)}R_P(x+\mathrm i u),
 \qquad
 |\widehat\mu(u)-\widehat\gamma(u)|\le C\eta |u|e^{-u^2/2}
                          \quad (|u|\le T=c_N/(2\eta)).
$$
因为圆盘内 $|L|$ 有界，$|L'|\le C\eta$。故两分布函数一致相差至多 $C\eta$。简述平滑步骤。以 $D$ 表分布函数差，取非负 Schwartz 概率密度 $K$，频谱限于 $[-1,1]$，例如用半宽频谱的实 Schwartz 函数平方再归一。对 $K_T(y)=T K(Ty)$，Fourier 反演给
$\|D*K_T\|_\infty\le C\int_{-T}^T|\widehat\mu-\widehat\gamma|\,du/|u|\le C\eta$，
因总质量相等且有一阶矩。选固定 $b$ 使 $K$ 在 $[-b,b]$ 外质量小于 $1/4$。在 $D$ 的近正最大点向右移 $b/T$ 后读卷积，或在负最小点向左移同样距离，由 $\mu$ 正性及 $\gamma$ 密度有界，得到
$\|D*K_T\|_\infty\ge \|D\|_\infty/2-C/T$，证毕。

对有界变差函数 $e^{-xy}\mathbf1_{y\ge0}$ 应用此界，撤回倾斜得
$$
 \nu(P\mathbf1_{Y\ge x})=e^{-x^2/2+L(x)}
   \left[
     R_P(x)\int_0^\infty e^{-xy-y^2/2}\frac{dy}{\sqrt{2\pi}}
      + O(\eta)\right].
$$
积分等价于 $1/(\sqrt{2\pi}x)$，$L(x)=o(1)$，$R_P(x)=\nu(P)+O(\eta x)$。取 $P=1,1+F$ 再相减即得 (7)，一般连续函数由紧集多项式一致逼近。

该结论给出在假设 W 时可以检验的稀有事件，尚未证明临界球面模型违反 (7)。
