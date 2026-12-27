# 自由柱一次实场质量下界反推临界柱曲率

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取[标准柱](../../../ising-to-o-n/work/lee/spectrum.md)的横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，写 $\mathcal T_R$ 为两硬端相对角的零角曲率。时间无限，给同一自由截面柱逐站加 $hX$ 的实场，写 $m_R(h)$ 为原格横向质量，$d_R(h)=R m_R(h)$。用全格零场盒和单位
$$
         v_R^2=X_{\beta_\chi}(R)/R^3,\qquad H_R=(R^3v_R)^{-1}.
$$
本页不假设磁极限或任何柱界。

## 一次门槛

存在固定 $C_*,D_*<\infty$ 和 $\eta_*>0$。若 $R$ 为曲率纪录，即 $\mathcal T_R=\max_{1\le r\le R}\mathcal T_r=T$，且 $R,T$ 充分大，则
$$
 \boxed{\begin{aligned}
      d_R(H H_R)&\le C_*(1+H^2/T) \qquad(H\ge0),\\
      -\log(1-c_k),\quad-\log(1-b_k)&\le C_*(1+k/T)
                                          \qquad(k=0,1,\ldots).
 \end{aligned}}                                                     \tag{1}
$$
第二行用时间周期 $n=R$ 的**全柱总磁和**，$b_k,c_k$ 见[零场矩比](sieve.md)。$c_k$ 只用同一自由横截面的零场 $R,2R$ 两种时间周期的配分和普通第一分量磁化矩。$n/R$ 在任意固定正紧段时也成立，可改常数。

因此下列任一条件即推出 $\sup_R\mathcal T_R<\infty$。

* 存在单个固定有限 $H$，使 $\liminf_R d_R(H H_R)>D_*$。
* 存在单个固定整数 $k$，使 $\liminf_R c_k>1-\eta_*$。也可用 $b_k$。这里不需要 $v_R$ 或预先知道周期图与全格的磁单位是否相当。

两项实际只需沿**大纪录半径**成立，允许各自改为 $H^2\le T$ 或 $k\le T$ 而随纪录改变。取 $D_*>2C_*$ 及 $0<\eta_*<e^{-2C_*}$ 即可。若 $T$ 有界则无须检验。若做不到大纪录上的一致结论，仅在任意一条子列上通过一次门槛，不能据此推出全尺度柱界。

## 化学势保持在原来的截面上

固定有限连通自由横截面 $B$。记 $\lambda_h$ 为正场转移首值，
$$
    P(h)=\log(\lambda_h/\lambda_0),\qquad M(h)=P'(h),\qquad m=m_B(h).
$$
这里 $M(h)$ 是一整层的磁化，未除横面积。$E_q(B)$ 为零场荷 $q$ 的格步能量。对所有 $h>0$，$q\ge1$，
$$
 \boxed{\qquad \frac m2\,q-E_q(B)\le\frac16 h M(h) .\qquad}          \tag{2}
$$
这是[正场屏蔽 (1)、(4)](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)给同一有限截面的版本。以下写出极限次序，因为 (1) 不能把左边的柱质量换成全格质量。

在长 $N$ 的自由时间柱逐层给场端纯虚相位 $\psi_{t,x}=\mu t$。由普通边和场边上的流守恒，相当于每条正时间键相同实净流偏移，整体选号不影响压强。由所引有限图式，对数增压除以 $N$ 至多为
$$
       \frac{h^2}{2N}\sum_{t,u=1}^N\sum_{x,y\in B}
             K_h^{(N)}((t,x),(u,y))(\cosh(\mu(t-u))-1),
$$
$K_h$ 是横色二点。固定 $B,h$，$N\to\infty$ 时左边趋于
$$
       D(\mu,h)=
       \log\frac{\|e^{h S_1/2} e^{\mu Q} K_0 e^{h S_1/2}\|}
                      {\lambda_h} .
$$
$K_0$ 此处为零场单步转移，$S_1$ 为一层的 $X$ 和，$Q$ 为层旋转荷。见[实偏移传递](../../../ising-to-o-n/work/large-charge/visible.md)，傅里叶基中正场使矩阵元严格正，自由端向量对首态有非零投影。不能在有限自由时间柱先把 $h$ 撤为零。先送 $N$ 后，对 $h>0$ 的增压用[增场单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，再在固定截面令场下降至零。转移按算子范数连续，故
$$
         D(\mu,h)\ge D(\mu,0)=\sup_{j\in\mathbb Z}
                                      (\mu j-E_j(B)).
$$

右侧可在 $|\mu|<m$ 送极限。事实上每个有限柱中两标之间的传播在反射奇部，首值归一后的传递给 $C_{B,h} e^{-m|t-u|}$，自由端归一分母由正首态重叠从下控制。固定层距以后取时间位置平均即得无限柱。设
$$
         C_h(l)=\sum_{x,y\in B}K_h((0,x),(l,y))
               =\int_{[0,e^{-m}]} r^{|l|}\,d\nu_h(r).
$$
[奇谱识别](../thermal/gate.md#横向二点确实控制整个反号奇谱)及正转移给这一支持。Ward 和为 $h\sum_l C_h(l)=M(h)$，可由同一截断传递。若 $|\mu|\le m/2$，对任一这样的 $r$，
$$
        \frac{\sum_l r^{|l|}\cosh(\mu l)}{\sum_l r^{|l|}}
         =\frac{(1-r)^2}{1-2r\cosh\mu+r^2}\le\frac43 .
$$
所以 $D(\mu,h)\le h M(h)/6$，取 $\mu=m/2$ 得 (2)。

## 只用质量控制有限柱的正场增压

回到 $B_R$。若 $R m_R(h)\ge1$，则
$$
                     h M(h)\le C h^2 |B_R| X_{\beta_\chi}(R).      \tag{3}
$$
确实 $C_h(l)$ 的谱使全轴和至多为 $|l|\le R$ 部分的常数倍。窗口内先撤场使横色核只增，再增边至全格零场自由态。每个起点的窗口和至多 $C X_{\beta_\chi}(8R)\le C'X_{\beta_\chi}(R)$，用[固定倍率盒和比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)。乘上 $h^2$ 即得 (3)。这里没有给带场横色核使用增边单调性。

按[大纪录的荷谱 (5)–(6)](../../../ising-to-o-n/work/lee/spectrum.md#较短柱体与纪录半径)，存在整数 $T/2\le q\le2T$ 满足 $R E_q(B_R)\le C q$。代入 (2) 得
$$
                   d_R(h)\le C_1+C_2 R h M(h)/T.                    \tag{4}
$$
在 $h=H H_R$ 时若 $d_R(h)\ge1$ 则可用 (3)，$R h M(h)\le C H^2$。若小于一结论直接成立。零场可按单调性取极限或用 $E_1\le E_q/q$。这就给出 (1) 首行。

## 用矩阶代替全部磁单位

令 $S$ 为长 $n=R$ 周期柱的总 $X$ 和，取 $k\ge1$，按[磁矩与正倾斜](sieve.md#把高矩变为一次正倾斜)取 $h_k E^{(n)}_{h_k} S=2k$。用 $B_n(0)=\operatorname{Tr}(K_0/\lambda_0)^n$ 表零场归一热迹。即使 $\sigma^2=E^{(n)}_0 S^2$ 未知，也有
$$
   n h_k M(h_k)\ \le\ 2nP(h_k)
          \ \le\ 4k+2\log B_n(0).                                   \tag{5}
$$
左步用 $M(t)/t$ 不增，由[单点谱表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)在固定截面传到无限时间。右步用 $Z_n(h_k)\ge\lambda_{h_k}^n$ 及
$\log(Z_n(h_k)/Z_n(0))\le h_k E^{(n)}_{h_k} S$。所以不需要从周期图到无限时间的磁化逐点比较。

若 $b_k\ge1/2$，则 $\log B_n(0)\le C(1+k)$。由 Cauchy，
$$
 b_k^2\le b_0\frac{E_0 S^{4k}}{(E_0 S^{2k})^2}\le b_0\,4^k .
$$
末步由[实根系数对数凹](sieve.md#不用反射缝的磁矩)，$j!E_0 S^{2j}/(2j)!$ 对数凹，从而矩比至多为
$\binom{4k}{2k}/\binom{2k}{k}\le 4^k$，最后用 Vandermonde 求和。再用[双盖迹界 (3)](canopy.md#任意有限截面的时间谱)即得。结合 (4)–(5)，此时 $d_R(h_k)\le C(1+k/T)$。

现在只用**同一**时间长度，(7) 号[谱界](canopy.md#任意有限截面的时间谱)给出
$$
     1-R_n(h_k)\ge1-(1+e^{-d_R(h_k)})^{-1/2}
                            \ge c e^{-C k/T}.
$$
按[倾斜证明 (2)](sieve.md#把高矩变为一次正倾斜)回到 $b_k$，
$$
                   c e^{-C k/T}\le C'(1-b_k)^{1/5}+C'e^{-c'k}.
$$
$T$ 充分大且 $k$ 超过固定下限时可吸收末项，得到 $-\log(1-b_k)\le C(1+k/T)$。若 $b_k<1/2$ 则此结论已经成立。

对固定多个小阶，取已覆盖的一枚固定大阶 $k_0$。因为 $(E[\mathbf1_{\mathcal E^c} S^{2k_0}])^2\le E[\mathbf1_{\mathcal E^c} S^{2j}] E S^{4k_0-2j}$，按 Wick 和 Jensen 用各自方差归一，$1-b_{k_0}\ge c$ 就给 $1-b_j\ge c'$ 对所有 $0\le j\le k_0$ 成立，此步不需全格输入。最后[双盖系数 (3)](sieve.md#不用反射缝的磁矩)给某个 $k/2\le j\le k$ 有 $1-b_j\le2(1-c_k)$，完成 (1)。

因此若在所有充分大 $R$ 的同一自由柱上可以使[零场矩检验 (5)](sieve.md#单侧尺度)的内下极限趋于一，则自动得到标准柱界。再给出非零全格距磁极限时，可由[体窗的方差下界](pane.md#自由侧壁和场强)和[固定剂量的谱底检验](../thermal/gate.md)取得每个固定荷的真实柱谱底。这里前一项取所有大 $R$，不像已知柱界时允许仅用一条子列。

## 只用一层的纪录检验

(1) 的第二行也对**单个时间层的全横面磁和**成立，甚至可用同一层上任意固定非负权 $S=\sum_{x\in B_R}f_x X(0,x)$。权可以随 $R$ 改变，只要求 $S$ 非零。这里同样不假设全格磁收敛或柱界。双盖的总和在时间 $0,n$ 各读一次同一张表，没有别处的场。

确实改用隔 $n$ 步才加一次场的无限柱，以这一整段为传递单位，
$$
              \widehat K_h=e^{hS/2}K_0^{\,n}e^{hS/2}.
$$
在两端合并时恰好是一份完整的层场。记首值为 $\widehat\lambda_h$，第一谱隙为 $\widehat m(h)$。这份正传递的首值单重且首态为偶，时间长度为一个传递步的实际迹可用 (3)、(7) 号[双盖比较](canopy.md#任意有限截面的时间谱)，因为 $\operatorname{Tr}\widehat K_h$ 和 $\operatorname{Tr}\widehat K_h^2$ 正是原格 $n,2n$ 两种时间长度的配分。无需将 $\widehat K_h$ 认成一层最近邻角作用。

用 (2) 的证明，把纯虚相位在第 $t$ 个加场层取 $\mu t$。两加场层之间的中间层无场，可以把总偏移放在其中任一张时间切口。层和改为 $\sum_x f_x Y_x$，它反射奇，谱支撑在 $[0,e^{-\widehat m}]$ 已足够。因 $f$ 非零，实场增压在固定截面仍为带偏移长段传递的首值对数差。具体地，$K_0^n$ 的每个荷块逐项严格正，$e^{hS/2}$ 允许在一处改变任意整数荷，因而整个带场传递的傅里叶矩阵逐项严格正。由 (2) 同样得到
$$
      \frac{\widehat m(h)}2\,q-n E_q(B_R)
              \le \tfrac16 h\,\partial_h\log\widehat\lambda_h .
$$
取 $h_k E^{(n)}_{h_k} S=2k$，(5) 右侧不变，左侧换成 $h_k\,\partial_h\log\widehat\lambda_{h_k}$。重复同一证明，(1) 第二行随即成立。这说明[一张真格面](pane.md)的矩判据在**所有大尺度**使用时，本身会给出所需柱界。

## 全柱检验不必先给磁极限

回到 $n=R$ 的周期及全柱总和。仍在 $\beta_\chi$，只有本页所给原格设定。下列三项等价。
$$
 \begin{split}
  &\sup_{H>0}\liminf_{R\to\infty} d_R(H H_R)=\infty,\\
  &\limsup_{k\to\infty}\liminf_{R\to\infty} b_k=1,\\
  &\limsup_{k\to\infty}\liminf_{R\to\infty} c_k=1 .
 \end{split}                                                        \tag{6}
$$
末两行的外上极限可以换成极限。实际在已经假设柱界时，三行的内下极限可以一并换成任何给定子列上的下极限，或一并换成上极限。

确实每一行先用 (1) 得到柱界。于是较短时间的零场迹有界，只需证 $E_0(H_R S)^2\asymp1$，然后用[单侧尺度的等价性](sieve.md#单侧尺度)。为证上界，按固定比例分成有限多个时间段，分别将时间圈在远处切开。由[与删边图的边缘比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)，每段角表密度至多为相应自由柱的常数倍，分隔面曲率只须分成固定多个标准柱小片。自由柱的零场二点可直接增边到全格。按每一行求和得上界。

为证下界，选任一离自由侧壁至少 $R$ 的起点 $x$，取它的半径 $\lfloor R/4\rfloor$ 的自由小立方。对 $|y-x|_\infty\le l=\lfloor\delta R\rfloor$，$0<\delta<1/16$，有
$$
               E_0^{(R)} X_x X_y\ge \tfrac12 G_\infty(x-y)-C v_R^2.
$$
其中 $G_\infty$ 为全格点积。先在全格给小立方外沿正钉，内点间同色二点只升。钉后的两腿若直接互配，质量至多为自由小立方的二点，而分别接到场时由两处全正磁化乘积上控，见[正场实际配偶](../../../ising-to-o-n/work/xy-cft/erasure/positive.md#任意强场的分拆)。每处磁化由[单臂 (1)](../../../ising-to-o-n/work/continuity/arm.md#结论)及两尺度幂界至多为 $C v_R$。再把自由小立方增边到周期图。求和后由[两尺度盒和 (1)](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)，右侧至少为
$$
                c\delta^2 X_{\beta_\chi}(R)-C\delta^3 X_{\beta_\chi}(R).
$$
选固定充分小的 $\delta$，再对 $cR^3$ 枚内侧起点求和便得下界。这一论证允许盒和主要来自短距，并未使用 $G_\infty(R e_1)\asymp v_R^2$。
