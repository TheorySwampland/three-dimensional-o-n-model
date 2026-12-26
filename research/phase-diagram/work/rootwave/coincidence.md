# 两份周期盒的模长接近概率与高序号根的斜率

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$，严格零场，全部偶边长 $L$。沿用[整盒窗口](shell.md)的 $M=\bar s$、$B=|M|^2$、$b=\mathbb E B$、绕数方差 $K$。取两个独立副本，撇号区分第二份。设
$$
       R=|M|/\sqrt b,\qquad
       A_L=\mathbb E \exp\!\left[-\frac{L^2}4
                        \log^2\!\left(\frac{|M|}{|M'|}\right)\right] .
$$
零模长事件概率为零。$A_L$ 不涉及磁化率归一化，权重非负、有界且不显含温度。

## 统一极限

置 $d=(N-1)/2$，$\lambda_n=4\pi^2|n|^2$，$n\in\mathbb Z^3\setminus\{0\}$。定义
$$
  f(0)=0,\qquad
  f(s)=\frac{2}{\sqrt\pi}\int_0^\infty e^{-t^2}
          \prod_{n\ne0}\left(1+\frac{t^2}{s^2\lambda_n^2}\right)^{-d}dt
        \quad(s>0).
$$
$f$ 连续、严格递增，$f(s)\sim c_* s$ 当 $s\downarrow0$，$0<c_*<\infty$。直接换元 $t=su$，用两根以上非零频率作可积控制。令 $\rho(\beta)$ 为体刚度，在 $m_*(\beta)=0$ 时取零。则在任意正紧温区，
$$
     \boxed{\qquad
           A_L\longrightarrow f(\rho(\beta))\quad\text{一致}.
           \qquad}                                                  \tag{1}
$$
还对任意[整盒窗口 (1)](shell.md#结论)允许的 $\zeta>0$ 有
$$
      \boxed{\qquad
       \frac{c_N}{1+L\sqrt{\min(\Delta_L,E_L)}}\le A_L
                 \le C_\zeta\left(\frac{1+K}{L}\right)^{\zeta/2}.
               \qquad}                                              \tag{2}
$$
两种缺口见[首根与首驻点](gap.md)。

上界只须给定 $R'$。当 $0<t\le L$，若 $|L\log(R/R')|\le t$，则 $|B/b-(R')^2|\le C t(R')^2/L$。按[整盒窗口 (1)](shell.md#结论)上估其概率，用 $\mathbb E (R')^2=1$ 得
$$
        \Pr(|L\log(R/R')|\le t)
           \le C_\zeta(1+t)^\zeta\left(\frac{1+K}{L}\right)^{\zeta/2}.
$$
再以 $t e^{-t^2/4}/2$ 积分，尾部指数小。下界先注意在某个固定 $0<c<C<\infty$ 间，$\Pr(R\in[c,C])\ge c'$，由四阶矩界可得。若 $\Delta_L$ 或 $E_L$ 足够小，按[单球面切线与最低点 (4)](gap.md#单球面曲线)，存在 $a>0$ 使
$$
              \mathbb E\min(1,(B/a-1)^2)
                             \le C_N\min(\Delta_L,E_L).
$$
故 $\log |M|$ 在一个长度不超过 $C\sqrt{\min(\Delta_L,E_L)}$ 的区间中有固定正质量。缺口不小时用刚才的 $[c,C]$ 即可。将区间按长度至多 $1/L$ 等分，两个样本落入同一格的概率由 Cauchy 给 (2) 左端。

在有序紧区间，由[全偶宽度模长律](pair.md#全偶宽度的矩输入)有 $L\log(|M|/|M'|)\Rightarrow X_\rho-X'_\rho$，这里 $X_\rho$ 如[模长律 (1)](shape.md#结论)。高斯 Fourier 公式给
$$
     \mathbb E e^{-(X_\rho-X'_\rho)^2/4}
            =\frac{2}{\sqrt\pi}\int_0^\infty
                                e^{-t^2}|A_\rho(\mathrm i t)|^2\,dt
            =f(\rho).
$$
沿趋向零磁化点的任意温度列有 $K/L\to0$，于是 (2) 给 $A_L\to0$。再用[刚度连续](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，即得统一收敛。

## 不用模长的读数

令
$$
     F_L(z)=\mathbb E e^{\mathrm i z M^1/\sqrt b}
           = \mathbb E\phi(z R),\qquad
     c_N^0=2^{d-1}\Gamma(N/2)/\sqrt\pi .
$$
与[原始特征函数](stationary.md)相比，自变量除以了 $V\sqrt b$。对每个固定整数 $k\ge1$，
$$
 \boxed{\qquad
     \frac1{(c_N^0)^2\sqrt\pi\,L}
           \int_0^\infty e^{-z^2/L^2} z^{2d}|F_L^{(k)}(z)|^2\,dz
                   \longrightarrow f(\rho(\beta)).
        \qquad}                                                     \tag{3}
$$
仍在任意正紧温区一致。第一导数或第二导数均可用。

事实上由[非负磁窗的半径负矩](../../../ising-to-o-n/work/non-gaussianity/cascade/radius.md)，$\mathbb E R^{-a}\le C_{N,a}$ 对每个 $a<d$ 成立，正矩用 Lee–Yang。故[单球面端点展开 (4)](envelope.md#逐根识别)给
$$
   z^d F_L^{(k)}(z)
       =2 c_N^0\,\mathbb E\left[R^{k-d}
                \cos(zR+\pi(k-d)/2)\right]+O_k((1+z)^{-1/2}).
$$
用 $u=zR$ 时端点展开的归一误差至多 $C\min(1,1/u)$，只需半次负幂。这也是取 $k\ge1$ 的原因。平方后取两个独立副本，差频项作高斯积分，和频项按
$$
  \left|\int_0^\infty e^{-y^2}\cos(L(R+R')y+c)\,dy\right|
                            \le C\min(1,1/[L(R+R')])
$$
估计，仍只付半次负幂。因此 (3) 左边等于
$$
     \mathbb E\left[(RR')^{k-d}
                     e^{-L^2(R-R')^2/4}\right]+O_k(L^{-1/2}).        \tag{4}
$$
权 $(RR')^{k-d}$ 在某个高于一次的绝对矩上一致有界。有序紧区间中 $R,R'\to1$ 且 $L(R-R')\Rightarrow X_\rho-X'_\rho$。若温度趋向零磁化点，先将 $R,R'$ 限在固定有界区间。其内 $|L(R-R')|\le C$ 要求 $B$ 落在以 $b(R')^2$ 为中心、宽度 $O_C(b/L)$ 的窗口，按[窗口消失 (2)](shell.md#结论)概率趋零。截断外用一致可积性，得 (3)。

作为根的应用，固定 $0<a<c$、$\epsilon>0$。若 $\beta_L$ 趋向任一零磁化点，则
$$
 \boxed{\begin{aligned}
    \#\{z\in[aL,cL]:F_L(z)=0,\ z^d|F'_L(z)|\ge\epsilon\}&=o(L),\\
    \#\{z\in[aL,cL]:F'_L(z)=0,\ z^d|F''_L(z)|\ge\epsilon\}&=o(L).
 \end{aligned}}                                                     \tag{5}
$$
确实 $z^d F_L^{(k)}$ 由上式对 $k=1,2,3$ 一致有界，前两者在此区间还有一致 Lipschitz 界。每个被数的点都有固定小邻域让相应的导数同号且归一模至少 $\epsilon/2$，所以不同被数点可取互不相交的小邻域。应用 (3) 即得。在有序点相反，两行中各有 $(c-a)L/\pi+o(L)$ 个这样的点，$\epsilon>0$ 取充分小即可。用[相位与振幅 (2)](envelope.md#序号到边长尺度)，其零阶证明只需全偶宽度的模长分布与固定矩界，自变量从 $V m$ 改成 $V\sqrt b$ 只相差相对 $1+O(1/L)$。没有在 (5) 中预设根数本身至多 $O(L)$。

## 两份真实能量

记 $D=\partial_\beta$，$U$ 是全部最近邻键点积之和。对两份独立副本再按 $A_L$ 中的指数因子加权、归一，记期望为 $\mathbb E_\circ$。在每个有限盒精确有
$$
              D\log A_L
                   =\mathbb E_\circ(U+U')-2\mathbb E U .             \tag{6}
$$
若 $\alpha<\gamma$，$m_*(\alpha)>0$，$m_*(\gamma)=0$，则
$$
   \int_\alpha^\gamma
        [\mathbb E_\circ(U+U')-2\mathbb E U]\,d\beta
          \le -\frac\zeta2\log\frac L{1+K(\gamma)}+O_{\alpha,\gamma}(1)
                              \longrightarrow-\infty .              \tag{7}
$$
这次只比较有界正权下的两份能量，没有确定模长尺度的导数，也不需要在无序温度给磁化加正的下界。若对实际能量差有跨任意正紧温区的一致可积下界，即可排除重入。当前未证明此界。式 (1)、(3) 的统一收敛没有被用于逐温度微分。
