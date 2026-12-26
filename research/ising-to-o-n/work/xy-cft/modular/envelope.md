# 原格近光切分的两个标准实空间

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距弱极限 W](../normalization.md)，无需压强条件。对[近光推进](graze.md)中的真实切分，同时保留强实现和弱投影两种方向。让格距和推进分别作固定倍数的变化，所得两族实空间在磁 Hilbert 空间上有精确的半侧模包含。由此得到一个对全部有界剖面的谱序比较。两族是否相同、是否给出真实磁截锥，均未证明。

## 两个极限

沿用 $u=x+t,\ v=x-t$，$W_a=\{u>0,v>a\}$。注意[截锥的共同谱坐标](../coboundary/order.md)采用相反的 $v$。以 $T(a)=e^{-iaP}$ 表增加 $v$ 的零平移，$P\ge0$，以 $Y(b)$ 表 $y$ 平移，$D_\lambda$ 表时空伸缩，$V_t$ 表沿 $x$ 的推进。于是
$$
       V_t:(u,v,y)\mapsto(e^t u,e^{-t}v,y),\quad
       G_N=D_{1/N}V_{\log N}:(u,v,y)\mapsto(u,N^{-2}v,N^{-1}y).
$$
取任意有界实函数 $h$ 定义平面切分
$$
 C_N(h,L)=\{(x,y):N^{-2} h(Ny)<x<L,\ |y|<L\},\qquad L>0 .
$$

允许如下全部试验。先取任一实数列 $N_j\uparrow\infty$ 及其自由超滤。对每个 $j$ 再指定一列趋于零的格距和一份自由超滤，允许格胞原点在格距内任意放置。先取每个固定 $N_j$ 的格距超积，用原来的平面 Hilbert 空间和[磁强嵌入](../action/compact.md#与磁词及模形式的衔接)，再沿 $j$ 作超积。所有实空间在整个超积内取，代入磁向量 $\eta$ 时先用 $G_{N_j}\eta$。记所得从真磁空间 $\mathcal H$ 到两层超积的等距为 $J$。

写 $E_{\gamma,h}$ 为这份试验 $\gamma$ 中 $C_{N_j}(h,L)$ 的实切分空间两层超积对整数 $L$ 取递增并的实闭包。定义
$$
 \begin{aligned}
    E_h^-&=\bigcap_\gamma \{ \eta\in\mathcal H:J\eta\in E_{\gamma,h}\},\\
    E_h^+&=\overline{\operatorname{span}_{\mathbb R}
                          \bigcup_\gamma J^* E_{\gamma,h}} .
 \end{aligned}                                                       \tag{1}
$$
若 $m\le h\le M$，则
$$
                    E(W_M)\subset E_h^-\subset E_h^+\subset E(W_m).   \tag{2}
$$
事实上每个紧含于 $W_M$ 的磁测试，在 $G_N$ 后有 $x-|t|>M/N^2$ 对充分大 $N$ 成立，因 $u$ 有正下界且 $v>M$。其余三边取固定充分大 $L$ 即可用[方窗单位速度](../action/unit.md)。外侧同理在 $u<0,\ v<m$ 对全部 $L$ 可用。由自伴向量的辛正交和[磁楔实对偶](../action/pair.md)得最后的包含。(2) 也说明两个闭实空间均标准。常函数时两者均为精确的平移楔。

## 换算单位

以下 $E_h$ 表 (1) 中固定同一符号。原格包含使 $h\le k$ 蕴含 $E_k\subset E_h$，并有
$$
 \begin{aligned}
      E_{h+a}&=T(a)E_h,& E_{h(\cdot-b)}&=Y(b)E_h,\\
      E_{c h}&=V_{-\log c}E_h,&
      E_{\lambda^2 h(\cdot/\lambda)}&=G_\lambda^{-1}E_h
                      \qquad(c,\lambda>0).                           \tag{3}
 \end{aligned}
$$
第一行将格点在物理平面分别平移 $a/N^2,b/N$。可换格胞原点来使比较在每个格距都是精确的格点位移，不必假设 $h$ 连续。撤去推进，第一次平移在 $u$ 上只多 $a/N^2$，在磁空间强趋恒等。固定的外框可略增大，反向亦然，因为最后取外框递增并。

第二行第一式同时把 $N$ 改为 $cN$，格距改为原来的 $1/c$。将新单位中的位置放大 $c$ 倍，$C_{cN}(ch,L)$ 的下边恰成 $C_N(h,cL)$ 的下边。按 W 的伸缩律，同一物理磁向量在放大前后的代表由 $D_c$ 识别。这可在正欧氏时间互异的磁点词上用两单位的 Gram 极限及[标量单位的正则变动](../normalization.md)直接验证，再作有界范数逼近。于是代入磁向量的酉满足
$$
                          D_cG_{cN}=G_N V_{\log c}.
$$
这给出所说方向的推进。最后一式用 $C_{N/\lambda}(h,L)=C_N(\lambda^2 h(\cdot/\lambda),L)$ 及 $G_{N/\lambda}=G_NG_\lambda^{-1}$。上述换算都在试验族内双向可做。没有对预先指定的单个超滤假设格距伸缩不变性。

## 一个横向算子

记 $V_t^h$ 为 $E_h$ 的 $\delta^{-it/(2\pi)}$，$V_t^0=V_t$。除去复真空线，有共同谱坐标
$$
 \mathcal H\ominus\mathbb C\Omega =
       L^2(\mathbb R_+,dp/p)\otimes\mathcal K,\quad
 (P f)(p)=p f(p),\qquad (V_t f)(p)=f(e^{-t}p).
$$
确实 $P$ 在该空间无零点谱，因联合正锥与 $P=0$ 的交为一条光线，真空外的质量可由空间旋转和可分性排除；零动量零能量只有真空。对 $\log P$ 与 $V_t$ 用带重数的 Weyl 关系表示定理即得坐标。复真空线本身由两楔夹逼约化各张实图。

对每一族分别有唯一有界自伴算子 $A_h$ 在 $\mathcal K$ 上，使
$$
       E_h=e^{-ip A_h}E(W_0),\qquad
       V_t^h=e^{-i(1-e^{-t})p A_h}V_t .                               \tag{4}
$$
第一式右侧在真空线上取恒等。对 $h\ge0$，(3) 说明 $V_t E_h\subset E_h$ 于 $t\le0$。用[半侧模包含的同一方向](../coboundary/order.md#半侧模平移)，得 (4) 中 $p A_h$ 暂换成正自伴 $Q_h$，且 $V_t Q_h V_{-t}=e^{-t} Q_h$。由于 $T(a)$ 对 $a\ge0$ 将 $E_h$ 送入自身，两份模群对这组平移有相同的 Borchers 作用，故 $Q_h$ 与 $P$ 强对易。分解到 $P$ 的纤维，再用齐次性，$Q_h=p A_h$，其中 $A_h$ 为与 $p$ 无关的正自伴算子。可先在 $Q_h/P$ 的有界预解式上用对数坐标的平移不变性。对一般 $h$ 先加正的大常数，再由 (3) 平移回来。唯一性用第二式在零附近的一参数群。下节的谱序将同时给出有界性。

## 谱序

在 $h\le k$ 时有
$$
 \boxed{\qquad
       \mathbf1_{(-\infty,r]}(A_k)\le
              \mathbf1_{(-\infty,r]}(A_h)\qquad(r\in\mathbb R).
       \qquad}                                                       \tag{5}
$$
同一 $h$ 也有 $A_h^+\le A_h^-$ 的谱序，因为 $E_h^-\subset E_h^+$。给出细节，定义
$$
        \widetilde f(s)=\frac1{\sqrt{2\pi}}\int_{p>0}
                                  e^{isp}p^{-1/2} f(p)\,dp .
$$
按[楔形的 Hardy 公式](../coboundary/hardy.md#楔形的半轴-fourier-变换)，(4) 给出
$$
     \langle f,R_{E_h}(1)f\rangle=
        \int_{\mathbb R}\langle\widetilde f(s),
                     \mathbf1_{(-\infty,s]}(A_h)\widetilde f(s)\rangle ds.
$$
只须对 $A_h$ 作谱分解，把平移 $s\mapsto s+A_h$ 用在每个标量纤维。图包含给出 $R_{E_k}(1)\le R_{E_h}(1)$。取
$f(p)=L^{-1/2}p^{1/2}e^{-irp}\mathbf1_{[L,2L]}(p)\eta$，
$\eta\in\mathcal K$。变换后的平方权为单位近似恒等核，故在两份标量谱分布的共同连续点 $r$ 有 (5) 的二次式。再用右连续性即得每点结论。

特别地，常函数 $a$ 给 $A_a=a$，所以 $\inf h\le A_h\le\sup h$。由 (3)–(4) 及唯一性，
$$
 \begin{aligned}
      A_{h+a}=A_h+a,\qquad A_{c h}=c A_h\quad(c>0),\qquad
      \|A_h-A_k\|\le\|h-k\|_\infty .
 \end{aligned}
$$
最后一项用两次常数平移和 (5) 蕴含的普通算子序。与 $P,V_t$ 对易的 $Y(b)$ 只作用于重数空间，且
$A_{h(\cdot-b)}=Y(b)A_hY(-b)$。此处未将 $A_h$ 断言为一次空间上的算子。

若 $h$ 为[周期曲边](profile.md)，该文的磁压缩对于每个 $s>0$ 满足
$$
                    R_{E_h^-}(s)\ \le\ r_h(s)\
                                 \le R_{E_h^+}(s).                    \tag{6}
$$
取 $q=d=L$ 后送 $L$ 趋于无穷，按该文 (1) 和纵深单调性正给 $r_h$。递增实图的投影强收敛，故这就是 (1) 中相应那份试验的图预解式压缩。两侧比较分别按强包含和逐槽弱投影包含。这里对 (6) 的中间量保留[周期曲边](profile.md)的二进压强均值条件，(1)–(5) 不使用该条件。

(5) 给出了有界剖面上的单调性，但未给出 $A_{h+k}=A_h+A_k$。即使对截断的抛物线，仍须把 (1) 与[真正截锥](../coboundary/heat.md)或同等的一枚实投影上界相接。
