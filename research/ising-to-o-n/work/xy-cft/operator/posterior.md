# 白表协方差中的条件符号项消失

**条件推导，研究推导待复核。** 取[一轴振幅恢复](axis.md)下的 W，先在有界开集内使用逐点白表。给定完整振幅后，两轴的符号各是一套带实场的 Ising。以下说明，在考察真实白表的后验协方差时，这两套 Ising 的热涨落对 Hilbert–Schmidt 范数都没有极限贡献。所有可能的大特征值都来自振幅本身在报告后的不确定性。这里不需 H，也不比较同一有限图中不同有号场的协方差。

## 两套符号的精确分解

固定 $N$，取有界长方体 $O$ 内的全部格点。沿用 $g_N$，令 $w_i=N^{-3/2}/\sqrt{g_N}$，$T_i=w_i s_i$，读 $Y_i=\sqrt{t_i}T_i+W_i$，其中 $0<c\le t_i\le C$，$W_i$ 独立标准二维高斯。精度可按有限分片取值，格胞化后要求几乎处处收敛。可再给出外部任意资料 $B$，只要求报告噪声仍与真场及 $B$ 独立。记 $\mathcal Y=(Y,B)$，$\mathcal D=(|s_i^1|)_i$ 为全格第一轴振幅。先不作任何投影，写
$$
 \begin{aligned}
        C_N&=\operatorname{Cov}(T\mid\mathcal Y),\\
        K_N&=E[\operatorname{Cov}(T\mid\mathcal D,\mathcal Y)
                                                    \mid\mathcal Y],\\
        M_N&=E[T\mid\mathcal D,\mathcal Y].
 \end{aligned}
$$
若 $B$ 为空，或只是更多位置上的同类逐点报告，则 $\mathcal D,\mathcal Y$ 下的两色符号条件独立，每色在原格上的边强为 $\beta_\chi |s_i^a||s_j^a|$，点场为 $\sqrt{t_i} w_i Y_i^a|s_i^a|$。可先在有限自由图上使用，再按[全格符号的近似](../kelvin/unwire.md)取极限。一般的 $B$ 无需保持这份独立性。

要求 $C_N$ 在格胞正交嵌入到 $L^2(O;\mathbb R^2)$ 后按 Hilbert–Schmidt 范数在概率律上紧。若 $B$ 为空，这由[逐点白表密度与导数](../isolation/likelihood.md#报告律和导数)给出，振幅下界允许在恢复 $T$ 的后验导数时除去 $\sqrt{t_i}$。对更多位置的报告，可先在完整有界区域同样处理再压缩。乘子几乎处处收敛且有一致上界，左右乘只需用其在每个固定向量上的强收敛。则
$$
  \boxed{\qquad
       C_N=\operatorname{Cov}(M_N\mid\mathcal Y)+K_N,\quad
       K_N\succeq0,\quad
       \|K_N\|_{\rm HS}\longrightarrow0\quad\text{依概率}.
         \qquad}                                                   \tag{1}
$$
对于 $B$ 为空的真实白表，收敛还在任一固定的 $L^p$ 中成立。只要总协方差紧，(1) 也允许把 $\mathcal D$ 换成包含 $O$ 内该轴全部振幅的资料。

## 小投影和完整算子

全方差公式给等式及 $0\preceq K_N\preceq C_N$。固定任意 $f\in C_c^\infty(O)$ 及一个颜色，令 $f_N$ 为相应的格胞平均在正交坐标中的向量。由[恢复式 (1)](axis.md#记号与结论)，
$$
         E\langle f_N,K_N f_N\rangle\le C_f/\log N .
$$
把格点值改成格胞平均只多付 $O_f(N^{-2})$ 的均方误差，直接用二点行和。于是每个固定有限维光滑正交投影 $P$ 上的 $\|P K_N P\|_{\rm HS}$ 趋于零。

取这样的投影递增到恒等，令 $Q=I-P$。由正半定及迹对单调性的应用，
$$
    \|QK_N Q\|_{\rm HS}\le\|Q C_N Q\|_{\rm HS},\qquad
    \|P K_N Q\|_{\rm HS}^2
       \le\|P K_N P\|_{\rm HS}\|Q K_N Q\|_{\rm HS}.
$$
第二式是对 $K_N^{1/2} P K_N^{1/2}$ 和 $K_N^{1/2} Q K_N^{1/2}$ 作迹内积。右端尾在紧集上一致小，证得 (1)。若 $B$ 为空，$\|C_N\|_{\rm HS}$ 在固定盒和固定精度上有各个固定矩的一致界，由[补充白表 (2)](../isolation/likelihood.md#各固定组的补充观测)和[条件偶矩](../exit/fock.md#观测和补充读数的交换)即可。因此也可取固定阶矩。

[第一图白表](../isolation/full.md#原格检验)上，先固定球半径、有限个正时刻和有界的平面外截断。权 $a$ 及相对精度在此均有正下界，$\sqrt t\,a$ 可在 $T$ 上作为共同有界乘子。故各时刻可同时用 (1)，包括所有确定空间压缩。按[密度收敛](../isolation/likelihood.md)再放开外截断。这些步骤只用固定几何的概率收敛，不能宣称在增长的球半径上一致。若对 $M_N$ 的协方差有单层或多层所需的矩上界，可沿此极限用 Fatou 传递。

## 给定振幅后无需任何符号开闭

可进一步将 $M_N$ 的每个固定光滑测试替换为[实际的线性恢复式](axis.md#同一份报告反复使用)。具体对有限组窗和任意 $\mathcal Y$，其条件均值的二阶误差仍受 (1) 所用的窗误差上盖，因为恢复式本身读的是已给的 $\mathcal D,\mathcal Y$。由 Cauchy 可把相应有限矩阵中的均值和二阶矩在 $L^1$ 下同时换成这组线性式。若只读 $O$ 内的报告，连续极限上有精确的事件域恒等式
$$
          \sigma(Z|_O,Y|_O)=\sigma(\operatorname{Re}U|_O,Y|_O)
                      \qquad\text{模零集}.
$$
一侧用[二荷由磁场恢复](../integrated.md#从磁场测出二荷)，另一侧用[给出二荷实部后的估计](axis.md#连续的恢复式)。这说明每个有限组磁窗的白表后验都可只用单轴二荷的后验实现。线性恢复式随半径趋零的方向数增长，故这里只在固定有限投影上使用它。没有将其高频噪声误差当成 Hilbert–Schmidt 小量。

在有限原格仍可用 $K_N$ 的小量确切读出一项给定振幅后的损失。取任意依报告选择的单位方向 $e$，用 (1) 和条件 Jensen，
$$
 E\left[\big|\langle e,T-M_N\rangle\big|^2\right]
               \le E\|K_N\|_{\rm op}\longrightarrow0
$$
在上述有一致矩的情形成立。这不允许 $e$ 在选择时额外读取未公开的振幅，也没有给出给定任意指定振幅后的统一界。
