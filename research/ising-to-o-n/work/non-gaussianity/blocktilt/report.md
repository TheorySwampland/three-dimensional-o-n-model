# 极点实场下看完全部高斯报告的磁预测

**研究推导，待复核。** 三维最近邻球面、固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)及该温度的偶周期热力学极限。假设 W 和[可积二荷纪录](../continuation/weight/README.md#临界设定与量词)，沿[主窗的共同子列](../continuation/weight/apply.md#主窗的收敛)工作。可在充分大周期图上计算。用[纵轴高阶矩](../harmonic/longitudinal.md)的主特征值单位，$Y$ 是格盒内全部实色的磁向量，$K$ 是单轴零场协方差，$\|K\|_{\rm op}=1$，$Kv=v$，$v$ 是正单位主向量。写
$$
 Vh=v\otimes h,\qquad M=V^{\mathsf T}Y,\qquad
 \eta^4=1-\mathbb E_0(M^1)^4/3,\qquad K_N=K\otimes I_N .
$$
取辅助实场 $h\cdot M$，$\eta |h|\le L$，$L$ 任意固定。记相应概率为 $\mu_h$，令 $Z=Y-Vh$。使用零场线性预报移去均值主项。此处 $\eta\to0$。

## 结论

给定实矩阵 $J$，$J^{\mathsf T}J\preceq T I$，$T$ 任意固定，给出
$$
                 O=J Z+\xi ,
$$
$\xi$ 为独立标准实高斯。以 $L_h$ 记相对纯噪声 $\gamma$ 的报告密度，$L_{\rm G}$ 表把 $Z$ 换成中心高斯 $\mathcal N(0,K_N)$ 后的密度。则存在只需依赖固定参数的 $q>1$，使得
$$
   \boxed{\quad
       \|L_h-L_{\rm G}\|_{L^q(\gamma)}\longrightarrow0,\qquad
       \mathbb E_{\mu_h}\big\|
          \mathbb E_{\mu_h}(Z\mid O)
             - K_N J^{\mathsf T}(I+J K_N J^{\mathsf T})^{-1}O
                         \big\|^2\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
均对这些矩阵和场强一致。第二式的范数为**全部格点及颜色的平方和开根**。这里的观测矩阵事先给定。

证明借用[任意固定精度的零场估计](../harmonic/precision.md)的高模截断法。强场换测度的粗代价是 $\exp(C\eta^{-2})$，所以把截断阶数增至 $\eta^{-2}$ 量级。

## 高模重叠

以 $F_\delta$ 记逐胞投到主窗的投影，对各色相同，胞的相对边长 $\delta$。设 $U=(I-F_\delta)Z=(I-F_\delta)Y$，撇号表示独立复制。给定 $\epsilon>0$，可先取 $\delta$ 充分小，再取 $p_0$ 充分大，使对任意给定 $C_*<\infty$、在格距充分小时，
$$
        \|\langle U,U'\rangle\|_{L^p(\mu_h^{\otimes2})}
                 \le \epsilon p
                        \qquad (p_0\le p\le C_* \eta^{-2}).          \tag{2}
$$
$\delta,p_0$ 不依赖 $C_*$，下端点前仍有 $Cp$ 上界。

这延长了[低报告给定后的高模矩 (2)](../harmonic/short.md#任意指定的高模矩系数)。只需偶数 $p$，其余向上取整。用[纵轴高模 (1)、(2)](../harmonic/longitudinal.md#结论)的投影 $F_p$，胞相对边长 $p^{-\theta}$，$\theta>0$ 固定充分小，取 $6\theta<1$。任意一端先取 $I-F_p$ 的项在 $p$ 阶范数中为 $O(p^{1-c})$，因 $p\le\eta^{-21/10}$，另一端只须去掉主模。总色数固定。余下项由 $\|(I-F_\delta)F_p Y\|$ 的 $2p$ 阶范数平方支付。

固定一色，取任意单位列 $w$，令 $z=F_p(I-F_\delta)w$，则 $z\perp v$，$|z_i|\lesssim p^{3\theta/2}v_i$。按[两次差分的平方和](../harmonic/cell.md#在核的两个变量上同时取差分)，
$$
     K[z]\lesssim \delta^b+p^{-b\theta}
$$
对某个 $b>0$ 成立，分开 $F_p=I-(I-F_p)$ 即可。给该色加 $\pm A\sqrt p\,z$，$A>0$ 任意固定。这与原场只用两个内部方向，故[空一轴的全实场上界 (3)](../continuation/response/ising.md#单层与实场)及主模[根乘积](../continuation/response/ising.md#两种衰减一起使用)给
$$
   \log\mathbb E_{\mu_h} e^{\pm A\sqrt p\,\langle z,Y^a\rangle}
        \le A^2 p K[z]/2+C_L+C A^4\eta^4 p^{2+6\theta}.
$$
其中 $Y^a$ 是所取颜色，$\log\mathbb E_0 e^{h\cdot M}\ge |h|^2/2-C_L$。末项除以 $p$ 后一致趋零，因为 $p\le C_*\eta^{-2}$ 且 $6\theta<1$。故先选大 $A$，再选小 $\delta$ 和大 $p_0$，右边至多 $p$。读双侧指数的 $2p$ 次项，得该方向的 $2p$ 阶范数至多 $C\sqrt p/A$。空间维数为 $O(p^{3\theta})$，固定精度的球面网的大小开 $2p$ 次根后有界。这证明 (2)。

## 似然的正矩

只做完整报告 $J=\sqrt T I$，$T>0$。一般 $J$ 可由此乘 $J/\sqrt T$ 再加独立噪声使总噪声标准化，密度差取条件平均。先把精度增至 $T_2=2T$，仍读全体坐标。由[零场似然的正矩 (2)](../fock/renyi.md#尺度和结论)，在某个 $1<q_0<2$ 有
$$
                \|L_{h,T_2}\|_{q_0}\le\exp(C\eta^{-2}).            \tag{3}
$$
确实，以零场自旋与标准噪声为原律，同时给自旋实场并给噪声平移 $-\sqrt{T_2} Vh$。相对两者原联合律的密度 $B$ 的任意固定正阶矩至多 $\exp(C\eta^{-2})$，由主模的零场次高斯界即可。新报告密度为原报告密度 $L_{0,T_2}$ 乘原报告给定后 $B$ 的条件平均。将 $q_0$ 阶积分换回原报告律，按 Cauchy 和 Jensen 至多为
$$
    \left(\int L_{0,T_2}^{2q_0-1}d\gamma\right)^{1/2}
        \big(\mathbb E_0 B^{2q_0}\big)^{1/2}.
$$
第一项在 $q_0$ 充分靠近一时有界。所引零场单位与此处只差一致可比的正常数。

分开 $A=F_\delta Z$ 和 $U$，低部精度固定为 $T_2$，高部精度为 $s$。以 $x,w$ 表低、高两份标准噪声坐标，记
$$
 \begin{aligned}
      g_x(A)&=\exp(\sqrt{T_2}\,x\cdot A-T_2|A|^2/2),\\
      f_s(x,w)&=\mathbb E_{\mu_h}
             g_x(A)\exp(\sqrt s\, w\cdot U-s\|U\|^2/2).
 \end{aligned}
$$
若 $\delta$ 已固定，则存在 $\kappa>0$ 使
$$
               \|g_x(A)\|_{L^2(\mu_h)}
                          \le C_\delta e^{(1-\kappa)|x|^2/2}.        \tag{4}
$$
用[中心化体窗的次高斯界 (4)](../harmonic/tilt.md#有限个观测量与低空间模式)，分别用于主模与去主模的方向，得 $\mu_h\{|A|>u\}\le C_\delta e^{-c u^2}$。当 $\sqrt{T_2}|A|\le |x|/2$ 时用配方，其余用 $g_x\le e^{|x|^2/2}$ 及上述尾界。

在 $w$ 上取第 $j$ 阶 Hermite 投影 $\mathcal P_j$。固定格距时自旋有界，所用展开在二阶范数下成立。对 $0<s\le T_2$，
$$
 \begin{aligned}
     \|\mathcal P_j f_s(x,\cdot)\|_2^2
       &=\frac{s^j}{j!}\mathbb E_{\mu_h^{\otimes2}}
                     g_x(A)g_x(A')\langle U,U'\rangle^j\\
       &\le \frac{s^j}{j!}\|g_x(A)\|_2^2
                                \|\langle U,U'\rangle\|_{2j}^{\,j}.
 \end{aligned}
$$
取 (2) 中 $\epsilon$ 充分小，此后固定 $\delta,p_0$。令 $J_* >0$，$J_0=\lceil J_*\eta^{-2}\rceil$，则
$$
           \|\mathcal P_j f_s(x,\cdot)\|_2
            \le C_\delta e^{(1-\kappa)|x|^2/2-j}
                              \qquad(0\le j\le J_0).                \tag{5}
$$
选 $1<q_1\le q_0$ 使 $q_1(1-\kappa)<1$。由 (3)、(5)，$f_{T_2}$ 的高于 $J_0$ 次余项在全空间 $q_1$ 阶范数至多为 $C_\delta e^{C\eta^{-2}}$。将高部精度减到 $T$，即在 $w$ 上作时间 $\tfrac12\log 2$ 的高斯平滑。按[消去低阶后的指数衰减 (3)](../harmonic/precision.md#复时间的高斯平滑)先对每个 $x$ 作用再积分，高次余项的 $q_1$ 阶范数至多为
$$
                     C_\delta e^{C\eta^{-2}-c J_0}.
$$
故可固定充分大的 $J_*$ 使之趋零。低部精度也减到 $T$ 只作一次收缩。得到完整报告的 $L^{q_1}$ 一致界，以及任意固定 $j_0$ 后的高部余项在此范数下至多 $C_\delta e^{-j_0}+o(1)$。

## 固定次数再压缩空间

取逐胞加细的投影 $F_l\ge F_\delta$，最大相对边长趋零，每个 $l$ 的维数仍有固定上界。由[全核平方收敛](../harmonic/strong.md#两次正分解)、[纵轴均值和横纵差 (3)](../harmonic/longitudinal.md#同号与异号的区别)，
$$
           \|\mathbb E_{\mu_h} Z Z^{\mathsf T}-K_N\|_{\rm HS}=o(1).
                                                                    \tag{6}
$$
令 $U_l=(I-F_l)Z$。由逐胞的平方和界，
$$
   \lim_l\limsup_R\|\langle U_l,U_l'\rangle\|_2
       =\lim_l\limsup_R
          \|(I-F_l)K_N(I-F_l)\|_{\rm HS}=0 .
$$
按[全部阶余模矩](../harmonic/longitudinal.md#结论)插值，任意固定阶亦趋零。

现在只观察 $F_l$ 内的信号，其余位置取纯噪声，密度等于在 $w$ 的相应子空间上取条件期望。固定 $j$，(5) 左边换成该次对压缩前后密度差的投影范数，平方恰是 (5) 上方等式右边将 $\langle U,U'\rangle^j$ 换为
$$
                 \langle U,U'\rangle^j
                    -(\langle U,U'\rangle-\langle U_l,U_l'\rangle)^j .
$$
因此两次取限后为零，且可用 (4) 对 $x$ 积分。低部也降到 $T$ 不增加误差。再用 (5) 后的余项估计，得完整报告密度与压缩后密度的 $L^1$ 误差在相同次序下趋零。

相应高斯报告也可这样压缩。两份报告协方差均至少为 $I$、至多为 $(1+T)I$，差的 Hilbert–Schmidt 范数趋零，因为
$$
          \|(I-F_l)K_N\|_{\rm HS}^2
             \le\|K_N\|_{\rm HS}\|(I-F_l)K_N(I-F_l)\|_{\rm HS}.
$$
把左边写成 $K_N$ 与 $K_N^{1/2}(I-F_l)K_N^{1/2}$ 的迹内积即得。对两高斯密度作协方差白化，$L^1$ 距离由相对熵开根的常数倍控制，熵为各特征值的 $(\lambda-1-\log\lambda)/2$ 之和，故趋零。

固定 $l$ 比较两种压缩后密度，只须有限维特征函数的收敛。$F_l$ 的任何固定单位列逐点都由 $v$ 的固定倍控制。按[有号磁场的小扰动 (2)](../continuation/response/ising.md#单层与实场)，$F_l Z$ 与 $F_l$ 上的匹配高斯沿任何协方差收敛子列有相同极限。加噪声后密度逐点收敛且质量均为一，故在 $L^1$ 中收敛。这证明完整报告的 $L^1$ 比较。高斯报告密度在某个 $q_2>1$ 的范数下一致有界，直接对角化，用 $\|K_N\|_{\rm HS}=O(1)$ 及 $(q_2-1)T<1$ 即可。插值得 (1) 首式。

## 在所有坐标上同时增加精度

写 $\Lambda=J^{\mathsf T}J$。报告相对纯噪声的熵记为 $D_h(\Lambda)$，相应高斯值记为 $D_{\rm G}(\Lambda)$。增加正交噪声坐标不影响熵，故只需精度矩阵。由 (1) 首式及似然的正矩界，
$$
                  D_h(\Lambda)-D_{\rm G}(\Lambda)=o(1) .            \tag{7}
$$
例如在固定紧区间用 $x\log x$ 的一致连续性，尾部用 $q>1$ 控制。

添一份独立噪声的 $\sqrt s Z+\xi'$，$s>0$。由熵的链式法则及高斯均值平移，
$$
         D_h(\Lambda+s I)-D_h(\Lambda)
                         \ge \frac{s}{2}
                            \mathbb E_{\mu_h}\|\mathbb E_{\mu_h}(Z\mid O)\|^2 .
$$
确实新增报告给定 $O$ 后的熵至少为其均值平方的一半。高斯模型中记
$$
   B=K_N J^{\mathsf T}(I+J K_N J^{\mathsf T})^{-1},\qquad
   K_* = K_N-B J K_N .
$$
其条件均值恰为 $B O$，条件协方差为 $0\preceq K_*\preceq K_N$。故相同增量等于
$$
   \frac s2\mathbb E_{\rm G}\|BO\|^2+
     \frac12\operatorname{tr}\{sK_*-\log(I+sK_*)\}
        \le\frac s2\mathbb E_{\rm G}\|BO\|^2+C s^2 .
$$
由 (7) 先固定 $s$，再使 $s\downarrow0$，得真实条件均值平方的上界为高斯值加 $o(1)$。另一方面 $\|B\|_{\rm HS}\le\sqrt T\|K_N\|_{\rm HS}$。因此由 (6)，$\mathbb E_{\mu_h}\|BO\|^2$ 与 $\mathbb E_{\mu_h}\langle Z,BO\rangle$ 各等于 $\mathbb E_{\rm G}\|BO\|^2+o(1)$。展开平方就得 (1) 次式。

这一步没有要求在增长维数下控制所有方向的逐项误差之和。使用熵增量时真正留下的高斯余量是 $O(s^2\|K_N\|_{\rm HS}^2)$，与协方差的迹无关。
