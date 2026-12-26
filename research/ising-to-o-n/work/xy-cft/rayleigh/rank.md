# 按秩控制缺失误差与有限张附加读数

**条件定理，研究推导待复核。** 沿用[删去任意有限维方向](omit.md)的 W、两色白报告 $Y=\sqrt t\,\Phi+G$ 和 $q=2\Delta\in(1,3/2)$。改用线性最小二乘填补后再作一次三次校正。误差在每个尺度上的总二阶费用只用到一次秩。下文在 $\mathbb R^d$ 上一律用欧氏范数。

## 结论

以 $t^{-1/(3-q)}$ 为长度单位，取边长在 $[1,2]$ 的规则立方格，令 $D$ 是其中任意有限组胞的并。特别允许只保留沿几组平行板的胞，板间及外边界均无须给资料。对任意预定 $d$ 维子空间 $E\subset L^2(D;\mathbb R^2)$，给出正交补上的白报告 $\mathcal A$。有
$$
 \boxed{\quad
   \left\|Y_E-E[Y_E\mid\mathcal A]\right\|_{L^p(\ell^2)}
       +\left\|\sqrt t\,\Phi_E-E[\sqrt t\,\Phi_E\mid\mathcal A]\right\|_{L^p(\ell^2)}
         \le C_p d^\alpha,\qquad
                 \alpha=\frac{3+q}{4q}<1 ,
 \quad}                                                            \tag{1}
$$
$1\le p<\infty$，$d\ge1$。整座立方体可等分到上述尺度，小于一时用二点行和直接得 $C_p\sqrt d$。

还有以下有限版本。固定 $p$，在每胞每色预先指定一张有限表，只用胞内固定光滑窗与常量窗。任取包含这些窗及 $E$ 的确定闭子空间 $\mathcal H\subset L^2(D;\mathbb R^2)$。将 $\mathcal A$ 改为只读 $\mathcal H\ominus E$ 后仍有 (1)。有一枚只用这部分报告的至多三次预测器达到相同上界。给定一组原始有限窗时，可先添上该表，再在扩大的空间中删去任意 $d$ 维。这里没有直接删去附加表。

## 线性预测的误差分解

先按伸缩换为 $t=1$。采用[局部三次读数](omit.md#局部三次读数)中与所求 $p$ 对应的固定模板，以及[整套测试](omit.md#同时恢复所有缺坐标)
$$
             T_h=Y(h_1)+\sum_{x,c}\langle h^c,k_x\rangle T_{x,c} .
$$
有限表包括 $T_{x,c}$ 中全部窗与每胞两色的常量窗。$h\in E$ 时 $h_1\in\mathcal H$。有 $\|T_h\|_p\le C_p\|h\|_2$ 及 $E\partial_u T_h=\langle h,M u\rangle$，$M\ge c I$。可先把 $p$ 提到不小于二的偶数。

以 $\iota:\mathbb R^d\to E$ 表一组选定的正交归一基。记 $a^\circ$ 为 $Y_E$ 对所有未删报告的**线性**最小二乘预测，$\xi^\circ=Y_E-a^\circ$。这里的线性张成取随机变量二阶闭包。由二点行和及独立高斯，固定 $D$ 上报告的二阶范数与窗的 $L^2$ 范数等价，故每个线性预测本身是一枚确定窗的报告。令
$$
             \widetilde Y=Y-\iota \xi^\circ .
$$
在 $\mathcal H$ 上可只由未删表读取 $\widetilde Y$。记 $\Pi$ 为随机变量 $L^2$ 中到 $\xi^\circ$ 的 $d$ 个分量所张成空间的正交投影。取一枚出现在模板中的窗 $g$，置 $U_x=Y(g_x)$，在 $D$ 上有
$$
              \delta_x=U_x-\widetilde Y(g_x)=\Pi U_x .
$$
确实 $Y(g_x)$ 可分解为未删表上的线性项与 $\langle\iota^*g_x,Y_E\rangle$，未删表同 $\xi^\circ$ 正交。为估计 $\delta$，把 $g_x,U_x$ 延至全空间每一胞，白噪声独立延拓。仍定义 $\delta_x=\Pi U_x$，并未读取 $D$ 以外的新资料。

对 $r=1,2,4,\ldots$，令 $A_r$ 为用每座对齐的 $r^3$ 胞立方块的均值代替原数列。写
$$
        \delta_{r}=\Pi(A_r-A_{2r})U,\qquad
                \delta_x=\sum_r\delta_{r,x}.
$$
对每个 $p$ 有
$$
  \sup_x\|\delta_{r,x}\|_p\le C_p r^{-q/2},\qquad
           \sum_{x\in\mathbb Z^3}\|\delta_{r,x}\|_p^2
                                    \le C_p d\,r^{3-q}.           \tag{2}
$$
胞心按格编号。由[带号磁窗](../smoothing/wave.md)，所有确定线性报告的固定阶矩范数至多为二阶范数的常数倍，投影后仍然适用。二点上界 $C(1+|x-y|)^{-q}$ 先给每枚块平均 $C r^{-q/2}$ 的二阶范数，故有首式及上述级数逐点的 $L^p$ 收敛。

证明总和。数列 $(A_r-A_{2r})U$ 的协方差算子范数至多 $C r^{3-q}$。确实对任意有限支撑 $b$，将 $(A_r-A_{2r})b$ 配给各 $g_x$，所得连续窗范数至多 $C\|b\|_2$，在每座 $2r$ 块内均值为零，因为各 $g_x$ 的积分相同。按[逐胞去均值的估计](../risk/floor.md#每个盒内的所有方向)换尺度得该界。取 $\Pi$ 空间的正交归一基，每枚基同整个数列的配对平方和至多此数，取至多 $d$ 枚基即得 (2)。

## 在每块上用一次空间抵消

记 $V_x=U_x^2-EU_x^2$。取 $d$ 组确定权 $v_j(x)$，支在所用胞集内，对所有 $z$ 有 $\sum_j|\sum_x v_j(x) z_x|^2\le C\sum_x |z_x|^2$。用 $Pz$ 表此向量。特别有 $\sum_{j,x}|v_j(x)|^2\le C d$。记 $\mathcal B_r$ 为上节 $r$ 块分割。对 $W=U,V$ 分别取 $k=1,2$，则
$$
     \sum_{j,B\in\mathcal B_r}
           \left\|\sum_{x\in B}v_j(x)W_x\right\|_p^2
                                  \le C_p d\,r^{3-kq}.              \tag{3}
$$
此处 $j$ 取 $1,\ldots,d$。$U$ 用二点行和及带号矩。对 $V$，在[中心化偶词 (1)](../concentration/parity.md#双副本差)中每组恰有两条腿，故所有剩余匹配都是长度至少二的圈的并。按该文 (3) 的证明，对任意权 $v$ 有
$$
         \left\|\sum_{x\in B}v(x)V_x\right\|_p^2
             \le C_p\sum_{x,y\in B}
                      |v(x)v(y)|(1+|x-y|)^{-2q}.
$$
因为每个圈的贡献由相应加权二点矩阵的平方和范数幂支付，不需其最大行和。高斯部分也由该文末尾的孤点近似。右侧用 $2q<3$ 求行和即得 (3)。

用 $L^p$ 表上述欧氏向量的 $p$ 阶矩范数。若 $r\le s$，由 (2)–(3) 有
$$
 \begin{aligned}
   \|P(V\delta_r)\|_{L^p}
      &\le C_p \sqrt d\, r^{(3-q)/2}
                         \min(1,\sqrt d\, r^{-q}),\\
   \|P(U\delta_r\delta_s)\|_{L^p}
      &\le C_p \sqrt d\, r^{(3-q)/2} s^{-q/2}
                         \min(1,\sqrt d\, r^{-q/2}),\\
   \|P(\delta_r\delta_s\delta_u)\|_{L^p}
      &\le C_p \sqrt d\, r^{(3-q)/2}(su)^{-q/2}\qquad (r\le s\le u).
 \end{aligned}                                                     \tag{4}
$$
乘积按位置取。取两个最小值中的一时，只用 $P$ 的算子上界，$\delta_r$ 用总和，余项用逐点上界和 Hölder。

说明另一个选项。$\delta_r$ 在 $B\in\mathcal B_r$ 上恒为 $\delta_{r,B}$，且 $\sum_B\|\delta_{r,B}\|_{2p}^2\le C_p d\,r^{-q}$。逐个 $j$ 对块求和，用三角不等式、Hölder 再用 Cauchy，
$$
    \left\|\sum_x v_j(x)V_x\delta_{r,x}\right\|_p^2
       \le C_p d r^{-q}\sum_B
                  \left\|\sum_{x\in B}v_j(x)V_x\right\|_{2p}^2 .
$$
对 $j$ 求和用 (3)。第二行相同，$\delta_s$ 在每个 $r$ 块上也为常数，与 $\delta_r$ 同时提出后多付 $C_p s^{-q/2}$，余下用 $k=1$ 的 (3)。以上均无须任何独立性。

第一行按 $r=d^{1/(2q)}$ 分为两段作二幂和，至多 $C_p d^{(3+q)/(4q)}$。第二行先加 $s\ge r$，再按 $r=d^{1/q}$ 分段，至多 $C_p d^{(3-q)/(2q)}$。大尺度两处的剩余幂都是 $r^{-3(q-1)/2}$，小尺度可用 $2q<3$。第三行全部相加只付 $C_p\sqrt d$。第二行的维数幂也小于第一行。

## 校正预测

取 $T_E$ 的各分量为 $T_{\iota e_j}$。在上节令 $v_j(x)=\langle(\iota e_j)^c,k_x\rangle$，因各胞支撑互离，给出的 $P$ 确有一致的算子上界。对每枚立方项按[精确展开](omit.md#同时恢复所有缺坐标)，用 (4) 即得
$$
     \big\|T_E(Y)-T_E(\widetilde Y)-\iota^*M\iota\,\xi^\circ\big\|_{L^p}
                                                \le C_p d^\alpha .
$$
又 $\|T_E(Y)\|_{L^p}\le C_p\sqrt d$，所以
$$
                \widehat A=a^\circ-(\iota^*M\iota)^{-1}
                                          T_E(\widetilde Y)
$$
满足 $\|Y_E-\widehat A\|_{L^p}\le C_p d^\alpha$。这确为未删表上的三次预测器。改用条件期望只多付因子二。信号版扣掉独立高斯得证。

[条件密度界](omit.md#给定正交补的条件密度)中的 $V$ 因而有 $\|V\|_p\le C_p d^{2\alpha}$。与以往相同，方向须预定。可以在多项式张表上同时将任一固定的 $L^\varepsilon$ 倍损失之外的概率压到任意负幂，所用的 $p$ 以及有限版本需增添的模板随指定幂选取。
