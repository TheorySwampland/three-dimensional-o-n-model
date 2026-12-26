# 共用外部资料的磁点分子

**研究推导，待复核。** 准备在连续白噪声报告上作空间积分。这里保留高斯参考测度的分子，把已经给定的外侧报告保持不变。由于分母不随插入位置改变，后续可以在同一高斯空间内先对邻近的插入求和。

## 一只固定小球

取[满球预测](filled.md#结论)中的共形场、标准柱曲率及 $1<2\Delta<3/2$，仍有 $\alpha=3/2-\Delta>\Delta$。取有限白噪声格胞表 $W_i=m_i+\xi_i$，其中每个 $i$ 还注明颜色 $a_i$，
$$
        m_i=\Phi^{a_i}(h_i),\qquad h_i=d^{-3/2}\mathbf1_{C_i},
$$
$C_i$ 是边长 $d$ 的立方格胞，$\xi$ 为独立标准高斯。可只留某个有界盒内的格胞。取 $d\le1/100$，中心在 $B_{1/2}$ 内者称为 $I$，令 $\mathscr V$ 为其余报告和 $B_1^c$ 的真磁场。以下只用球心附近 $|x|\le1/16$ 的测试。记 $y$ 为与 $I$ 等维的标准高斯变量，$\gamma$ 为参考律。取任意固定 $\rho\ge1$，对 $J\subset I$ 写
$$
    L_J(F)(y)=\mathbb E\!\left[
         F\exp\big(\rho\,y_J\cdot m_J-\rho^2|m_J|^2/2\big)
                                              \mid\mathscr V\right],
                   \qquad L=L_I .
$$
对向量或标量 $Q=Q(\mathscr V,y)$，约定
$$
         \|Q\|_*=\left(\mathbb E\left[H_0^2
                         \int |Q(\mathscr V,y)|^2d\gamma(y)\right]\right)^{1/2}.
$$
$H_0\ge1$ 为任意固定幂次的全内侧放大精度下条件密度二阶矩，只依赖 $\mathscr V$。

记 $K$ 为如下条件密度二阶矩，取两份给定 $\mathscr V$ 的独立样本，
$$
           K=\mathbb E\left[e^{\sum c_i m_i m_i'}\mid\mathscr V\right],
   \qquad 0\le c_i\le C(1+r^{-2\alpha}\mathbf1_{|x_i-x|<C' r}),
                      \quad r\ge d,\quad i\in I.
$$
对所有固定 $p$ 有 $\mathbb E K^p\le C_p$，对 $H_0$ 亦然。这是[内端增幅的外部余量](rim.md#一层概率上盖)中 (2) 第一式的无条件版本。这里只用[比原表剂量更大的 Fock 界](../exit/taper.md#任意形状的一条余量)，不需要对内端二阶测试作平方倾斜。为与前页直接一致，也可以在固定 $d$ 后将外侧全部细分，再取关于分片宽度的上极限。投影回原表时，只用最终真实二阶范数的上界。局部增幅球允许平移至任一上述 $x$，因为与 $B_1^c$ 仍有固定正距。

以下取固定 $p>2$，所有测试可取 Hilbert 空间值。对给定 $\mathscr V$ 时与噪声 $\xi_I$ 无关的真读数有
$$
       \|L_J(F)\|_{2,\gamma}
                \le K^{1/4}\mathbb E[|F|^2\mid\mathscr V]^{1/2},
          \qquad \|L_J(F)\|_*\le C_p\|F\|_p ,                       \tag{1}
$$
$K$ 的精度为 $2\rho^2$，未使用坐标取零。首式在两样本上用 Cauchy。即使其中一批信号增幅 $r^{-\alpha}$，只要其中心均在 $B_{C' r}(x)$ 内，第二式仍成立。

## 扣掉最低奇层

设 $F$ 是支于单位球的奇测试，其径向投影在磁层为零。写 $F_{a,x}$ 为归一伸缩平移。存在 $\eta>0$ 使
$$
          \sup_{J\subset I}\|L_J(F_{a,x})\|_*
                       \le C_p a^{\Delta+\eta}\|F\|_p
                        \quad(0<a<1/32).                            \tag{2}
$$
先假设 $d\le a$。按[最近 Hermite 壳](filled.md#先消去整个低带)的同一分组，从中心 $x$ 开始用二进半径 $r$，最内层 $r\asymp a$，外端截到小固定半径。设 $[F]$ 的能量至少 $\sigma>\Delta$，由[最低奇层](../stress/fusion.md#只假定共形子列时)及[有限带秩](../stress/volume.md)可统一取到。最近坐标落在 $[r,2r)$ 的部分，用真外部 $B_{r/2}(x)^c$ 上的条件期望 $G_r$ 代替 $F_{a,x}$，有
$$
            \|G_r\|_2\le C(a/r)^\sigma\|F\|_2,\qquad
            \|G_r\|_p\le\|F\|_p.
$$
最内层取 $F_{a,x}$ 自身。按 (1) 增幅本壳 $r^{-\alpha}$，用高斯平均撤回，得上界 $C r^\alpha(a/r)^{\sigma-\epsilon}\|F\|_p$，$\epsilon>0$ 任小。这里第二个因子是用 (1) 的首式，$H_0,K$ 的任意固定矩与 $G_r$ 的二阶及 $p$ 阶之间插值得到。最外面不出现近坐标的部分只用固定半径的 $G_r$。取 $\Delta+\eta<\min(\alpha,\sigma-\epsilon)$ 即得 (2)。

若 $d>a$，将 $I$ 中每格再等分成同数小格，使宽度降到 $a$ 以下。在高斯参考中，条件于小格的归一和，细表的 $L$ 恰给粗表的 $L$，故不增二阶范数。$\mathscr V,H_0$ 保持固定。小格的 $K$ 界仍然一致，如需相同宽度，可将 $\mathscr V$ 中的外表也相应细分，再由后验 Fock 范数对给定资料的条件 Jensen 回到原来的 $\mathscr V$。因此 (2) 对任意 $a,d$ 的相对大小成立。

## 磁点

取光滑实概率窗 $\varphi$ 支于单位球，令 $P^j=\Phi^j(\varphi)$，$j=1,2$。二点常数以一归一，$[P^j]$ 的磁层投影是第 $j$ 枚单位基。存在 $B_j(x)=B_j(x;\mathscr V,y)$ 使
$$
 \begin{aligned}
       \|a^{-\Delta} L(P^j_{a,x})-B_j(x)\|_*&\le C a^\eta,\\
             \|B_j(x)\|_*&\le C,\\
       \|B_j(x)-B_j(x')\|_*&\le C |x-x'|^\delta
 \end{aligned}                                                      \tag{3}
$$
对某个 $\delta>0$ 一致成立。首两式用 (2) 比较相邻倍率 $a$ 和 $u a$，$1/2\le u\le1$，二者消去最低磁层后按几何和取极限。换 $P^j$ 亦同。末式取 $a=|x-x'|^{1/(1+\Delta+\eta)}$，在近似中用 (1) 及光滑窗的平移导数界 $C a^{-1-\Delta}$。

对支于 $B_{1/16}$ 的任意 $L^2$ 函数 $\psi$，
$$
                  \int\psi(x)B_j(x)\,dx=L(\Phi^j(\psi)).
                                                                    \tag{4}
$$
只须在第一式近似中先积分。磁窗在 $L^2$ 中收敛，用二点核在固定球可积及 Wick 界，磁读数在任意固定阶矩收敛，(1) 即可传递。

还需一个去孔版本。若 $r\ge d$ 足够小，$J$ 为 $I$ 中中心距 $x$ 至少 $C_0 r$ 的坐标，$C_0$ 是固定常数，则
$$
       \|(4r)^{-\Delta} L_J(P^j_{4r,x})-B_j(x)\|_*
                                 \le C r^\eta .                     \tag{5}
$$
只须将删去坐标的信号先放大 $r^{-\alpha}$，由 (1) 及该组至少出现一次的 Hermite 投影，无孔与有孔分子之差至多 $C r^\alpha$。因 $\eta<\alpha-\Delta$，合并 (3) 即得。
