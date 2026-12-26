# 轴值与盒和的全尺度对数乘积

研究推导，待复核。三维零场最近邻单位球面，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$。写 $G(x)$ 为偶周期立方极限的点积，$g(R)=G(R e_1)$，$X_R=\sum_{|x|_\infty\le R}G(x)$。下面所有半径可取整数部分。则在每个充分大的 $R$ 有
$$
       \boxed{\qquad R\,g(R)\,X_R\ \ge\ c\log R .\qquad}             \tag{1}
$$
例如当 $R^2 g(R)\le(\log R)^{1/4}$ 时必有 $X_R\gtrsim R(\log R)^{3/4}$。在 $N=2,3,4$ 可把 (1) 的 $X_R$ 换成 $X_{R^{0.99}}$。若 $N=3,4$ 且 $X_R\le R^{1.021}$，还可只留内环带
$$
           \mathcal A_R=\{x:R^{0.87}<|x|_\infty\le R^{0.99}\}.
$$
这加强了[有限管的乘积界](../contraction/interval.md)的相应部分。$N\ge5$ 时，保留对数而同时换到内环带，下面还要读一次正场。

## 选取正场

$m_*>0$ 时由平移不变态分类有 $G(x)\to m_*^2$，结论直接成立。XY 无磁化时，取[普通二点的严格幂](../xy/endpoint.md) $p>1$。由[镜面折叠](../../../ising-to-o-n/work/xy-threshold/mirror.md#定理)已知
$$
         Rg(R)\sum_{j\le R}j g(j)\to\infty,
              \qquad \sum_{j\le R}j g(j)\le C R^{2-p}.
$$
故 $g(R)\ge cR^{-3+p}$，而 $X_l\ge c l^3g(l)$。进一步由 $Y_R=\sum_{j\le R}j g(j)$ 和轴值平均得到
$$
        Y_R\le C\sqrt{X_R},\qquad
        Rg(R)X_R\gtrsim \sqrt{X_R}\gtrsim R^{1/2}.
$$
为证第一式，在 $j\le\sqrt{X_R}$ 用 $g(j)\le C/j$，其余二进段用 $g(j)\le C X_R/j^3$。由[滑动红外界](../disorder/overlap.md#取零场和正场的几何平均)，$X_R\le C R^{0.02}X_{R^{0.99}}$，得到 XY 的结论。

以下 $N\ge3$ 且 $m_*=0$。置
$$
          s=8X_R,\qquad u=Rg(R),\qquad D=s/\sqrt{\log s}.
$$
取齐次正场 $h$ 使横向单轴二点 $T$ 满足 $\sum T=M/h=s$。这只用[弱场下界](../disorder/average.md)与正场连续性。记 $\xi^2=s^{-1}\sum |x|_\infty^2 T(x)$，则由[角流的时间窗求和](../disorder/overlap.md#正场尺度)有 $\xi\le CD$。对 $|x|_\infty=r\ge R$，由[轴值下降](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，
$$
                       G(x)\le g(r)\le C u/r .                      \tag{2}
$$

## 只看正场横向质量在盒外的部分

在 $N=3,4$，由[逐点比较](../disorder/stiff.md#正场下的两类路径)，$T\le G/N$。所以 $Q_R$ 外、$Q_{2\xi}$ 内至少有 $s/2$ 的横向质量。按 (2) 求和即得
$$
                            s\le C u\xi^2.                          \tag{3}
$$
结合 $\xi\le CD$ 即证 (1)。

在 $N\ge5$，由[两背景重叠](../disorder/overlap.md#取零场和正场的几何平均)和[弱场带的指数尾](../disorder/gap.md#把转角全部放在弱场带内)，
$$
      N^{1/2}s\le\sum_x\sqrt{G(x)T(x)},\qquad
                 \sum_x e^{c|x|_\infty/D} T(x)\le C s .
$$
盒内之和至多 $\sqrt{X_R s}$。对盒外用带指数权的 Cauchy，再用 (2)，得
$$
                 s^2\le C s \sum_{r>R}u r e^{-cr/D}
                         \le C s u D^2 .
$$
故 (1) 成立，完全没有逐点比较 $G,T$。

保留二次矩可以写得更细。置
$$
             q=us,\qquad H=1+\log(2+q/\log s).
$$
则
$$
                           s\le C u H \xi^2 .                       \tag{4}
$$
确实在盒外先去掉 $r<c_1\sqrt{s/u}$ 的部分，由 (2) 及 Cauchy 只付 $C c_1 s$。再去掉 $r>C_1 HD$ 的部分，由上段带指数的估计只付 $C\sqrt{s u D^2}\, e^{-c_2 C_1 H}$。取 $c_1$ 充分小、$C_1$ 充分大，剩余重叠仍至少为 $c s$。在此区间上
$$
       \sum_{r}\sum_{|x|_\infty=r}r^{-2}G(x)
                 \le C u\left[1+\log_+\left(C H \sqrt{q/\log s}\right)\right]
                 \le C' u H .
$$
另侧用 $\sum r^2 T=s\xi^2$ 即得 (4)。下文在 $N=3,4$ 取 $H=1$。

## 转角留下的内环带

若 $X_R\le R^{1.021}$，则对上述同一正场，
$$
      \boxed{\qquad
                 u\sum_{x\in\mathcal A_R}T(x)
                           \ge c\,\frac{\log R}{H}.
             \qquad}                                               \tag{5}
$$
在 $N=3,4$ 可直接换回 $G$。若 $X_R>R^{1.021}$，由[切面下界](../../../ising-to-o-n/work/periodic-threshold/chord.md)及滑动红外界，
$$
      u X_{R^{0.99}}\ge c R^{-1} R^{-0.02} X_R\ge c R^{0.001},
$$
所以 $N=3,4$ 在全部大尺度都可在 (1) 用较小盒和。

取任意二进数 $s^{0.91}\le n\le s^{0.915}$。按[逐路扣去常量 (6)](../disorder/slice.md#每条路单独扣去常量)及[三根空轴的扩展](../disorder/overlap.md#正场尺度)，
$$
 \begin{aligned}
         c/(uH)\le \xi^2/s
              &\le C(n^2/s+J_n+M^{-2}s^2 n^{-3}),\\
       J_n&=\sum_{|x_3|\le12n}
                 \min(1,(1+|x|_\infty)/n)^2 T(x).
 \end{aligned}
$$
这里 $M\gtrsim s^{-5/6}$，且 $u\le C X_R/R^2$，故 $1/(uH)\gtrsim s^{0.957}$。上界的首、末项均为 $O(s^{0.94})$。将 $J_n$ 限制到 $s^{0.88}\le |x|_\infty\le s^{0.962}$ 只损失 $O(s^{0.953})$，内侧用小权，外侧逐壳用 $T(x)\le Cs/|x|_\infty^3$ 和时间限宽。这段包含于 $\mathcal A_R$。按全部这些 $n$ 求和，用[窗口和 (7)](../disorder/slice.md#各窗口的总和)的轴向局部平均消去时间限宽，便得 (5)。具体地，按二进壳 $l$ 计数，所有这些 $n$ 的贡献合计至多
$$
      C l^3 T(l e_1)\sum_n\min(1,n/l)\min(1,l/n)^2
                        \le C' l^3 T(l e_1).
$$
只对与所留距离相交的壳求和。由[轴向局部平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)及齐次正场下同样的反射，每个 $l^3 T(l e_1)$ 至多是
$$
        C_\delta\sum_{l/2\le |x|_\infty\le l}T(x)
                      + C\delta\, l^3 T(\lfloor c_0 l\rfloor e_1).
$$
选固定 $\delta$ 充分小，后一项在求和区间内可用同一和式吸收，最内有界层若直接用 $s$ 会有损失。为此从上段起保留权 $d_l=\sum_n\min(1,n/l)\min(1,l/n)^2$ 并在全部二进 $l$ 求和。此权在固定倍数内可比，吸收不产生边缘项，小半径处用有界性。再用 $d_l\lesssim s^{-0.047}$（$l>s^{0.962}$）、$d_l\lesssim s^{-0.06}$（$l<s^{0.88}$）截去两端，仍只付 $O(s^{0.953})$。余下各壳均在目标环带内，因为 $s\gtrsim R$、$s\le 8R^{1.021}$，且 $0.962\cdot1.021<0.99$。
