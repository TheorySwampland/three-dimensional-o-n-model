# 小相对熵保留中尺度块平方的首项与系数

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，逆温在有序区的固定紧区间，$m=m_*(\beta)>0,\ A=m^2/\rho$。在偶周期立方体上写 $\nu_0$ 为普通零场自旋律，$V$ 为体积。令 $r\downarrow0$，取常数
$$
               d=10^{-3},\qquad b=d/30 .
$$
取二次幂小块宽 $\ell\asymp r^{-1+d}$，$B$ 为这样一个立方块，$u_B$ 为块内平均自旋。固定 $r$ 后先送体积趋无穷，周期边长可沿二次幂取。设 $\pi$ 为同一自旋空间上的任意平移不变正概率，容许随 $r,V$ 而变，满足
$$
          \limsup_{V\to\infty}V^{-1}\mathsf D(\pi\Vert\nu_0)
                                  \le C r^{3-b}.                     \tag{1}
$$
则
$$
 \boxed{\begin{aligned}
    \limsup_{V\to\infty}
     \left|\mathbb E_\pi |u_B|^2-m^2-\frac{(N-1)c_\Box A}{\ell}\right|
           &\le C' r^{1+b},\\
    \limsup_{V\to\infty}
        \mathbb E_\pi (|u_B|^2-m^2)^2
           &\le C' r^{1+b},
 \end{aligned}}                                                     \tag{2}
$$
其中 $c_\Box$ 如[普通零场块的偏差 (1)](../thermal/bias.md#结论)。这里第一式要比 $\ell^{-1}$ 精确到更小的 $o(r)$。只在每个 $\ell$ 块上单独控制相对熵会丢掉这份精度。

## 压缩周期内的不变读数

令 $L\ge\ell$ 也是二次幂。用所取 $\ell$ 块铺满边长 $L$ 的大块 $C$，记
$$
            A_C=\frac{\ell^3}{L^3}\sum_{B\subset C}|u_B|^2 .
$$
先在边长 $L$ 的周期盒读取此量。写 $S(\ell)$ 为普通零场平移不变 Gibbs 态下的 $\mathbb E|u_B|^2$，不依赖态的选择。对任意固定 $p<\infty$ 和充分小的 $\epsilon>0$，有
$$
           \|A_C-S(\ell)\|_{L^p(\nu_{0,L})}
                         \le C_{p,\epsilon}\sqrt\ell L^{-3/2+\epsilon}.
                                                                    \tag{3}
$$

先证中心矩。在 $0\le H\le L^{-3/2}$ 的齐次实场，照[小场至零场的整盒模长矩](../thermal/round.md#直接估不变量)，其中 $D$ 改为 $L^3 A_C$。该二次型绝对行和为一，故所引 (4) 中的条件导数、条件波动及块和估计不变。只需改完整转动导数 $G_i$ 的和。在嵌套铺砌的边长 $j\le\ell$ 的块 $C'\subset B$，给定一根转动 $T$，此和为
$$
                  2\sum_{i\in C'} T(s_i-u_B)\cdot u_B .
$$
其任意固定阶范数至多 $C_p j^{5/2}$。线性和的系数和为零，周期非零频高斯支配给 $C_p(j^{5/2}+j^3/\sqrt\ell)$，且 $|u_B|\le1$。当 $j\ge\ell$ 时整块内转动和恰为零。[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)中，边长 $j\le\ell$ 的每级费用至多 $C_p\sqrt{L^3 j}$，更高级只付 $C_p\sqrt{L^3}$，顶层按原文另用全图转动和为零。和为 $C_p\sqrt{L^3}(\sqrt\ell+\log(2L))$。与[整盒模长矩](../thermal/round.md#不加场时也保留矩阶)同样先在 $H L^3\ge C_p\log(2L)$ 使用此分部，再用全盒模长改权到零场。$A_C$ 也为共同转动不变量，所引改权的二阶范数有界，故保留这一中心矩界。

说明均值。令 $H_*=L^{-2+\epsilon/2}$。在 $0\le H\le H_*$，共同转动平均后，$A_C$ 的场导数为其与
$$
          L^3 |u_C|(\log\Phi_N)'(H L^3 |u_C|),\qquad
               \Phi_N(x)=\int e^{x s_1}\,d\sigma(s)
$$
的协方差。该读数的中心二阶范数至多 $C L^2$。确实 $v(\log\Phi_N)'(a v)$ 对 $0\le v\le1$ 一致 Lipschitz，见[单方向函数](../thermal/nodal.md#只改变全图平均的模长权)。$|u_C|$ 的标准差为 $O(1/L)$，由[整盒平方 (1)](../thermal/round.md#结论)和平方的均值离零即可，后者在零场成立且随场不减。乘以前段的中心矩界再积分，均值改变量为 $O_\epsilon(\sqrt\ell L^{-3/2+\epsilon})$。

在 $H_*$ 处可将 $\ell$ 块均值换成体量，误差任意负幂，见[有场有限盒比较](../thermal/spectrum.md#从有限周期传到体谱)，先用于 $\ell\le L/8$。体量从 $H_*$ 回零时可直接用[不变块 (2)](../thermal/shell.md#不变块)和[纵向体响应](../thermal/correction.md#结论)。在 $H>0$ 处沿充分大的周期盒求导，再取体极限，场导数绝对值至多 $C\sqrt\ell H^{-1/4}$，故整个积分至多 $C\sqrt\ell H_*^{3/4}$。若 $\ell>L/8$，零场周期盒的 $A_C$ 均值与全盒模长平方均值相差至多 $C/\ell$，用非零频高斯支配于块均值减全盒均值，再用块平方分解即可。全盒均值与 $m^2$ 的偏差为 $O(L^{-1})$，见[立方体压强及模长](../thermal/casimir.md#结论)。普通体量偏差为 $O(1/\ell)$。合并即证 (3)。

## 按阈值选择大块宽

令
$$
         t_0=r^{1+b},\qquad t_1=r^{-b}/\ell .
$$
给定 $t_0\le t\le t_1$，取最小的二次幂 $L=L(t)$ 满足
$$
                         L^3\ge r^{-3b}\ell/t^2 .
$$
有 $\ell\le L(t)\le C r^{-1}$。对块事件 $\mathcal E_C=\{\pm(A_C-S(\ell))>t\}$，两种符号各自考虑。普通零场下，任意一组铺砌块 $\mathcal S$，任意预给 $P>0$，充分小 $r$ 时有
$$
              \Pr_0(\mathcal E_C\ \text{对所有 } C\in\mathcal S)
                                       \le r^{P\#\mathcal S}.        \tag{4}
$$
事实上先作全铺棋盘，再把全铺事件的配分沿三根轴压到周期 $2L$，如[全铺块的幂迹比较](shortage.md#全部指定块偏短)。事件保持各轴反射，$2L$ 的八个大块全发生必推出合在一起的 $\ell$ 块平方平均也超过同一带符号阈值。原分母至少为体压强给出的指数，$2L$ 盒的普通配分超过该指数至多一个固定的 $L$ 的幂，由[立方体压强](../thermal/casimir.md#结论)。用 (3) 于 $2L$，取 $\epsilon<b/2$，标准化后 $L^p$ 范数除以 $t$ 至多 $C_p r^b$。增大 $p$ 吸收上述多项式及棋盘的八次根，即得 (4)。

若 $Y$ 为出现的块数，对 $\mathbb E_0 e^Y$ 展开乘积，(4) 给按块数除后的对数上界 $C r^P$。相对熵变分、平移不变性及 (1) 因而给
$$
            \limsup_{V\to\infty}\pi(\mathcal E_C)
                             \le C(r^P+r^{3-b}L(t)^3).              \tag{5}
$$
下面只在 $t$ 的各个二倍档使用该式，最后一档不足二倍也同样处理。

## 单个小块的大偏差

所需的更大阈值可以直接在 $\ell$ 块上处理。对所有选定的 $\ell$ 块集 $\mathcal S$ 及某个 $c>0$ 有
$$
           \mathbb E_0\exp\left(c\ell\sum_{B\in\mathcal S}
                                          ||u_B|-m|\right)
                                 \le (C\ell^C)^{\#\mathcal S}.       \tag{6}
$$
负部用[块模长负矩 (1)](chaplet.md#按尺度付费)的同一证明，仅从入选父块开始递归。各级允许任意一组子块的同一尾界及平方差指数矩，故该证明中每级的铺砌块数只须换成所选父块的后代数，最初的 $V/\ell$ 也只计所选体积。得常数的 $\#\mathcal S$ 次幂。正部用棋盘作用于 $\exp(c\ell(|u_B|-m)_+)$。全铺时取一个球面 $1/\ell$ 网，每块把指数乘子上估成 $1$ 加网点上 $\exp(c\ell(v\cdot u_B-m)+C)$ 的和。对任意实际取指数的块集，配对展开允许将方向全部换为同一方向。再对这组块作棋盘，齐次实场 $c/\ell^2$ 的全铺配分减去线性项后每块的对数上界为 $C$，由[普通正场展开 (2)](../thermal/correction.md#结论)及充分大周期的体极限。故网点数只多给一个多项式因子。两部分用 Cauchy 合并，(6) 对固定 $\ell$ 后充分大的周期成立。

以 $Y_B=||u_B|^2-m^2|$，(6) 及 $|u_B|+m\le2$ 给任意固定 $a>0$，
$$
  \limsup_{V\to\infty} \mathbb E_\pi (Y_B-a t_1)_+
                 \le C_a(\ell^2 r^{3-b}+\ell^C e^{-c_a r^{-b}}).
                                                                    \tag{7}
$$
具体地，用小常数倍 $\ell\sum_B(Y_B-a t_1)_+$ 做熵测试。每个指数乘子至多为一加 $\exp(c'\ell(Y_B-a t_1))$，展开后按 (6) 求和，取对数再除以 $c'\ell$ 和块数即可。(7) 立即给第二个 (2)，因为 $Y_B^2\le4t_1^2+2(Y_B-t_1)_+$。

## 从各个阈值回到均值

取 $t=t_0$ 的大块中平均，记 $X_C=\pm(A_C-S(\ell))$。由平移不变，所有大块及小块的这种读数期望相等。对相邻档 $t<t'\le2t$，先用
$$
          (X_C-t)_+\le t\,\mathbf1_{\{X_C>t\}}+(X_C-t')_+ .
$$
再把最后一项用 Jensen 上估成各边长 $L(t')$ 的子块上正部的平均。$L(t')$ 不增且整除 $L(t)$。到 $t_1$ 后直接落到 $\ell$ 块，用 $|S(\ell)-m^2|\le C/\ell$ 及 (7) 即可。因此
$$
 \begin{aligned}
        \limsup_{V\to\infty}\mathbb E_\pi X_C
             &\le t_0+C\sum_{t} t\,(r^P+r^{3-b}L(t)^3)
                              +C\ell^2 r^{3-b}+O_P(r^P)\\
             &\le t_0+C r^{3-4b}\ell/t_0
                              +C\ell^2 r^{3-b}+O_P(r^P)
              \le C' r^{1+b}.
 \end{aligned}
$$
最后使用[零场块平方偏差 (1)](../thermal/bias.md#结论)，取其中误差幂次 $1/4$，$\ell^{-5/4}=o(r^{1+b})$。两个符号合并即证 (2)。
