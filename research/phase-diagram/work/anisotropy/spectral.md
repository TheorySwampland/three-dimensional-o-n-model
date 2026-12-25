# 稀疏记录后横向二点矩阵的大本征值

**研究推导，待复核。** 沿用[斜轴二值探针](oblique.md)的三维最近邻偶环面模型，$N\ge3$，正场 $0<h\le1$，第一轴 $X$。$W$ 为一根横轴。取一根垂直于 $W$ 的单位轴 $U$，按密度 $0<p\le1/2$ 独立取点，观察入选各点的 $U_i+\sigma \xi_i$，噪声为独立标准高斯，$\sigma$ 固定充分大。所有记录记为 $\mathcal R$，位置亦记录。$U$ 为纯横轴或[斜轴](oblique.md#两种角度及一个后验量)均可，以下取这两种情况。定义
$$
          K_{ij}=\mathbb E[W_iW_j\mid\mathcal R].
$$
它是随机正半定矩阵。记 $V$ 为点数，$d(i,j)$ 取环面最大范数距离。用 $o_V(1)$ 表示固定 $h,p$ 及其它外加正参数后趋于零的项。常数本身不依赖 $h,p$，逆温限于给定正紧区间。

## 结论

对 $\sqrt p\le r\le1$，$P_r$ 为格点 $-\Delta$ 的 $[r^2,\infty)$ 谱投影。存在常数 $C_*$，
$$
 \boxed{\begin{aligned}
   \frac1V\mathbb E\operatorname{tr}
          (P_r K P_r-C_*r^{-2}I)_+
              &\le C p/r +o_V(1),\\
   \frac1V\mathbb E\operatorname{tr}
          (K-2 C_*r^{-2} I)_+
              &\le C r+o_V(1).
 \end{aligned}}                                                     \tag{1}
$$
正部按本征值取。特别地，令
$$
                H=K\,\mathbf1_{\{K>4C_*/p\}},\qquad L=K-H ,
$$
其中指示为谱投影。则
$$
 \boxed{\begin{aligned}
        \frac1V\mathbb E\operatorname{tr} L^2
             &\le C p^{-1/2}+o_V(1),\\
         \frac1V\sum_i\mathbb E H_{ii}^2
             &\le C p\log^2(2/p)+o_V(1),\\
     \frac1V\sum_i\sum_{j:\,d(i,j)\le p^{-1/2}}\mathbb E K_{ij}^2
             &\le C p^{-1/2}\log^2(2/p)+o_V(1) .
 \end{aligned}}                                                     \tag{2}
$$
最后一项也可只在部分记录上计算二点，甚至每一对点所用的子记录都不同，只须该对实际使用的信息包含于 $\mathcal R$ 的事件域。对此逐对使用条件 Jensen 即可。把 $p$ 改成 $\rho\ge p$ 的较大抽样率并用独立稀释，可在任意 $1\le R\le p^{-1/2}$ 将末式的距离限制换成 $R$，右侧为 $C R\log^2(2R)+o_V(1)$。

## 信息量支付谱尾

再独立加入一组二值观测 $B=(B_i)$。给定自旋后相互独立，条件均值为 $rW_i/2$，取值 $\pm1$。由[新旧记录的互信息 (4)](../center/probe.md#新记录和旧记录的互信息)和[探针估计 (2)](../center/probe.md#记录)，
$$
                       I(\mathcal R;B)/V\le C p r+o_V(1).           \tag{3}
$$
所需的有限图输入为 $W$ 及各阶 $U^k$ 的梯度高斯支配和全图均值方差，恰与[斜轴一次撤点](oblique.md#两种角度及一个后验量)相同。

在 $P_r$ 的像上，$B$ 的先验具有常数级的高斯矩母函数上界。具体地对该空间任意 $v$，先给定自旋对独立的符号取平均，再用 $W$ 的红外高斯支配，得
$$
                     \log\mathbb E e^{v\cdot B}\le C_0\|v\|^2 .
$$
所以对任意确定的正交投影 $Q\preceq P_r$，
$$
                     \log\mathbb E e^{c_0\|Q B\|^2}
                                      \le C_1\operatorname{rank}Q .
$$
写成该子空间上的小高斯线性源积分即可。对每个给定的旧记录值，把 $B$ 的条件律对先验的相对熵称为 $I_{\mathcal R}$。熵变分给
$$
 \begin{aligned}
 I_{\mathcal R}
   &\ge c_0\operatorname{tr} Q\,\mathbb E[BB^{\mathsf T}\mid\mathcal R]
                                       - C_1\operatorname{rank} Q\\
   &\ge c_0 r^2\operatorname{tr}(QK)/4
                                       - C_1\operatorname{rank} Q .
 \end{aligned}
$$
因为二值记录的条件二点是 $r^2K/4$ 加一个非负对角阵。这里可依每一份记录选择投影，因为前面的先验估计对所有确定的投影成立。取 $P_r K P_r$ 超过 $C_*r^{-2}$ 的谱投影，$C_*=4C_1/c_0$，再平均即由 (3) 得 (1) 首式。

令 $Q_r=I-P_r$。由 $K\preceq2P_r K P_r+2 Q_r K Q_r$，迹正部的变分式及
$$
          V^{-1}\mathbb E\operatorname{tr}(Q_r K Q_r)
               =V^{-1}\mathbb E\|Q_r W\|^2\le C r+o_V(1)
$$
得 (1) 第二式。最后的不等式用壳求和，常数列方差至多 $1/(hV)$。将 (1) 的第二项作二进切分，对 $1\le l\lesssim 1/p$，超过 $l$ 的本征值个数除以体积后，期望至多 $C l^{-3/2}+o_V(1)$。在两端用总迹不超过 $V$ 或 $r=\sqrt p$ 即可。逐壳相加得到 (2) 第一项。

## 大本征值部分的对角元

有 $\mathbb E\operatorname{rank}H/V\le C p^{3/2}+o_V(1)$。由于 $P_r H P_r$ 受 $P_r K P_r$ 支配，秩不超过 $\operatorname{rank}H$，用 (1) 首式得
$$
              V^{-1}\mathbb E\operatorname{tr}(P_r H P_r)
                   \le C(p/r+p^{3/2}/r^2)+o_V(1)
                   \le C' p/r+o_V(1).                             \tag{4}
$$

取 $l\ge C_2\sqrt p$，$l\le1$。用
$$
              H_{ii}\le2(P_r H P_r)_{ii}+2(Q_r K Q_r)_{ii}.
$$
上式末项除以二是 $\mathbb E[(Q_r W)_i^2\mid\mathcal R]$。去掉常数列后，$Q_r W$ 每个位置有平方尺度 $Cr$ 的次高斯尾，这次把高斯支配用在 $Q_r$ 的一行上。用条件 Jensen 处理平方指数，再把常数列二次矩加回，得到
$$
       \frac1V\sum_i\Pr(H_{ii}>l)
              \le C p/(r l)+C e^{-c l/r}+o_V(1).
$$
取 $r=c_1 l/\log(2+l^2/p)$，$c_1$ 足够小、随后 $C_2$ 足够大，有 $\sqrt p\le r\le1$，右侧至多
$$
                 C p\,l^{-2}\log(2+l^2/p)+o_V(1).
$$
按二进的 $l$ 求和或尾积分，利用 $H_{ii}\le K_{ii}\le1$，得 (2) 第二式。最后 $H_{ij}^2\le H_{ii}H_{jj}\le(H_{ii}^2+H_{jj}^2)/2$，邻域点数为 $O(p^{-3/2})$，与第一式合并得末式。

## 对斜轴预测的一项局部微分

令 $T,U$ 为斜轴的两根正交坐标，$W$ 如前。这里可允许任意 $U$ 方向实线性场和负半定的 $U$ 方向单点二次势，因此包括任意固定的高斯记录值。尖括号按给定记录读取。记
$$
     m_i=\langle T_i\rangle,\quad v_i=\langle U_i\rangle,\qquad
       \delta_i=2K_{ii}-\operatorname{Var}(T_i\mid\mathcal R)
                -\operatorname{Var}(U_i\mid\mathcal R)+m_i^2+v_i^2 .
$$
有
$$
 \boxed{\qquad
      |\operatorname{Cov}(T_i U_i,U_j\mid\mathcal R)|
                     \le C \sqrt{\delta_i}\,K_{ij},\qquad
               \mathbb E\delta_i\le C(M^2+\sqrt p)+o_V(1).
             \qquad}                                                 \tag{5}
$$
第二项用上述稀疏记录及 $M=\mu X_i$。为证第一项，把 $W$ 作为时间轴，对 $T,U$ 平面内单位方向 $a$ 使用 $W+\mathrm i a\cdot s$。由[实点锥方向比较](row.md#锥中的单调性)，在同点的二阶读数为 $K_{ii}-\operatorname{Var}(a\cdot s_i\mid\mathcal R)$，非负且至多 $\delta_i$，这是取该平面二阶缺口矩阵的迹。任意两点间的二阶读数至多 $2K_{ij}$，因为 $W$ 全局反号保持权，换一个空间方向的号后两读数和为 $2K_{ij}$。将三阶界应用于两枚相同的 $i$ 方向和一枚 $j$ 方向，可得
$$
 \left|\kappa_3(a\cdot s_i,a\cdot s_i,U_j)
                   -\kappa_3(W_i,W_i,U_j)\right|
                       \le C\sqrt{\delta_i}\,K_{ij} .
$$
这里对 $j$ 端使用 $(1,\pm e_U)$ 的差。将 $a$ 取为 $(T+U)/\sqrt2$ 及 $(T-U)/\sqrt2$ 后相减，补回两个均值项即得 (5)。而 $\mathbb E\delta_i=-\mu(X_i^2-Y_i^2)+2\mathbb E(m_i^2+v_i^2)$，用[探针平方根估计](../center/probe.md#记录)即得第二项。

(2) 处理的范围是观测率倒数的平方根以内。它没有控制完整条件矩阵在更大距离上的逐项平方和，也没有直接把 (5) 的两个随机因子分别取平均。
