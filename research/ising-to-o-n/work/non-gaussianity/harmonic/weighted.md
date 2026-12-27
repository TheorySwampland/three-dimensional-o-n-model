# 给定报告后的全阶 Wick 矩与附加二次权

**研究推导，待复核。** [整盒报告的固定阶结论](../matched/adaptive.md)与[可积纪录的共同半径](../fock/series.md)在此合用。宽二荷纪录下，先在每份历史处按匹配高斯回归重新取中心和协方差。可再保留一个二次权，其中允许初图协方差本身，尽管其平方迹可能无界。

## 结论

用[匹配似然幂](renyi.md#结论)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点及指定周期热力学极限，$3/2<\rho<2$ 二荷宽纪录。$U$ 是固定倍数盒上全部实色的 $\sqrt{2/(R^3g_R)}\,s_i$，$A=\mathbb E UU^{\mathsf T}$。取任意总精度至多为 $TI$ 的有限步自适应线性试验，$T<\infty$ 固定。允许先给距盒至少 $bR$ 的真面及外半空间自旋，$b>0$ 固定。

以 $P,Q$ 分别表示真实模型、引文 $Q^*$ 的匹配高斯模型。全部资料记为 $\mathcal F$，含已给真面。参考信号给定真面资料后服从 $\mathcal N(m_0,C)$，其中
$$
        m_0=\mathbb E_P[U\mid\mathcal H],\qquad
        C=A-B_0,\qquad B_0=\mathbb E_P m_0m_0^{\mathsf T}.
$$
无预给真面时 $m_0=0,\ C=A$。给定 $\mathcal F$ 后，参考信号的高斯后验为 $\mathcal N(m,H)$。在两种律中都按**同一记录**取这份 $m,H$，写 $X=U-m$，
$$
          V_D(X)=X^{\mathsf T}D X-\operatorname{tr}(D H).
$$
实或复矩阵按双线性使用。任取可看完整记录的复数 $a$、复向量 $v$ 和复对称矩阵 $D$，令
$$
 \begin{gathered}
     \Psi(X)=v^{\mathsf T} X+a V_A(X)+V_D(X),
      \qquad \|v\|+|a|+\|D\|_{\rm HS}\le d,\\
     C_k^P=\mathbb E_P[e^{\Psi(X)}{:}X^{\otimes k}{:}_H
                                      \mid\mathcal F],\qquad
     C_k^Q=\mathbb E_Q[e^{\Psi(X)}{:}X^{\otimes k}{:}_H
                                      \mid\mathcal F],\\
               \|C\|_r^2=\sum_{k\ge0}\frac{r^k}{k!}
                                           \|C_k\|_{\rm HS}^2 .
 \end{gathered}
$$
对每个固定 $1\le p<\infty$，存在 $d,r>0$，使
$$
       \boxed{\qquad
           \mathbb E_P(\|C^P\|_r^p+\|C^Q\|_r^p)\le C_{p,T,b}.
         \qquad}                                                    \tag{1}
$$
若另有自身方差归一的磁场 Wick 反设 W，同样的 $d,r$ 可取到使
$$
       \boxed{\qquad
           \mathbb E_P\|C^P-C^Q\|_r^p\longrightarrow0 .
        \qquad}                                                     \tag{2}
$$
全部对上述试验和记录选择一致。不给附加权时 $C_k^Q=0$ 于 $k\ge1$。半径可以依赖 $p,T,b$。原纪录的条件始终是对初图的要求，没有在后验中另行假定二点上界。

## 两种可直接观测的项

真实和参考记录在任意固定总精度下满足[似然正矩 (2)](renyi.md#结论)，故任意新读数在参考下的 $L^{q}$ 界可按 Hölder 传给真实律，指数改小一个固定比例。此处只用于依赖**记录**的函数。特别在 $\mathcal F$ 以后加读 $Y=U+Z$，$Z$ 为独立新标准高斯。参考律下
$$
              Y-m\mid\mathcal F\ \sim\ \mathcal N(0,I+H),
                       \qquad H\preceq C\preceq A .
$$
$\|A\|_{\rm op}\le C_1$，$\operatorname{tr} A^3\le C_1$，见[矩阵与高斯项](overlap.md#矩阵与高斯项)。将 $X$ 换成 $Y-m$，将二次式中的 $H$ 换成 $I+H$，便得到 $v^{\mathsf T}X,V_D(X)$ 的无偏读数。$\|v\|+\|D\|_{\rm HS}\le1$ 时，它们在参考下有一致的小指数矩。这直接由高斯积分得到，复数取实部和虚部。由似然比较及对新噪声的 Jensen，两项本身在两种律下都有一致的小指数矩。

## 初图磁核的短距部分

取 $0<\eta<\min(1,2-\rho)$。对 $0<\delta\le1$ 令
$$
   \psi_\delta(x,y)=\prod_{j=1}^3
                       (1-|x_j-y_j|/(\delta R))_+,\qquad
   F_{xa,yc}=A_{xa,yc}\psi_\delta(x,y),\qquad D_\delta=A-F .
$$
$\psi_\delta$ 是平移小盒的归一交体积，故 $F\succeq0$。有
$$
       \|D_\delta\|_{\rm HS}\le C_\delta,\qquad
       \|F\|_{S_3}\le C\delta^\eta .                                \tag{3}
$$
第一式在同点为零，其余用 $1-\psi_\delta\lesssim_\delta |x-y|/R$ 后求平方。第二式用 $F$ 逐项由 $C\delta^\eta R^{-3}K_{\rho+\eta}$ 支配，$K_{\rho+\eta}$ 是[内部收缩](contraction.md)中把幂改为 $\rho+\eta$ 的核。求三次迹即可。此处 $R\ge\delta^{-1}$，后面先令 $R$ 趋于无穷。另可取 $F=A$ 并把 (3) 的第二式及以下估计中的 $\delta^\eta$ 改成一。

置 $W_F(U)=U^{\mathsf T}F U-\operatorname{tr}(FA)$。有
$$
              \mathbb E_P\exp(c\,\delta^{-\eta}|W_F(U)|)\le C .
                                                                    \tag{4}
$$
给出证明。先将 $F$ 除以 $\delta^\eta$，仍写 $F$。对小的正负 $z$，用[高斯 Wick 展开 (6)](overlap.md#展开独立层的-wick-排序)的单层版本，取 $S=2zF$。补偿后的高斯因子
$$
       e^{-z\operatorname{tr}(FA)}
                            \det(I-2zAF)^{-1/2}
$$
一致有界，因为对数级数只剩至少四条边的迹。$S(I-AS)^{-1}$ 逐项由 $C |z| R^{-3}K_{\rho+\eta}$ 支配。第 $j$ 项只含 $j$ 次内部收缩，按[内部收缩 (1)](contraction.md#结论)至多为 $(C|z|)^j\sqrt{(2j)!}/(2^j j!)$，可求和，得到 (4)。这是原始无条件信号的估计。

## 自适应中心的代价

设 $\Theta$ 为试验的实际精度阵。高斯回归给
$$
  0\preceq C-H\preceq C\Theta C\preceq T C^2,\qquad
                  0\le\operatorname{tr}(F(A-H))\le C_{T,b}\delta^\eta .
                                                                    \tag{5}
$$
后式用 $\operatorname{tr}B_0\lesssim b^{-\rho}$、(3) 及 Schatten Hölder。参考下 $m-m_0$ 给定预先资料后有
$$
        \mathbb E_Q[e^{u^{\mathsf T}(m-m_0)}\mid\mathcal H]
                              \le e^{T u^{\mathsf T} C^2 u/2}
$$
于每个确定实向量 $u$。确实对给定预先资料的高斯信号先按 $\mathcal F$ 取条件期望，便有把左端指数再减 $u^{\mathsf T}(C-H)u/2$ 后期望恰为一的等式。与标准高斯向量作线性化，$\delta^{-\eta}\operatorname{tr}(F C^2)$ 一致有界，由[预给真面的指数矩 (10)](renyi.md#逆矩与真面预测)并用 $\|F\|\le C\delta^\eta$ 得
$$
                    \mathbb E_Q e^{c_{T,b}\delta^{-\eta} m^{\mathsf T} F m}
                                      \le C_{T,b}.
$$
这也是记录函数，故可传到 $P$。在 $Q$ 下给定记录，
$m^{\mathsf T}F(Y-m)$ 的方差至多
$C\|F\|_{\rm op}\,m^{\mathsf T}F m$。同样由似然比较及去噪 Jensen，$\delta^{-\eta}m^{\mathsf T} F X$ 在 $P$ 下有小指数矩。代入
$$
       V_F(X)=W_F(U)-2m^{\mathsf T}F X-m^{\mathsf T}F m
                                     +\operatorname{tr} F(A-H),
$$
得到
$$
         \mathbb E_P e^{c_{T,b}\delta^{-\eta}|V_F(X)|}\le C_{T,b}. \tag{6}
$$
在 $Q$ 下，(6) 直接在每份后验中成立，因为
$\|H^{1/2} F H^{1/2}\|_{\rm HS}
   \le \|H^{1/2}F H^{1/2}\|_{S_{3/2}}
   \le \|H\|_{S_3}\|F\|_{S_3}$。
特别 $V_A(X)$ 有共同的小指数矩，且可用可直接观测的 $V_{D_\delta}(X)$ 在两种律的任意固定阶范数下一致逼近。所有这些论证未付出 $\operatorname{tr}A^2$ 的代价。

## 全阶尾

将 (1) 所需的 $p$ 先增大到 $\max(2,2p)$，适当减小 $d$。取 $\mathcal F$ 可测的 $k$ 阶单位张量 $W$，用上面的新读数
$$
              J_k=\langle W,{:}(Y-m)^{\otimes k}{:}_{I+H}\rangle .
$$
由[高斯超收缩](../fock/series.md#高斯平滑)及给定记录的协方差界，在参考下给定记录的任意 $q\ge2$ 次范数至多 $(Cq)^{k/2}\sqrt{k!}$。在真实下用 $T+1$ 精度处的似然比较，任意固定 $q$ 次范数至多 $C_{q,T,b}^{k+1}\sqrt{k!}$。新噪声积分送 $J_k$ 到 $W$ 与相应 Wick 张量的收缩。用 $C_k^P$ 自身的单位方向测试，条件 Jensen、Hölder 和 (6) 得
$$
           \left\|\,\|C_k^P\|_{\rm HS}\,\right\|_{L^p(P)}
                       \le C_{p,T,b}^{k+1}\sqrt{k!}.
$$
参考的 $C_k^Q$ 逐份记录有同样的确定性界，直接用条件高斯。取充分小 $r$，按几何级数求和得到 (1)，也得所增大指数下的统一尾。

## 固定阶比较

假设 W。对每个固定 $k$，允许 $W$ 随记录变化，比较 $e^{\Psi(X)} J_k$ 在真实及参考下的期望。先用 $V_{D_\delta}(X)$ 代替 $V_A(X)$。在两种律下，误差由 (6)、Cauchy 及指数差的积分公式一致控制为 $O_{k,T,b}(\delta^\eta)$。这里的指数矩来自未截断项及误差本身，$d$ 可在 $\delta$ 之前选择。再把替换后的指数按固定次数截断，误差由同一指数余量控制。

给定替换及次数，每个幂因子都使用一份独立新噪声的 $U+Z_j$ 作无偏估计，$J_k$ 仍单用原来的一份。给定信号及报告记录后独立，故乘积的条件均值正是要比较的多项式乘该 Wick 读数。估计量全是记录函数，所增加的总精度是固定常数。由 $\|D_\delta\|_{\rm HS}\le C_\delta$，它们在参考律下有任意固定阶的一致矩界，故也在真实律下有此界。用[匹配总变差或似然幂收敛](renyi.md#结论)，两个期望之差趋零。按原顺序撤去次数截断及 $\delta$ 即得
$$
               \mathbb E_P\langle W,C_k^P\rangle
                     -\mathbb E_Q\langle W,C_k^Q\rangle\to0 .
$$
右侧参考项的被积函数逐份有界，因此可将其记录律换成真实律。取 $C_k^P-C_k^Q$ 的共轭单位方向，得差的一阶范数趋零，再由前节高阶界和共同几何尾得到 (2)。若要在参考记录律下使用 (1)–(2)，先提高真实律中的指数，再用[逆似然矩](renyi.md#逆矩与真面预测)，按需把 $r,d$ 缩小即可。
