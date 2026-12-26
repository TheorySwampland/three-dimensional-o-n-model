# 真磁球面芽在共同转移空间上按原律相乘

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 有非零全格距磁极限 W 和标准柱曲率上界 H。采用[共同 Hilbert 空间](../replica/space.md) $\mathcal H$、$T_t(W)$、$T_t=T_t(1)$、$\Omega=[1]$、$\omega=\ell_1$，任取该构造中的 $\lambda>0$。不假设单盒恢复 (P)、球壳分隔或共形。这里的乘法只对球面芽建立，不把无间隙的内外一般记录作乘法算子。

## 零厚度

以 $B$ 表欧氏单位开球，$\mathcal M(U)$ 表真磁场在开集 $U$ 上的记录。各 $\sigma$ 代数按真律补全，置
$$
      \mathcal G=\bigcap_{\epsilon>0}
         \mathcal M(e^\epsilon B\setminus e^{-\epsilon}\overline B).
$$
这是双侧的芽，包含球面上的全部磁迹。确实对有界连续的球面测试，用半径趋于一的光滑径向层平均，二阶收敛由 $|x-y|^{-2\Delta}$ 在二维可积得到，所用 $2\Delta<3/2$ 见[端点](../endpoint/strict.md)。

存在正规忠实的保单位 $*$ 表示
$$
       M:L^\infty(\mathcal G)\longrightarrow\mathcal B(\mathcal H),
         \qquad
          \ell_G M_f[F]=E[G f F],\qquad
                          \omega M_f\Omega=E f .                    \tag{1}
$$
$F,G$ 分别为球内和球外有界记录。$*$ 表示用共同空间自身的内积。特别地每个实 $f$ 给自伴算子。$M_f$ 可与正时间转移、有界中圈及偏心多球映射按真实几何精确操作。

更具体地，若 $s\downarrow0$，$W_s$ 支在 $B\setminus e^{-s}\overline B$、一致有界且在真场中依概率趋于 $f$，则
$$
         T_s(W_s)\longrightarrow M_f
            \qquad\text{强收敛，伴随也强收敛}.                    \tag{2}
$$
$v\mapsto D_{e^v}$ 是真场各有限阶空间的强连续等距群。确实先用光滑柱函数，磁二点给连续性，再用稠密性。特别可以在 (2) 取 $W_s=D_{e^{-s/2}} f$。反之这种限元 $f$ 自动属于 $\mathcal G$。

## 用一次正时间分开两端

先用 $W_s=D_{e^{-s/2}} f$。按[中圈算子界 (3)](../replica/space.md#空间和映射)，
$$
             \|T_s(W_s)\|\le e^{\lambda s}\|f\|_\infty .
$$
在稠密输入 $[F]$ 和稠密对偶 $\ell_G$ 上，矩阵元恰是 $E[G W_s D_{e^{-s}}F]$。令 $s\downarrow0$ 得有界算子 $M_f$，范数至多 $\|f\|_\infty$，满足 (1)，且 $M_1=I$。这一步也证明 (2) 中任意逼近的弱收敛。

给定 $f,g\in L^\infty(\mathcal G)$，固定 $t>0$。由 $T_t$ 紧，
$$
 \lim_{s,u\downarrow0}
   T_s(D_{e^{-s/2}} f)\ T_t\ T_u(D_{e^{-u/2}}g)
                      = M_f T_t M_g
$$
在弱算子意义成立。夹入 $\ell_G,[F]$，左边由真实磁场的强连续性给出
$$
                 E[G f D_{e^{-t}}(g F)] .
$$
再令 $t\downarrow0$，由 $T_t$ 强连续及 (1) 得 $M_f M_g=M_{fg}$。这里没有把两个弱极限直接相乘。若 $|f|=1$，则 $M_f$ 与其逆 $M_{\bar f}$ 都收缩，所以 $M_f$ 酉。任意模至多一的函数是两枚模一函数的平均，故 $M_f^*=M_{\bar f}$。由 (1) 及保乘，$\omega M_{\bar f} M_f\Omega=E|f|^2$，从而忠实。对任意稠密对的矩阵元在 (1) 中都是关于真律的 $L^1$ 泛函，由范数逼近对全部矩阵元也成立，得正规性。

若 $W_s$ 模一且依概率趋于模一的 $f$，弱收敛到酉算子及算子范数上极限至多一给出双侧强收敛。对一般 $W_s$，将实部与虚部各除以共同上界。实数 $u\in[-1,1]$ 是 $u\pm\mathrm i\sqrt{1-u^2}$ 的平均，且这两枚模一函数连续。逐项应用前句即得 (2)。

即使不知 $T_t$ 紧也可在上式先令 $u\downarrow0$，再令 $s\downarrow0$，最后令 $t\downarrow0$。每次只取一个弱极限，固定的其余有界算子仍可夹入。真实配对则按伸缩连续性给出相同结果。这一版本还适用于下文不加权的空间。

对于固定正隙的偏心多球映射，在任意入口前插入 $M_f$，就是在该球面上直接读相应缩放的 $f$。在出口后插入同理。把该位置换成上述薄环，由 (2) 得算子乘法的极限。真实式中先只取有界连续磁柱函数，保持其它球不动，每次伸缩在所有固定有限阶范数中都连续，故得到所述配对。再用固定几何下的有界逼近与 (1) 即可。各芽可有不同宽度，且可在给定开间隙上固定有界读数。

## 不加权的单个偏心球

只用 W 即有另一份带 (1)–(2) 的表示，允许任意偏心乃至内切的收缩球，保留真正的二阶范数。这里不要求它与上面的 Hilbert 空间范数等价。

写 $\mathscr A=\mathcal M(B),\ \mathscr B=\mathcal M(\overline B^c)$。有 $\mathcal G\subset\mathscr A\cap\mathscr B$。确实把芽读数缩小一个趋于一的比例，落在开内球并按二阶收敛回原读数。向外同理。设
$$
 \begin{aligned}
    N &=\{F\in L^2(\mathscr A): E[F\mid\mathscr B]=0\},\\
    \mathcal H_i&=L^2(\mathscr A)\ominus N
             =\overline{\{E[G\mid\mathscr A]:G\in L^2(\mathscr B)\}}.
 \end{aligned}
$$
以 $[F]_i$ 表正交投影。内外配对仍是原来的期望，真空为一，外侧真空泛函是与一的配对。若 $a+r B\subset B$，$0<r\le1$，$W$ 为 $B\setminus(a+r\overline B)$ 中任意有界读数，则
$$
              [F]_i\longmapsto [W D_{a,r}F]_i,\qquad
                    \|T_{a,r}(W)\|\le\|W\|_\infty.                 \tag{3}
$$
这是因为 $F\in N$ 时，对任意有界外测 $G$，把 $WG$ 拉回内球的坐标就是一枚有界外测，右边仍为零。在未取商的真二阶空间先用伸缩平移等距和乘法范数，再取商即得 (3)。同理可以把 $W$ 支撑延至两处球面芽，只须相对内球属于外代数、相对大球属于内代数。空球转移关于 $a,r$ 在所给范围强连续，无须避开内切位置。对 $f\in L^\infty(\mathcal G)$，$N$ 在 $f,\bar f$ 两种乘法下均不变，故 $M_f$ 直接是 $\mathcal H_i$ 内的普通乘法。由此也有 (2)。交换内外有对偶的外侧二阶空间 $\mathcal H_e$。

不加权的构造在此未给出正时间的迹类，也未给出普通 Hilbert 张量积上的多球估计。需要这些估计时仍用上面的共同转移空间。

## 附加资料与真正的分隔

若 $\mathcal C$ 是芽的任意子代数，在 $\mathcal H_i$ 内记 $P_{\mathcal C}$ 为到 $L^2(\mathcal C)$ 的正交投影。对 $F\in L^2(\mathscr A), G\in L^2(\mathscr B)$ 有
$$
 E[\operatorname{Cov}(F,G\mid\mathcal C)]
      = E\left[(1-P_{\mathcal C})[F]_i\cdot
                           (1-P_{\mathcal C})E[G\mid\mathscr A]\right].
                                                                    \tag{4}
$$
以 $\mathcal C$ 中任意有界乘子乘任一输入也成立。因此给定 $\mathcal C$ 后内外独立，当且仅当
$$
                         \mathcal H_i=L^2(\mathcal C).
$$
若等式成立，(4) 立即给条件独立。反向用外端条件均值在 $\mathcal H_i$ 内有稠密线性张成。这个条件也等价于真空向量对 $\mathcal C$ 的乘法循环。

在带权空间 $\mathcal H$ 中也有相同的循环性判别。若真空对 $M_{\mathcal C}$ 循环，则
$$
          \omega M_h[F]=E[hF]=\omega M_h M_{E[F\mid\mathcal C]}\Omega
                   \qquad(h\in L^\infty(\mathcal C)).
$$
这里 $\omega M_h$ 分离点。确实在循环表示 $L^2(\mu_\Omega)$ 中，$\mu_\Omega(E)=\|M_{\mathbf1_E}\Omega\|^2$ 与真律等价，由 (1) 和正规性可知。$\omega$ 的密度就是真律相对 $\mu_\Omega$ 的严格正 Radon–Nikodym 导数。故 $[F]=M_{E[F\mid\mathcal C]}\Omega$，这给条件独立。反之，条件独立使两向量在任一外测下的配对一致，直接由外测分离性得到等式及循环性。

故即使在所有宽度上都有紧转移且零宽处有真实乘法，尚须控制那些与球面芽乘真空正交的向量。本文未证明这个正交补消失，也未从磁场内部的分隔推出原格单盒恢复。
