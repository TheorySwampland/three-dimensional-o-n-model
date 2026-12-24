# 冻结符号的切口相对熵与体内二点亏损

**研究推导，待复核。** 固定有限整数 $N\ge2$、$\beta>0$，在三维最近邻单位球面模型取零场任意 Gibbs 态 $\eta$。固定单位轴 $e$，写
$$
 X_i=e\cdot s_i=r_i\sigma_i,\qquad r_i=|X_i|,\qquad
 V_i=s_i-X_i e .
$$
各点 $r_i\in(0,1)$ 几乎必然成立。给定整格的 $V$，实际符号核 $K$ 是边强 $J_{ij}=\beta r_i r_j$ 的零场 Ising 态，允许混合。用 $P$ 表示同一幅度下的最大符号态，$M_i=P(\sigma_i)$、$m_i=K(\sigma_i)$。在删去有限点集 $W$ 的诱导图 $W^c$ 上，最大态磁化记为 $M^{\setminus W}_j$。除有限图逼近外不使用任何同号外界假设。

定义
$$
 \begin{aligned}
 \mathcal E_W(P,K)&=D(P_W\Vert K_W)+D(K_W\Vert P_W),\\
 B(W)&=\sum_{i\in W,\ j\notin W,\ i\sim j}
                  J_{ij} M_i M_j^{\setminus W},\\
 d_{ij}&=\eta\!\left[r_i r_j
             \big(P(\sigma_i\sigma_j)-K(\sigma_i\sigma_j)\big)\right]
                   \qquad(i\sim j).
 \end{aligned}
$$
这里 $D$ 为相对熵，$B(W)$ 逐环境读取，$d_{ij}$ 是非负实数。以 $W^-$ 表示所有邻点都在 $W$ 的内点。本页给出
$$
 \boxed{\qquad
 \sum_{i\in W^-}\left(\sum_{j\sim i}d_{ij}\right)^2
       \le C_{\beta,N}\,\eta(\mathcal E_W(P,K))
       \le 4C_{\beta,N}\,\eta(B(W)).
 \qquad}                                                            \tag{1}
$$
右侧外端只用**删去整个内区后**的零场磁化。左侧为全格冻结系统上的读数，允许两种相反符号的无穷簇共存。若 $m_*(\beta)=0$，对 $W=Q_L$，右侧是 $o(L^2)$，一致于所有态、立方体位置和统一选取的轴。

另有逐环境的必要条件
$$
 \boxed{\quad P\ne\check P\quad\Longrightarrow\quad
       \lim_{R\to\infty}\ \inf_{W\supset Q_R,\ W\text{ 有限}} B(W)=+\infty .\quad}       \tag{2}
$$
这里 $\check P$ 是负边界态。特别地，若能在某根轴的典型环境中找远切口使 $B(W)$ 有界，就消去了该轴的条件符号不唯一性。对 $N=2$、$m_*=0$，这已经足以给 $\eta=\pi$，由[条件符号与异号簇](../../../ising-to-o-n/work/embedding/association/split.md)及[零原子的质量](../../../ising-to-o-n/work/ising-ii/prism/atom.md)。一般 $N$ 下单轴符号唯一仅把态送入[一轴逼近的范围](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/interface.md)，还需要处理这一类态。与[两端场的交比](../../../ising-to-o-n/work/embedding/association/gate.md)不同，这里比较同一冻结环境中两份真边缘，直接付出内外磁化乘积，无需齐向磁化的速率。

## 外端只读删点图

先对任意局部有限图上的固定零场铁磁 Ising 规格证明
$$
 \mathcal E_W(P,K)\le
  2\sum_{i\in W,\ j\notin W,\ i\sim j} J_{ij}(M_i-m_i)M_j^{\setminus W}
      \le4 B(W).                                                       \tag{3}
$$
去掉接触 $W$ 的相互作用，将 $P,K$ 各自作这一有限重加权。此时 $W$ 内为独立公平符号，外部两核分别为删点图的最大态 $P_0$ 及一份 Gibbs 态 $K_0$。前者由有限正边界穷竭先改边后取极限即得。对任意有限支撑实场 $h$，再用上标 $h$ 记正指数倾斜。逐点有
$$
       0\le P_0^h(\sigma_j)-K_0^h(\sigma_j)\le2M_j^{\setminus W}.
$$
的确 $P_0^h$ 和 $\check P_0^h$ 是同一实场下的正负边界极限，夹住 $K_0^h$。在删点图任意大有限盒上用 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，两端正负外号的响应差至多为去掉共同场 $h$ 后的差。取极限即可。

把 $W$ 内部自旋临时换成实变量 $x\in[-1,1]^W$，只在向外的场中使用它们，记
$$
 h_j(x)=\sum_{i\in W}J_{ij}x_i\quad(j\notin W),\qquad
 F(x)=\log P_0(e^{h(x)\cdot\sigma})-\log K_0(e^{h(x)\cdot\sigma}).
$$
在符号表上，$F$ 与 $\log(dP_W/dK_W)$ 只差常数。于是
$$
       0\le\partial_i F\le2\sum_{j\notin W}J_{ij} M_j^{\setminus W}.
$$
用 $P\ge K$ 的随机序于 $F$ 以及上面线性上界的原函数减 $F$，即得 (3)，因为 $\mathcal E_W(P,K)=P(F)-K(F)$。

同一论证把 $K$ 取为 $\check P$。两份最大和最小态都是极端态，例如把最大态作任意 Gibbs 分解，各分量都被它支配，单点均值必须全相等，从而各分量相同。若二者不同则互奇，$D(P_{Q_R}\Vert\check P_{Q_R})$ 趋于无穷，可用柱事件逼近分离事件再作二值数据处理。相对熵随窗口扩大不减，(3) 给出 (2)。该断言不要求 $K$ 本身异于 $P$。

## 更换符号后检验单点更新

用 $\eta$ 抽 $V$，将实际符号换成 $P$，重建 $s$ 后的律记为 $\nu$。本证明不假设 $\nu$ 是球面 Gibbs 态。保留整格 $V$ 与 $W$ 内符号时，两律相对熵恰为 $\eta D(P_W\Vert K_W)$。只读 $W$ 内自旋，故有
$$
         D(\nu_W\Vert\eta_W)\le\eta D(P_W\Vert K_W).
$$

记
$$
 A_i=1-N X_i^2+\beta\sum_{j\sim i}
                   \big(X_i X_j-X_i^2 s_i\cdot s_j\big).
$$
它是 $X_i^2/2$ 对单点球面扩散生成元的像。给定所有邻点后，原 Gibbs 核对 $A_i$ 的均值为零，直接在球面上分部积分即可。取 $W^-$ 内任何一个奇偶子格 $I$，则对任意实系数 $t_i$，
$$
   \log\eta\exp\left(\sum_{i\in I}t_i A_i\right)
             \le C_{\beta,N}\sum_{i\in I} t_i^2.
$$
给定其余自旋后各位置独立、有界且均值为零。相对熵变分下界，逐点优化系数再把两色相加给出
$$
       \sum_{i\in W^-}|\nu(A_i)|^2\le C_{\beta,N}D(\nu_W\Vert\eta_W).
                                                                      \tag{4}
$$
由于 $\eta(A_i)=0$，保持 $V$、只改符号时
$$
 \nu(A_i)=\beta\sum_{j\sim i}
              \eta\big[(1-r_i^2)r_i r_j \Delta_{ij}\big],\qquad
 \Delta_{ij}=P(\sigma_i\sigma_j)-K(\sigma_i\sigma_j)\ge0 .
                                                                      \tag{5}
$$
非负性来自[两份不同场](../../../ising-to-o-n/work/embedding/association/sandwich.md)，先对任意确定外号施行有限图比较再对其混合。为得 (1) 只需以正常数代价去掉 $1-r_i^2$。

## 单星参数的有限指数和

在原自旋律中删去 $i$ 的六条边。此时 $i$ 的自旋独立于外部，给定 $V$ 后的删边符号核 $K_0$ 不读 $V_i$。删边最大核 $P_0$ 也不读 $V_i$。在加回边时令 $r_i=t$，记
$$
 H=\beta\sigma_i\sum_{l\sim i}r_l\sigma_l,\qquad
 Z_s(t)=s(e^{t H})\quad(s=P_0,K_0).
$$
对几乎每份删边后的外部 $V$，改回时的两个核由上述倾斜给出。各核的归一化因子在 $[e^{-6\beta},e^{6\beta}]$ 内。函数
$$
 g(t)= Z_{P_0}(t)Z_{K_0}(t)\Delta_{ij}(t)
$$
是非负指数幂级数，即其 Taylor 系数非负。具体地，取两份独立符号分别按 $P_0,K_0$ 抽样，令 $a=(\sigma^++\sigma)/2,b=(\sigma^+-\sigma)/2$。$g$ 是
$$
 2(a_i b_j+b_i a_j)
   \prod_{l\sim i}\exp\big(2\beta t r_l(a_i a_l+b_i b_l)\big)
$$
的期望，所有 $a,b$ 单项式期望非负。对 $P_0$ 用全正外号，$K_0$ 用实际外号，先在有限图看两份符号的和差，外场分别非负。再取极限即得。

此处还需要 $g(1)\le C_\beta g(1/2)$，常数与全部外部数据无关。给 $i$ 处的和差分量先积分。若取 $a_i b_j$ 项，仅能用 $a_i a_l$ 项，且边重数总和为奇。按各边重数奇偶分类，外部期望因子的 $a_l$ 幂次自正偶数或正奇数起分别相同，零次与正偶次保留为不同类。故 $g$ 是非负线性组合，每一项是六个因子的积，各因子为
$$
    1,\qquad \sinh(2\beta r_l t),\qquad \cosh(2\beta r_l t)-1 .
$$
$b_i a_j$ 项同理。每个因子在 $t=1$ 与 $t=1/2$ 的比有固定上界，恒零因子可略去。于是对全部 $t\in[1/2,3/4]$，$\Delta_{ij}(t)$ 至少是原来任一取值时的固定正倍数。原 $\eta$ 下给定外部 $V$ 后，$r_i\in[1/2,3/4]$ 的条件概率也有只依赖 $\beta,N$ 的正下界，因为加回星形作用只付固定常数。结合 (5) 即得 $\nu(A_i)\ge c_{\beta,N}\sum_{j\sim i}d_{ij}$。代入 (4)、(3) 得到 (1)。

## 零磁化下的统一上界

因删点只降低零场最大磁化，
$$
       B(W)\le\frac\beta2\sum_{i\in W,\ j\notin W,\ i\sim j}
                                    (M_i^2+M_j^2).
$$
取 $W=Q_L$。固定 $l$，$M_i$ 可由 $i+Q_l$ 内用原振幅、外邻振幅和符号都取一的有限图磁化 $M_i^{(l)}$ 上界。后者为有界连续局部函数。沿每张面在任意 Gibbs 态中作平移平均，极限为 $\pi$，由[两独立周期唯一性](../../../ising-to-o-n/work/os/vector/surface.md)及紧性可知收敛一致于态和位置。轴可整体旋转到同一方向。因此
$$
      \limsup_{L\to\infty}\sup_{\eta,e} L^{-2}\eta(B(Q_L))
                         \le C_\beta\pi[(M_0^{(l)})^2].
$$
参考态中符号模型[几乎处处唯一](../../../ising-to-o-n/work/ising-ii/quartet.md#一维块也可只取绝对值)，故送 $l\to\infty$ 得零。这里 $M_i^{(l)}$ 的外邻振幅若先按真实值再换成一，后者对应又一组合法外场。其每个局部聚点仍为同一整格规格的 Gibbs 态，故也收敛到唯一核。

于是对 $m_*=0$，各邻边的 $d_{ij}$ 超过给定正阈值的点数一致为 $o(L^2)$。这项计数针对非局部冻结二点亏损。它仍允许指定位置有严格正亏损，(2) 与 $o(L^2)$ 也相容。尚未据此证明所有冻结环境中的唯一性。
