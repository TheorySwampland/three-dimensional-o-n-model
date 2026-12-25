# 补回一根弱臂不产生异块的平方涨落

**研究推导，待复核。** 采用[补回后的平方上界](upper.md)的全部前提，特别是 W、有限 $N\ge3$、两端可积牛顿纪录及磁振幅相合、相对秩一式。$c_s/c_r$ 可趋零。保留两臂、余图、补开后的 FK 表及独立重抽的块符号。固定非负光滑紧支位置窗 $v$。用该页的 $X$ 块 $c$、$S_X^\epsilon,S_{X,\mathrm{diag}}^\epsilon,K_\epsilon,H_\epsilon$ 及 $L_X$。先送偶周期热力学极限及格距，以下把所得联合聚点写作 $\pi$，再送平滑尺度 $\epsilon\downarrow0$。

## 结论

有
$$
 \boxed{\quad
    \lim_{\epsilon\downarrow0}\mathbb E_\pi
              |S_X^\epsilon(v)-S_{X,\mathrm{diag}}^\epsilon(v)|^2=0 .
     \quad}                                                         \tag{1}
$$
故[平方上界 (1)](upper.md#结论)加强为 $0\le R_X\le L_X$。$Y$ 的版本亦同。本页还说明，在联合极限里，$c$ 的磁测度等于被它吸收的全部余图块磁测度之和。这里没有预设 $c$ 本身有正的极限磁质量。

## 在每个小盒中作指数比较

设 $\phi\ge0$ 是固定光滑紧支测试，$v_{l,a}(x)=\phi((x-a)/l)$，$a$ 限在固定紧盒，$0<\epsilon\le l\le1$。定义未选中块的交量
$$
               J_{e,\epsilon}(b)=\alpha\int b(x)
                   u_c(\eta_{\epsilon,x})u_e(\eta_{\epsilon,x})\,dx ,
                          \qquad e\ne c .
$$
令 $b=v_{l,a}$。存在仅依赖固定测试及所在紧区的常数，使
$$
       \mathbb E_\pi\exp\left[
         \frac{c_0}{\sqrt\epsilon\,l^{3/2}}
          \left(K_\epsilon(b)+\max_{e\ne c}J_{e,\epsilon}(b)-L_X(b)\right)
                       \right]\le C .                              \tag{2}
$$
证明中所有符号平均可以先在格点作，再取联合极限。每个固定平滑度只出现有限个窗时，一切辅助变量均可保留相应的联合聚点。下文亦给出所用磁测度点表的紧性。

高斯场上 $D_X(b)-S_X^\epsilon(b)+S_Z^\epsilon(b)$ 的二阶范数至多 $C\sqrt\epsilon\,l^{3/2}$。确实在位置差 $\le C\epsilon$ 的区域用 $G^2$ 及平滑后的同一积分上界。在其余区域，平滑的对称性使核差至多 $C\epsilon^2 |x-y|^{-4}$。积分即得平方上界 $C l^3\epsilon$。二次高斯混沌因而在所列单位有小正指数。由[有号磁腿的不等式 (4)](upper.md#任意固定正参数)，
$$
                 \mathbb E_\pi \exp[-t R_X^\epsilon(b)]\le C ,
                  \qquad t=c_1/(\sqrt\epsilon\, l^{3/2}).
$$
这仍在格距极限以后用。高斯侧的 $X_k X_f$ 只支付固定二阶矩，平衡窗 $k$ 可统一选取。

在指数左边，给定路径、绝对值、两份开边及 $Z$，再给定使 $J_{e,\epsilon}(b)$ 最大的一枚 $e$ 与 $c$ 的符号。最大者不依赖重抽的 $X$ 符号。两个符号相同时，平均其余符号，$S_X^\epsilon(b)$ 变成
$$
            S_{X,\mathrm{diag}}^{q,\epsilon}(b)+K_\epsilon(b)
                                 +\max_e J_{e,\epsilon}(b).
$$
用 Jensen 及两个符号相同的概率 $1/2$。若没有这样的 $e$ 则最大值取零。由 $D_X=D_X^q+L_X$，只需去掉
$$
        S_{X,\mathrm{diag}}^{q,\epsilon}(b)-S_Z^\epsilon(b)-D_X^q(b)
$$
一项。它在同样单位下有双侧小指数，由余图普通磁场及真张量的独立 Wick 极限，再对余图的块符号作一次条件 Jensen 即得。格点到极限时对条件平均的凸函数可先用有界斜率的凸函数逼近，利用固定阶矩的一致可积性，再在极限取上确界。故用 Cauchy 把 $c_1$ 缩小一半即证 (2)。

## 沿路径的管

$L_X$ 是一根三维无限布朗运动的占用，其支撑 $\Gamma$ 为连续路径在有限空间的闭像。这里由[两臂都非空](live.md)及[联合次序](magnet.md#拼接两臂)使用。对任意固定紧盒，半径 $l$ 的管的体积期望为 $O(l)$。事实上至一点距离至多 $C l$ 的命中概率，用三维布朗运动的球外调和函数，从 $f$ 混合后至多为 $C' l$。它也说明在紧盒里离 $\Gamma$ 距离至多 $C l$ 的边长 $l$ 网格立方体数目的均值为 $O(l^{-2})$。

设 $l_0$ 是与 $\epsilon^{3/4}$ 可比的二进数。从边长一的立方体逐级细分至 $l_0$。若一格的固定倍扩大盒与 $\Gamma$ 不交，即停下，称为外格。其余末档格全落在 $C l_0$ 管内。令 $\phi$ 在单位格上不小于一，支在上述固定倍扩大盒内。对全部格子同时使用 (2) 及 Markov 不等式，在概率趋一的事件上，每一外格都有
$$
       K_\epsilon(b)+\max_e J_{e,\epsilon}(b)
                       \le C\sqrt\epsilon\, l^{3/2}\log(1/\epsilon).
$$
因所需格子总数仅 $\epsilon^{-O(1)}$。各档外格数目的期望为 $O(l^{-2})$，这是因为父格的扩大盒必触及 $\Gamma$，首档只需常数。由此在全部外格上，右边总量依概率趋零，
$$
                 C\sqrt\epsilon\log(1/\epsilon)
                              \sum_{l\ge l_0} l^{-1/2}=o(1)
$$
按二进档求和。这里逐格在离路径的距离量级停止很重要。

在剩余的管内处理 $J$。首先
$$
       \sup_{x\in\operatorname{supp} v}
                 u_c(\eta_{\epsilon,x})\le\epsilon^{-1/2-1/32}
                                  \quad\text{以趋一概率}.
$$
取 $O(\epsilon^{-3})$ 个网格中心的正光滑包络，逐片覆盖所用各平滑窗。对其中一个窗 $p$，$u_c(p)^{2j}$ 至多是符号平均后的 $X_p^{2j}$。按[有号磁腿 (2)](upper.md#有号磁腿给正量上界)的相同证明，后者在 $\pi$ 下的期望至多为 $\mathbb E_{\rm G}[X_k X_f X_p^{2j}]=O_j(\epsilon^{-j})$。固定充分大的 $j$ 即得。

未选中的每枚 $e$ 均为余图块。让 $T$ 为收集末档近路格并扩大固定倍的并，足以包含各处平滑窗支撑，限制在一个固定大盒内。可用另一层光滑包络，仍记为 $\mathbf1_T$。给定路径，
$$
         \mathbb E_\pi\left[
              \sum_{e\ne c}u_e(T)^2\ \middle|\ \Gamma\right]
                     \ \le\ C |T|^{5/3}
                                                                    \tag{3}
$$
按包络的支撑体积读。确实格点上先用全部余图块的平方和上控，恰是余图独立符号平均后的磁平方。格距极限中余图磁场与整根可见路径独立，二阶矩为 $G(\mathbf1_T,\mathbf1_T)\lesssim |T|^{5/3}$，在每个中心按半径 $|T|^{1/3}$ 分开即可。随机选窗只需在格距极限以后进行，固定 $\epsilon$ 时有有限个可能的格子并。可选光滑包络在格子并上不小于一、高度有统一上界。对于每个候选的确定窗，格上不等式带任意有界非负路径测试后先取极限，再按条件期望选所需的窗。也可直接保留全部余图块及路径取极限。

以趋一概率有 $|T|\le l_0^{15/16}$，故 (3) 与上面的 $u_c$ 高度界给出剩余管内全部单个 $J$ 的最大值依概率趋零，因为
$$
                  \epsilon^{-1/2-1/32}\,l_0^{(15/16)(5/6)}=o(1).
$$
与外格合用，得
$$
                      \max_{e\ne c} J_{e,\epsilon}(v)
                                  \longrightarrow0\quad\text{依概率}.
                                                                    \tag{4}
$$

## 异块项没有剩余方差

在 $b=v$ 固定时还可对 $H_\epsilon$ 作完整的指数比较。确实给定除 $X$ 符号外的资料，$S_X^\epsilon-S_{X,\mathrm{diag}}^\epsilon$ 在块符号上的二次项系数全非负。对正参数的指数取符号平均时，保留 $H_\epsilon$ 的全部边并删掉未选中块之间的边只会减小结果。由上面 (2) 的证明得到
$$
       \mathbb E_\pi\exp\big[t(K_\epsilon(v)+H_\epsilon(v)-L_X(v))\big]
                               \le C,\qquad t=c_0/\sqrt\epsilon .
$$
因在符号平均下 $H_\epsilon$ 与其相反数同律，且 $K_\epsilon\ge0$，可知 $|H_\epsilon(v)|$ 有一致的所有固定高矩，任何极限都满足 $|H(v)|\le L_X(v)$。后者也由[补开后的符号式](upper.md#余图和补开后的符号)得到。

给定各系数后，$\sigma_c\sigma_e$ 为独立等概符号。故其方差
$$
                           B_\epsilon=\sum_{e\ne c}J_{e,\epsilon}(v)^2
$$
有一致的固定高矩。若沿子列 $B_\epsilon$ 联合趋于 $B$，由 (4)，极限的 $H$ 给定 $B,L_X$ 后为方差 $B$ 的中心正态。确实条件特征函数为 $\prod_e\cos(t J_{e,\epsilon})$，在最大系数趋零、平方和紧时与 $\exp(-t^2 B_\epsilon/2)$ 的差依概率趋零。因此 $|H|\le L_X<\infty$ 强迫 $B=0$。用一致可积性，$H_\epsilon\to0$ 于二阶。仅在未选中块之间的平方涨落已由[余图部分](upper.md#余图和补开后的符号)控制，这就证明了 (1)。

## 合并没有额外的磁质量

说明所用点表的取限。固定一个紧盒，取光滑大窗 $p$ 在该盒及小邻域有正底。按余图块的 $\tilde u_j(p)$ 递减排序，给每一块保留是否被吸收进 $c$ 的指示 $a_j$，及其余图正测度 $\tilde u_j$。磁平方和的全部固定阶矩由余图磁矩及条件 Jensen 控制，$u_c(p)$ 用上节前的符号上界即可。因此有逐项及 $u_c$ 的联合紧性。余图平方和没有小块尘部，
$$
              \lim_{\delta\downarrow0}\limsup_r
                  \int_\pi\sum_{\tilde u_j(p)\le\delta}
                                            \tilde u_j(p)^2=0 .
$$
用[余图点表恢复](../replica/marked.md#协方差的绝对误差)末段的平方论证即可，这一步不需三分量的格条件。具体地，给每个 $\tilde u_jp$ 作宽度 $\eta$ 的平滑，异块内积平方和在 $\eta\downarrow0$ 时趋零，因[余图 Wick 平方误差](upper.md#余图和补开后的符号)给定绝对值和开边后改成符号方差，上盖一张正窗即可。小块的同块项至多为 $C_\eta\delta^2\sum_j\tilde u_j(p)^2$。对小块平方和的平方，用固定盒上每两枚平滑位置的内积平方和作上界，见[卷积 Cauchy](../reconnect/sign.md#任意小团簇的总贡献)。先格距、再 $\delta$、最后 $\eta$，即得。上述论证也给出固定平滑度时平方和及所有异块项的取限，只须先取有限个编号，再去尾。对于 $\max_e J_{e,\epsilon}$，尾部由小块质量乘 $u_c(p)$ 的固定倍数控制。

在极限中
$$
           \xi=u_c-\sum_j a_j\tilde u_j\ge0
$$
是正测度，因补回振幅只会增加。由上面的余图平方和取限，对每个固定 $\epsilon$，
$$
       K_\epsilon(v)=\frac\alpha2\int v(x)
          \left[u_c(\eta_{\epsilon,x})^2
                           -\sum_j a_j\tilde u_j(\eta_{\epsilon,x})^2\right]dx
                 \ge \frac\alpha2\int v(x)\xi(\eta_{\epsilon,x})^2\,dx .
$$
$K_\epsilon(v)$ 有统一一次矩并且极限不超过 $L_X(v)$。在保留 $\xi,L_X$ 的联合极限里，这给
$$
                      \frac\alpha2\,\xi(x)^2 dx\le L_X(dx).
$$
具体可取收敛实现，使 $\xi$ 弱收敛，$K_\epsilon$ 的测试在稠密族同时收敛。每个内盒中卷积密度有有界的二阶范数，其分布极限就是 $\xi$，由弱下半连续性证得 $\xi$ 有局部二阶密度并满足该式。三维布朗路径的像体积为零，故 $\xi=0$。穷竭紧盒即可。此结论不排除许多不同尺度的被吸收块在二次读数上仍有总的交量。
