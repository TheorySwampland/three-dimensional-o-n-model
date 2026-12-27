# 混色磁标记在有号报告下的亏损精度

**研究推导，待复核。** 取[混色标记初值](tint.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点先取周期热力学极限、W 和可积二荷纪录。这里把[有号高斯回归](complex.md#结论)的普通磁腿提高至首个四阶亏损的精度。报告和标记均可逐点转动。

## 结论

用主特征值单位的磁列 $Y$，$K v=v$，$\|v\|=1$，$\eta^4=1-\mathbb E(v^\top Y^1)^4/3$。固定实色空间 $E$，$2\le\dim E\le N$，在其中取时间方向 $e$，写
$$
      U=(-\mathrm iY^e,Y^\perp),\qquad A=\pi UU^\top
                   =K\otimes\operatorname{diag}(-1,1,\ldots,1),
$$
$\pi$ 为零场期望。报告表 $B$ 的各行在单点取
$$
       \sqrt{p_i}\,(-\sinh q_i,\cosh q_i\,j_i^\top),
       \qquad p_i\ge0,\quad j_i\in E\cap e^\perp,\ |j_i|=1 ,
$$
每处允许固定有限行，$p_i,|q_i|$ 一致有界。要求 $\Gamma_1\succeq c I$，$c>0$，其中 $\Gamma_t=I+t B A B^\top$。在 $0\le t\le1$ 取实记录 $y\sim\gamma_t=\mathcal N(0,\Gamma_t)$，以
$$
    w_{t,y}=\exp\{\sqrt t\,y^\top BU-t (BU)^\top BU/2\},
          \qquad \pi_{t,y} J=\pi[Jw_{t,y}]/\pi w_{t,y}
$$
计算有号表。零分母先任定。写
$$
 \begin{aligned}
    m_t&=\sqrt t\,A B^\top\Gamma_t^{-1} y,\quad
    C_t=A-t A B^\top\Gamma_t^{-1}B A,\\
    T_j(t)&=\left.\partial_z^{\otimes j}\pi_{t,y}
       \exp\{z^\top(U-m_t)-z^\top C_tz/2\}\right|_{z=0}.
 \end{aligned}
$$
取确定的混色标记 $F$，$F_i\in E_{\mathbb C}$，$|F_i|\le L v_i$，定义
$$
      g_t=(I+t B^\top B A)F,\qquad
      l_F(s)=\pi\exp\{s F^\top U-s^2 F^\top A F/2\}.
$$
则存在 $r>0$，对每个固定整数 $k\ge0$ 存在 $a>0$ 使
$$
 \boxed{\quad
   \left(\sum_{j\ge0}\frac{r^j}{j!}
             \|T_{k+j}(t)[g_t^{[k]},\cdot^{[j]}]
                   -\mathbf1_{\{j=0\}} l_F^{(k)}(0)\|_{\rm HS}^2
        \right)^{1/2}
                     =O_{\Pr}(\eta^{k+a}).
 \quad}                                                            \tag{1}
$$
$[k]$ 表前 $k$ 枚用同一标记，$[j]$ 表留出全部格点和全部颜色的自由指标。可以极化为不同标记。这里 $O_{\Pr}$ 指除以所列幂后在匹配高斯记录下紧，常数对确定的 $\{F,B,t\}$ 一致，不在抽样后对 $F$ 取上确界。$r$ 只需按报告界、正底、$N$ 和纪录常数选择。

特别地令
$$
      H_F=g_t^\top(U-m_t)
          =F^\top U+(AF)^\top B^\top(tBU-\sqrt t\,y),\qquad
      Q_F=g_t^\top C_t g_t=F^\top A F+t(BAF)^\top BAF .
$$
有 $C_tg_t=AF$。对每个 $k\ge1$，
$$
 \boxed{\quad
      \left.\partial_s^k\right|_0
      \log \pi_{t,y}\exp\{s H_F-s^2 Q_F/2\}
          =\left.\partial_s^k\right|_0\log l_F(s)
                        +O_{\Pr}(\eta^{k+a}).
 \quad}                                                            \tag{2}
$$
因为 $l_F^{(d)}(0)=O_d(\eta^d)$，前三级正次项为零，只需展开固定次形式对数。特别四阶右侧主项就是原图 $F^\top U$ 的四阶累积量。若给定的是后验磁窗 $g$，则取
$$
                   F=g-tB^\top\Gamma_t^{-1}BAg
                        =(I+t B^\top B A)^{-1}g .                  \tag{3}
$$
对 $|g_i|\le C v_i$，有 $\|F\|_2\lesssim1$，进而 $|(AF)_i|\lesssim v_i$，因为可积纪录给 $\sum_j K_{ij}^2\lesssim v_i^2$。由 $F=g-tB^\top B AF$ 得 $|F_i|\lesssim v_i$，颜色不出 $E$。于是 (2) 也能以任意确定 $g$ 使用。此处的亏损比较始终在真实格点 $K$ 上完成。

## 短步只消耗一部分半径

暂设 (1) 已在 $t$ 成立，半径 $r$。$t=0$ 的情形若仍有一根空轴则用[初始张量 (1)](tint.md#结论)，满色空间时用[全色二阶界](../harmonic/plane.md#结论)及[高阶归约](strip.md#二阶接口)。记
$$
   \Gamma'=I+sBC_tB^\top,\quad
   D=\sqrt s\,(\Gamma')^{-1/2}B,\qquad H=I-C_tD^\top D.
$$
取正步长 $s$ 使 $t+s\le1$，$\Gamma'\succeq3I/4$。在现有记录之后加相应匹配高斯记录，按[一次再报告](complex.md#一次再报告)合并为 $\gamma_{t+s}$，参考均值和协方差同时更新。代入 $C_t g_t=AF$，得
$$
    H^\top=(I+s B^\top B C_t)^{-1},\qquad H^\top g_{t+s}=g_t .
$$
因此[一步 Hermite 恒等式 (1)](signal.md#恒等式)对输出 $T_{k+j}(t+s)$ 的前 $k$ 枚取 $g_{t+s}$ 时，输入前 $k$ 枚正好取 $g_t$。

记新一步配分除以高斯参考密度为 $L_0$。在给定旧记录后，先不除 $L_0$，对
$$
          L_0 T_{k+j}(t+s)[g_{t+s}^{[k]},\cdot^{[j]}]
                           -\mathbf1_{\{j=0\}}l_F^{(k)}(0)
$$
按新标准噪声用 Parseval，再以 $(r')^j/j!$ 求和。设 $E_{k,m}$ 为 (1) 在 $t$ 时范数内的张量误差，则条件平方均值之和至多
$$
    \sum_{j,l\ge0}
      \frac{(r'\|H\|^2)^j\|D\|^{2l}}{j!\,l!}\|E_{k,j+l}\|_{\rm HS}^2
       \le\sum_{m\ge0}\frac{r^m}{m!}\|E_{k,m}\|_{\rm HS}^2
                                                                    \tag{4}
$$
只要 $r'\|H\|^2+\|D\|^2\le r$，算子范数均按二范数。取 $r'=r/4$，小步可按全程统一选择。按条件 Markov 不等式，上一步界的紧性给出新一步同阶的紧性。先取 $k=0,j=0$ 得 $L_0=1+O_{\Pr}(\eta^{a_0})$，$a_0>0$。故以高概率可除以它，新增加的主项误差仍有额外幂。这证明 (1) 在 $t+s$ 以 $r'$ 成立。

## 恢复与步数无关的半径

在短步末端仍写 $t$，已有半径 $r'$ 的 (1)。下证有 $R_0>0$ 与 $r'$ 无关，使每个固定 $k$ 及 $0<\epsilon<1$ 满足
$$
       \left(\sum_{j\ge0}\frac{R_0^j}{j!}
              \|T_{k+j}(t)[g_t^{[k]},\cdot^{[j]}]\|_{\rm HS}^2
       \right)^{1/2}=O_{\Pr}(\eta^{k(1-\epsilon)}).                \tag{5}
$$
可以先只证 $g_t=g$ 为实闭锥方向，$g_i\in E$，$|g_i|\le2v_i$。此时 $F$ 按 (3) 选择。一般 $g$ 用 $v\otimes e$ 的小实邻域极化，每个固定 $k$ 只需有限次，取并集时仍保持紧性。注意 $v\otimes e$ 属于同一空间 $E$。

固定这样的 $g$。以 $m_t,C_t$ 为参考，用[自由张量](interlace.md#自由张量)的记号 $T_j(u)$ 表在 $u g$ 处读出的 $j$ 阶张量，本节暂将报告参数 $t$ 省去。于是
$$
        \partial_u^l T_j(0)=T_{l+j}(t)[g^{[l]},\cdot^{[j]}] .
$$
在高概率事件上[大圆 (2)](interlace.md#自由张量)的所有条件有全程一致的常数。确实有号表由[实锥](../blocktilt/boost.md#实锥)给出所需指数逼近。$C_t$ 的 Hilbert–Schmidt 范数一致有界，$l=0,j=1,2$ 的误差使实际均值与参考之差及实际二点的范数有界。$j=0,l=1,\ldots,4$ 的估计给 (2) 的前四级，特别 $|\kappa_4(g^\top U)|\le C\eta^4$，其中主项的一致常数只用 (3) 和[原场有号估计](../continuation/response/ising.md#单层与实场)。这些界都允许把紧的随机余项放宽为少一个正幂的确定上界，故大圆常数不依赖 $r'$ 或步数。

在这个圆盘上 $T_0$ 及其倒数有界。对 $j=1,2$ 在 $u=0$ 截至固定次数 $M>3/\epsilon$。各个保留系数由 $r'$ 版 (1) 在 $|u|\le c\eta^{-1+\epsilon}/2$ 给出 $o_{\Pr}(1)$，而尾部由大圆界至多 $C\eta^{-j+\epsilon(M+1)}$。故此小圆盘上 $T_1,T_2$ 的范数一致趋零，依概率成立。仅在实区间上，另乘 $e^{u g^\top U}$ 归一后的表仍然实稳定，因为这是原锥的实平移。它的均值与 $m_t+u C_tg$ 之差就是 $T_1(u)/T_0(u)$，协方差与 $C_t$ 之差是
$$
       T_2(u)/T_0(u)-(T_1(u)/T_0(u))^{\otimes2}.
$$
因此以高概率在整个实区间上用[稳定矩界](weight.md#结论)并补回两份有界误差，得到
$$
               \|T_j(u)\|_{\rm HS}\le\sqrt{j!}\,C_*^{j+1}
                           \qquad(j\ge0),
$$
$C_*$ 可独立于 $\epsilon,r'$、步数和 $k$。由[从实区间取系数 (3)](interlace.md#从实区间取固定系数)用 $a=0$，得到 (5)。

取 $0<r\le R_0/4$ 又能用于初值。因 $l_F^{(k)}(0)=O_k(\eta^k)$，(5) 对扣去主项的误差也成立。以 $r'=r/4$ 与 $R_0$ 两端在加权平方和上用 Hölder，半径 $r$ 的幂指数至少是
$$
                 \tfrac12(k+a)+\tfrac12 k(1-\epsilon)
$$
其中 $a$ 是短步刚得到的额外幂。按 $k,a$ 把 $\epsilon$ 取小，又有正的额外幂。故半径可以每步恢复。全程只用固定有限步，对每个固定次数只需上一步有限多个次数，随步缩小正幂不影响结论。这就证明 (1)。
