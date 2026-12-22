# 零场下从一个典型切口首次走出小盒所需的时间

**研究推导，待复核。** 采用[内点两臂](pivot.md)的牛顿平台、W、$N\ge3$ 和 $1<\rho<3/2$。取同一[磁链子列](../tensor/apply.md#结论)。记 $f,g$ 为固定非负光滑紧支普通端窗，$V$ 为固定有界闭盒。时间仍用原来的 $m_R$，距离取最大范数。对二进 $\ell\le1$，以定标空间边长 $\ell$ 的分格读切点 $I_s$ 所在胞 $C$，其心为 $a_C$。从 $s$ 向前后两侧分别走，令 $\tau^\pm_\ell$ 为各自首次到达
$$
                     |I-a_C|_\infty>2\ell
$$
所用的相对定标时间。若一臂未出盒就结束，按失败处理，约定其相应 $\tau$ 为零。记
$$
      E_\ell(\delta)=\{\min(\tau^+_\ell,\tau^-_\ell)\ge\delta\ell^2\}.
$$
下文 $I_s\in V$ 为默认限制，桥和切口用[切口测度](pivot.md)。结论是对任意 $\epsilon>0$，可取 $\delta>0$、整数 $J\ge1$ 和 $0<\eta,\ell_*<1$，使对任意固定的二进长度
$$
           \ell_1\le\ell_*,\qquad
           \ell_{j+1}\le\eta\ell_j\quad(1\le j<J)
$$
有
$$
     \boxed{\qquad
         \limsup_R\ \mathfrak Q^0_{fg}
              \left\{I_s\in V,\ \bigcap_{j=1}^J E_{\ell_j}(\delta)^c
                  \right\}\le\epsilon .
                \qquad}                                             \tag{1}
$$
这些长度在格距极限以前选好。没有对每个固定零场尺度的成功率单独作下界。

## 换尺度不使同窗大场的轨迹界变坏

取非负光滑窗 $\chi$，$G(\chi,\chi)=1$，在 $|w|_\infty\le 7$ 上有严格正下界。以 $a$ 为心写 $\chi_\ell(y)=\ell^{-5/2}\chi((y-a)/\ell)$。对两端均为 $\chi_\ell$、场为 $t X(\chi_\ell)$ 的普通桥，令 $\omega_{\ell,R}(\delta)$ 为在时间差至多 $\delta\ell^2$ 时的最大位置差除以 $\ell$。取格点停留位置，或按每次停留线性走完紧接着的一步。所需的是对任意 $b>0$，
$$
     \lim_{\delta\downarrow0}\limsup_{t\to\infty}
       \sup_{\ell,a}\limsup_R
           \mu^{t\chi_\ell}_{\chi_\ell\chi_\ell}
                      \{\omega_{\ell,R}(\delta)>b\}=0 .             \tag{2}
$$
上确界取固定二进 $0<\ell\le1$ 和固定中心。这里强调小尺度位于格距极限以外。说明[同窗轨迹界](../steep/path.md)在这个次序的使用。

对每个 $\ell$，令 $S=\ell R$。由牛顿平台及[二荷夹逼](../tensor/close.md#结论)，
$$
   g_S/g_R\longrightarrow1/\ell,\qquad
   b_S/b_R\longrightarrow\beta_\ell=\sqrt{K(\ell e_1)},\qquad
                    0<c_0\le\ell\beta_\ell\le C_0<\infty .
$$
这里用 $2\alpha^2 G^2\le K\le4\alpha^2G^2$；可先对所有二进长度作共同抽取。选 $\rho<\rho'<3/2$。在 $S$ 上的二荷向内界可统一用 $\rho'$。事实上对 $d\le S$，由原始条件
$$
    (d/S)^{\rho'} b_d/b_S
                 \lesssim (d/S)^{\rho'-\rho}\ell^{1-\rho}.
$$
所以 $d/S\le\ell^{(\rho-1)/(\rho'-\rho)}$ 时已够。对其余尺度，固定 $\ell$ 后只有有限个二进比例要处理；各自先用上面的 $K$ 夹逼，非二进处按轴值单调补齐。故每个固定 $\ell$ 有相同的纪录常数，起点可依赖 $\ell$。平移到最近格点，磁窗采样的偏差对固定 $\ell$ 沿格距趋零，由普通磁矩及实指数界控制。$S$ 单位的窗即 $\chi$，而 $m_S/(\ell^2m_R)\to\ell\beta_\ell$。相应磁链系数是 $\alpha/(\ell\beta_\ell)$，这由一枚时间标记的换单位直接给出。

为免把逐尺度的结论误作一致收敛，列出 (2) 所需输入的一致性。使用 $S$ 单位，以下各项都可把 $\limsup_R$ 换成 $\sup_{\ell,a}\limsup_R$，在取参考核时仍保留当次的磁链系数。

* [张量固定矩](../polar/uniform.md#平滑张量的矩)只用上述共同纪录常数。每组固定窗、固定 $t$ 的磁链和[带余图的乘积式](../polar/moment.md#极限的乘积)在每一固定尺度的误差均为零。其纵向指数消去以后，纯横向矩的界不依赖 $t$。由该页的正展开，真实时间及余图的每个固定次矩也有统一界。
* [同窗经验误差](../polar/moment.md#经验时间矩)在此上极限下原样递推。重复编号付统一的 $O(1/k)$，其余项用上述矩界插值。对[横向矩阵](../polar/matrix.md#纯横向矩阵)同理，$k$ 条路的边缘投影只用 $G(\chi,\chi)=1$ 和纵向磁矩。故固定次数的时间矩及[一枚切口前后的读数](../polar/jordan.md#两臂的联合公式)在场强送大时有同一结论。在反证列上可令 $\ell\beta_\ell$ 收敛到正的有限常数；参考核的行和、矩唯一性及前后两段的互奇性全都适用于此常数。
* [全程硬命中上界](../polar/range.md#固定纵场下的预测)在每个 $\ell,t$ 的格距极限只看牛顿核，不需有限格点收敛速度。下界和可见轨迹用上一项固定测试和同一外逃界。[分段硬势](../steep/split.md#在最后一段借纵色)中的线性预测平方由统一的二荷二阶矩乘 $t^{-2}$ 上控，另一个因子由上面的横向矩上控。其后取固定测试、再取对角列的[分段命中](../steep/split.md#切口以前的实走集合)及[连续轨迹](../steep/path.md#时间和空间的联合闭集)只需这些输入，参考布朗速度允许上述固定极限常数。若 (2) 失败，按该证明的可数测试在每个已选 $\ell,t$ 以后取格距，便会得到同一个连续轨迹矛盾。

因 $m_S/(\ell^2m_R)$ 的极限有统一正下界，换回原时间即得 (2)。上述箭头不是把 $t$ 与格距同时取极限的断言。

## 每级使用相应的一个正场

切点在 $C$ 时给场 $H_C=t\chi_\ell$，取 $a=a_C$。对任意固定 $\epsilon'>0$，可先取 $\delta>0$，再取充分大固定 $t$，使
$$
    \sup_{\ell\le\ell_*}\limsup_R
       \sum_{C:\, C\cap V\ne\varnothing}
        \mathfrak Q^{H_C}_{fg}
                 \left\{I_s\in C\cap V,\ E_\ell(\delta)^c\right\}
                                      \le \epsilon'                 \tag{3}
$$
对充分小的 $\ell_*$ 成立。说明与 $\ell$ 有关的各项。

在每个胞先从 $f,g$ 删去距 $a_C$ 至多 $16\ell$ 的欧氏球内部分，可用半径 $20\ell$ 的光滑截断。格距极限中丢掉的全部切口质量每胞至多 $C\ell^5$。确实在胞内这部分的牛顿势至多 $C\ell^2$，另一势有界，用[一枚切口的质量](pivot.md)即可。所有胞合计 $O(\ell^2)$，与固定 $t$ 无关。

在余下两端对半径 $[4\ell,6\ell]$ 的球壳用[显式调和换窗](local.md#以光滑球壳代替远端)。其牛顿势在半径 $4\ell$ 内不变，包含要读的最大范数半径 $2\ell$ 的盒及其邻域。由[两臂前缀 (1)](pivot.md#允许的观察)可换两端。两根新端各自受 $C\sqrt\ell\,\chi_\ell$ 控制，常数一致。事实上球面 Poisson 密度在这里由球面的均匀密度乘固定倍数上控，球壳的总质量至多 $C\ell\int f(y)|y-a_C|^{-1}dy=O(\ell)$，$g$ 同理。替换后两端都在盒外，所以若有一臂所需时间不超过 $\delta\ell^2$，必有 $\omega_{\ell,R}(\delta)>1$。这是前缀可见的事件，对更换端窗以前的远端同样必到停止步。

于是每胞代价至多
$$
        C\ell^3\int
            \frac{L(C)}{\ell^2}\mathbf1_{\{\omega_{\ell,R}(\delta)>1\}}
                     d\mu^{t\chi_\ell}_{\chi_\ell\chi_\ell}
$$
加格距消失项，$L(C)$ 为全程在该胞的原定标时间。上述统一矩界给 $L(C)/\ell^2$ 的二阶界，也可直接用[交替两色切口](../tensor/palette.md#更多交替颜色)在无场及横向正矩上界在有场取得。用 Cauchy、(2) 和胞数 $O_V(\ell^{-3})$ 就得 (3)。

## 在同一份失败事件上混合

令 $B_R$ 为 (1) 的全部失败事件。每个单场中它都蕴含相应级的失败。先在 (3) 取 $\epsilon'<\epsilon/2$，固定 $\delta,t,\ell_*$。再取足够大的 $J$ 及足够小的 $\eta$，使[切点混合 (3)](pivot.md#对切口位置自适应的混合)用于 $\phi=\mathbf1_V$ 时误差小于 $\epsilon/2$。即得 (1)。各级场强使用同一个固定 $t$，没有按最小尺度再增加它。

同样论证将 (1) 的事件换为少于 $\zeta J$ 级成功也可。把单场和中对应成功的项另外留下，其零场表示为 $\sum_j L_j\mathbf1_{E_{\ell_j}}/J$ 乘总事件指示。Cauchy 及[二阶密度界](pivot.md#对切口位置自适应的混合)的单场情形使代价至多 $q(\mathbf1_V)\sqrt{\zeta e^{t^2}}$ 加格距消失项。先把其余费用取小，再取充分小的固定 $\zeta>0$ 即可。
