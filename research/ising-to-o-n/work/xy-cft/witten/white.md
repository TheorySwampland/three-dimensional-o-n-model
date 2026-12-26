# 白噪声报告下完整两色条件矩的对角极限

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设 W、H。磁场取实分量二点为
$$
                E[\Phi^a(x)\Phi^b(y)]=\delta_{ab}|x-y|^{-q},
            \qquad q=2\Delta,\qquad \alpha=D_2-q>0 .
$$
沿用[原格近对率](rate.md)。本页对有场的两个点只读条件矩核，无须真场有点值。报告不必齐次或旋转对称。

## 观测

取任意 $\rho>0$，$A(x):\mathbb R^2\to\mathbb R^m$ 为可测实矩阵表，
$$
      \|A(x)\|_{\rm op}\le C_0\rho^{\Delta-3/2}.
$$
取独立标准 $m$ 色白噪声 $W_0$，给出报告
$$
                     Y(f)=\Phi(A^{\mathsf T}f)+W_0(f)
$$
的全部紧支光滑测试。这里信号作用在 $L^2$ 紧支测试上，因 $q<3$，在固定紧域中二点卷积有界，故按二阶连续延拓即可。允许任意掩膜，亦可只读上述记录的子资料。取任意开集 $D$，还可同时给出支在 $D$ 外的全部光滑磁窗。以 $\mathcal Y$ 记最终资料。

在 $D_\rho=\{x:\operatorname{dist}_\infty(x,D^c)>2\rho\}$ 上记
$$
      m_a(x)=E[\Phi^a(x)\mid\mathcal Y],\qquad
      H_{ab}(x,y)=E[\Phi^a(x)\Phi^b(y)\mid\mathcal Y]
                                     -\delta_{ab}|x-y|^{-q}.
$$
均在测试后理解。取 $D$ 为全空间则只有白报告。

**结论。** 上述两者都有可测函数版本，其中 $H$ 只在 $x,y\in D_\rho,\ |x-y|_\infty<\rho$ 上讨论。几乎处处有
$$
 \boxed{\qquad
       \|m_a(x)\|_p\le C_p\rho^{-\Delta},\qquad
       \|H_{ab}(x,y)\|_p\le
                 C_p\rho^{-q}\big(|x-y|_\infty/\rho\big)^\alpha ,
                    \qquad 1\le p<\infty .
 \qquad}                                                            \tag{1}
$$
常数与 $D,\rho$ 及掩膜无关。因此在 $\mathcal Y$ 的后验协方差核中，从无场主项扣去 $m_a(x)m_b(y)$ 即可达到 (1) 的误差。此处没有声称几乎每份记录上的一致点态 Hölder 估计。

例如 $f,g$ 是支在 $D_\rho$ 中同一半径 $s<\rho/2$ 盒内的测试，$\|f\|_1,\|g\|_1\le1$，可取有号。令 $X=s^\Delta\Phi^a(f),\ V=s^\Delta\Phi^b(g)$，则
$$
                  \|E[X V\mid\mathcal Y]-E[X V]\|_p
                               \le C_p (s/\rho)^{D_2}.              \tag{2}
$$
这里用的是整个二次读数预测的费用。仅对预测均值乘积用单根界只能直接得到 $2\Delta$ 次。

## 用原格实现白报告

在格距 $N^{-1}$ 上取格胞常值场
$$
        \Phi_N(x)=s_{[Nx]}/a_N,\qquad
                 a_N^2=\tfrac12 G(N e_1)
$$
并用同一白噪声定义 $Y_N(f)=\Phi_N(A^{\mathsf T} f)+W_0(f)$。取 $r=\lfloor\rho N\rfloor$。每格胞投到两列 $\mathbf1_{\rm 格胞} A$ 的像，即至多二个信号方向，所用矩阵算子范数至多
$$
             C_0 N^{-3/2}\rho^{\Delta-3/2}/a_N
                            \le C \chi_r^{-1/2}.
$$

最后一步由正规变化，对每个固定 $\rho$ 在充分大 $N$ 上成立，$C$ 与 $\rho$ 无关。各格胞方向正交，余下方向只有独立噪声。任意有限组 $Y_N(f)$ 可由这一张原格报告和独立随机化产生。

取有限组报告和外磁窗。格点上可把 $D$ 内部交一只足够大的有限盒，略去触及 $D^c$ 的格胞，使点 $(x,y)$ 对应的格点在所用紧集上始终有半径 $r$ 的内部余量。将余下格点的真角及独立噪声一并给出，必能生成已选的全部资料。因此[单根 (1)](wick.md#结论)及[近对 (1)](rate.md#结论)适用于所给的任何有限资料。特别对上述区域中各固定 $x\ne y$，以 $\mathcal Y_N^0$ 表这组资料，有
$$
 \limsup_N\left\|
      E[\Phi_N^a(x)\Phi_N^b(y)\mid\mathcal Y_N^0]
                    -E[\Phi_N^a(x)\Phi_N^b(y)]\right\|_p
       \le C_p\rho^{-q}(|x-y|_\infty/\rho)^\alpha .
$$
在对角附近用[全部格距的正幂界](posterior.md#真实条件矩)给一致上界 $C_p\rho^{-q}$。此处 $g_r^2/a_N^2\asymp\rho^{-q}$，充分大 $N$ 时比较常数可取为固定数。

## 先测试再取函数版本

令 $u(x,y)$ 是有限个紧支光滑测试张量积的和，支在 (1) 的近对开集。对上述有限资料取有界连续函数 $B$，原格对应量为 $B_N$。先在 $x,y$ 上积分，再令 $N\to\infty$。由 Hölder 及上一节上极限，对 $1<p<\infty$ 和共轭指数 $p'$ 有
$$
 \left|E\left[B\left\{
   (\Phi^a\otimes\Phi^b)(u)
       -E[(\Phi^a\otimes\Phi^b)(u)]\right\}\right]\right|
      \le C_p \|B\|_{p'}\rho^{-q}
                  \iint |u(x,y)|(|x-y|_\infty/\rho)^\alpha\,dxdy .
                                                                    \tag{3}
$$
确实 W 给出各光滑窗的联合收敛，Wick 给出测试后的一致可积性。报告中用到的 $A^{\mathsf T} f$ 可在固定紧域按 $L^2$ 逼近。对此，原格二点算子的行和按紧域内的 $\chi_{C N}/(N^3 a_N^2)$ 一致有界，足够传递所需联合律。单根同理。

有界连续柱函数在资料的 $L^{p'}$ 中稠密。故 (3) 给从加权 $L^1$ 到 $L^p(\mathcal Y)$ 的有界线性算子。具体地，在近对开集内对紧支矩形上的测试作逼近，得到 $L^p$ 值测度，其变差由右侧权乘 Lebesgue 测度上盖。由 $L^p$ 的 Radon–Nikodym 性质得到相应的可测核，逐点范数满足 (1)。也可在可数稠密的对偶单球上取共同零测集后逐点作对偶延拓。

取整数 $p\ge2$，按一致性共享同一版本，其余阶数由 Hölder 得到。各紧支光滑的二点测试都可在近对开集中的有限矩形覆盖内用张量积逼近，故此核代表整个条件二点分布，不仅是互离的两根。单根取函数版本用同一论证。将 (1) 用于 $f\otimes g$ 即得 (2)。
