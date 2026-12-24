# 不假定磁化率发散的远端方程

研究推导，待复核。三维最近邻单位球面铁磁，$g$ 为零场偶周期极限的点积二点，$G_0=\mathcal L^{-1}(0)$。本页用于比较[共同平移](shift.md)两侧，特别是不排除重入时可能出现的任何可和岛。假设
$$
    |\beta-NG_0|\le C_0,\qquad m_*(\beta)=0 ,
$$
$C_0$ 任意固定，$N$ 充分大。不要求 $\beta\in\mathcal D_N$。常数可依赖 $C_0$。记 $L=\log(2N)$，$b=\beta/N$，$G=\mathcal L^{-1}/b$，$H_0=N^{51/100}$。

## 结论

可取同一个实数 $\mu$，令 $\epsilon_N=C L^{70}N^{-1-1/240}$，使得
$$
  \boxed{\begin{gathered}
       -\epsilon_N\le\mu\le C L^{30}/N,\\
       |(\beta\mathcal L+\mu)g(a)|
         \le (C L^{70}/\langle a\rangle^2+\epsilon_N)g(a)+C N^{-18}
                                                      \quad(a\ne0).
  \end{gathered}}                                                     \tag{1}
$$
又有严格正的局部平均 $\gamma$，在 $|a|_\infty\ge H_0-2$ 时满足
$$
  \boxed{\quad
       |\gamma(a)/g(a)-1|\le C N^{-1/200},\qquad
       |(\beta\mathcal L+\mu)\gamma(a)|\le\epsilon_N\gamma(a).
  \quad}                                                             \tag{2}
$$
第二个方程即使在二点指数小的位置也没有附加的绝对误差。由此可读出可和侧的[磁化率与指数衰减率](scale.md)。

## 短程的常数

由[钉点方程 (5)–(6)](../../../ising-to-o-n/work/phase-diagram/window.md#固定原点)，
$$
   0\le\delta\le12(NG_0-\beta)\le12C_0,\quad
   |\beta\mathcal Lg(a)|\le Cg(a)\ (a\ne0),\qquad
   \|g-G\|_\infty\le G_0/b-1\le C/N.                                \tag{3}
$$
最后一步用零磁化时无零频原子。由相邻传播 $g>0$。先在 $\rho=\min(|a|_\infty,\sqrt N)$ 的尺度上用[响应方程](response.md)与[多对数窗口的对角读数](mass.md#对角读数与远点的关系)。这些步骤的输入只有 (3) 及由第二项得到的局部比值和差分界。特别 $|\delta|\le2$ 可换成 $|\delta|\le C$，$\varepsilon$ 可缩为 $C/N$，因此只须直接估计 $g-G$ 的费用，不必扣截距。得到
$$
  \left|\frac{\beta\mathcal Lg(a)}{g(a)}-\kappa\right|
       \le C L^{30}/\rho^2,\qquad
       \kappa=2-\delta-D_0^*,\qquad
                 a\ne0,\quad g(a)\ge N^{-20}.                       \tag{4}
$$

取足够小的固定 $c_1$，由 (3)，$g(a)\asymp 1/\langle a\rangle$ 在 $|a|_\infty\le3c_1 N$ 成立。用支于 $c_1N\le |a|_\infty\le2c_1 N$、在中间三分之一环带为一的平滑非负截断乘 (4) 的分子式后求和，分部花费至多 $C\beta$，截断后的二点和为 $N^2$ 阶。因而
$$
                         |\kappa|\le C L^{30}/N .                    \tag{5}
$$
这替代了此前使用的不可和性。由 (4)–(5)，[主部抵消](cancel.md)及[远点作差 (2)](difference.md#结论)对相应点源继续成立，后者只取到该页的原点一节。

固定 $a_0=\lceil 2H_0\rceil e_1$，定义 $\mu=-\beta\mathcal L g(a_0)/g(a_0)$。其绝对值至多 $C L^{30}/N$。任意 $g(a)\ge N^{-18}$ 的非零点与 $a_0$ 作差，便得到 (1) 的第二行。很小的二点用 (3)。余下要证明 (2) 和 $\mu$ 的下界。

## 远端带光滑权时的三个窗口

对 $S\le H_0$，取偶非负概率权 $f_S$，由伸缩一个非零光滑截断后归一化得到，支撑于 $Q_{S/100}$，$|\nabla^k f_S|\le C_k S^{-3-k}$。设 $|a|_\infty\ge S/2$，且 $g$ 在 $Q_{S/8}(a)$ 内与 $g(a)$ 可比。记
$$
        m_S(a)=(f_S*g)(a),\qquad
        C_{0,f}=\sum_x f_S(x-a) C_{0x}.
$$
将[响应方程](response.md)的 $C_{0a}$ 换成 $C_{0,f}$，分母换成 $m_S(a)$。于是 $w_v=m_S(a-v)/m_S(a)$。在 $Q_{c_0S}$ 内，源项及其一阶微分仍有界，(2)–(3) 两式不变。原点恒等式中的 Laplace 比换成 $\beta\mathcal Lm_S(a)/m_S(a)$。这可逐项加权，分母不微分。现在 $w$ 的一阶差分和二阶差分直接由 $f_S$ 支付，分别为 $C/S,C/S^2$。所有粗界仍由[远腿累积量](cumulant.md#结论)得到。即使 $m_S(a)$ 极小也成立。

此时[三标签平均 (2)](average.md#结论)的右边可取 $C/s$，其中 $2\le s\le S/L^3$。给出省去单端反射内插的做法。把整个式子同时平移 $l$，再对 $l\in Q_s$ 作算术平均。于是要估计
$$
 \frac N{m_S(a)}\sum_{l,x,u,v}
    \frac{\mathbf1_{\{l\in Q_s\}}}{|Q_s|}
    f_S(x-a-l)p_s(u-j-l)p_s(v-k-l)
                   \operatorname{Cov}(C_{lx},C_{uv}).
$$
把 $x-a$ 限于 $Q_{S/20}$，$u-j,v-k$ 限于 $Q_{2s}$。对三份平移后的权分别按边长 $\lceil32 S\rceil,32s,32s$ 周期化并取 Fourier 展开。三份系数绝对和分别至多 $C/S^3,C/s^3,C/s^3$，由[窗口分离](average.md#平移后的三个窗口)的四次分部即得。
将三个体积倒数放入相应窗口。每个项的远标签 $x$ 与任一近窗的绝对值二点至多 $C m_S(a)$，其余两个近窗各有范数 $O(1/\sqrt s)$。故由[点积累积量 (2)](cumulant.md#结论)得到所需比较。与[点源三标签平均](average.md)不同，此处没有需要除以远端二点的插值误差。

## 先作较小的平均

令 $S=N^{2/5}$。对 $|a|_\infty\ge H_0/4$，由 (3) 和[局部差分](../../../ising-to-o-n/work/phase-diagram/mass.md#二远端附近的相对变化)，
$$
       |g(a-v)/g(a)-1|\le C N^{-1/10}\quad (|v|_\infty\le S).
$$
因此前节可用。在半径 $S$ 上重复[同步迭代](response.md#同步迭代)和 (4) 的原点测试，利用 $S\le\sqrt N$ 及 (5)，得
$$
       |\mathcal Lm_S(a)|\le C L^{30} m_S(a)/(N S^2)
                                   \qquad (|a|_\infty\ge H_0/4).
$$
这里只改动了原点的点积因子，所有接触项离开远端支撑。此时 $g$ 与 $m_S$ 的相对误差已是 $O(N^{-1/10})$。

取 $S'=N^{503/1000}$。对 $|a|_\infty\ge H_0-2$，在 $Q_{H_0/2}(a)$ 里 $|\mathcal Lm_S|\le C m_S/H_0^2$。由[局部热核与差分](cancel.md#初始界的半径)，
$$
     |m_S(a-v)/m_S(a)-1|\le C S'/H_0\quad (|v|_\infty\le S').
$$
这就给出 $g$ 在 $Q_{S'}(a)$ 上的相对变化 $O(N^{-1/200})$。置 $\gamma=m_{S'}$，得到 (2) 的第一式。

## 在较大的窗口作差

现在将 $S'$ 用作[主部抵消](cancel.md)中的 $H$，远端用 $f_{S'}$。所需的三标签平均由上文给出，(5) 与 (3) 给出 $|1-\delta-(D^*_0-1)|\le C L^{30}/N$。因此该页结论成立。再将此次平均源与 $a_0$ 点源作差，使用[远点作差 (2)](difference.md#结论)。源项一阶微分中的平移现在把 $f_{S'}$ 的中心平移，与 $a_0$ 作同样位移。所用位移不超过 $2(S')^{1/5}+2$，平移后仍有相同的相对二点界和光滑权界。

于是
$$
       \left|\frac{\beta\mathcal L\gamma(a)}{\gamma(a)}+\mu\right|
            \le C L^{70}\left((S')^{-2}+N^{-1}(S')^{-1/120}\right)
            \le \epsilon_N .
$$
这里 $2\cdot503/1000>1+1/240$ 且 $(503/1000)/120>1/240$。至此 (2) 已证。

若 $\mu<-\epsilon_N$，则外区有 $\beta\mathcal L\gamma\ge c_N\gamma$，$c_N>0$。取任意大、完全位于外区的立方盒，以其中第一 Dirichlet 本征函数 $\psi$ 乘此式求和。$\psi$ 补零后盒外的 $\mathcal L\psi$ 非正，盒内等于 $\lambda_1\psi$，$\psi$ 在盒内严格正。因此 $c_N\le\beta\lambda_1$，与盒可任意大矛盾。这给出 (1) 的第一行。
