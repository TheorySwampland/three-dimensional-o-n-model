# 大曲率下的循环角标和高荷慢空间

在[慢角度变量](lock.md)同一三维 XY 标准柱与曲率纪录上，将两端各自的两个角改为均匀分布在**整圆**上的 $m$ 个角。这样可以精确地消去所有低总荷的检验。以下为研究推导，待复核。

## 多个后验慢方向

固定 $\rho,\sigma,\gamma>0$ 满足 $2\rho+2\sigma+6\gamma<\delta$，记
$$
          m=\lfloor T^{1/2-\rho}\rfloor,\qquad
          n=\lfloor T^\sigma\rfloor,\qquad t_*=T^\gamma .
$$
端标 $A,B\in\mathbb Z/m$ 的相应端角是 $2\pi A/m,2\pi B/m$。两端独立均匀先验与内部自旋按同一 Gibbs 配分函数归一。仍在离两端至少 $cR$ 的中段 $D$ 给出真实 $Y_{t_*}$，取其中任一长 $c_2R$ 的完整内柱段 $H$。可选 $n$ 个**预先固定**的光滑复函数 $g_j$，只读 $H$ 内真角，$|g_j|\le1$，满足下列结论。

* 在全部自旋同时旋转 $2\pi/m$ 时，$g_j$ 乘以 $\exp(2\pi\mathrm i k_j/m)$，其中 $m/4\le k_j\le 3m/4$。因此在未给 $Y$ 的原柱内，$g_j$ 与任何总荷绝对值小于 $m/4$ 的磁词**严格正交**。亦可用任意具有这类旋转特征标的平方可积函数。
* 以趋于一的真实报告概率，给定 $Y=Y_{t_*}$ 后，对所有 $c\in\mathbb C^n$ 同时有
$$
 \boxed{\quad
   \operatorname{Var}_Y\Big(\sum_j c_jg_j\Big)
                      =(1+o(1))\sum_j|c_j|^2,\qquad
   \mathcal D_Y\Big(\sum_j c_jg_j\Big)
                \le C R^{-2} e^{-c_3 T^{2\rho}}\sum_j|c_j|^2 .
 \quad}                                                             \tag{1}
$$
  误差可取确定性趋零量，$\mathcal D_Y$ 是[单点热浴或角扩散能量](diffusion.md)，复函数取两部分之和。不要求给定报告后仍有循环旋转不变性。
* 因此给定该报告后 $H$ 上的转动生成元在 $[0,C R^{-2}e^{-c_3 T^{2\rho}}]$ 内有至少 $n+1$ 个能级，按重数计。把常数和这些函数的条件中心化加入同一子空间，用极小极大原理即可。有限格表上密度光滑严格正，转动生成元有紧预解。热浴只需解作相应谱投影的秩下界。

上述结论假定无界曲率纪录，端标先验是这份循环角实验的先验。没有从此推出零场自由边界的相同谱结论。

## 频率的选择

写 $\zeta=e^{2\pi\mathrm i/m}$。由[相对角代价](../../walsh/finite/opposite.md#两端全角范围)，相距 $j$ 步的异号配分比不超过 $\exp[-T(1-\cos(2\pi j/m))]$。在 $1\le j\le m/2$ 用 $1-\cos(2\pi j/m)\gtrsim j^2/m^2$，故
$$
                         \Pr(A\ne B)\le C e^{-c T^{2\rho}}.         \tag{2}
$$
给定 $A=B$ 后公共角精确均匀。写 $\pi_j(Y)=\Pr(A=j\mid Y)$，$p_j$ 为给定 $A=B=j$ 的报告密度。相邻两项是同一零角报告律的转动。由[幂增长精度的 Fisher 估计](lock.md#一精度可以增长)，
$$
    \int|p_j-p_{j-1}|\le C t_*^3 T^\theta/m .
$$
于是
$$
   \mathbb E\sum_j|\pi_j-\pi_{j-1}|
      \le C t_*^3 T^\theta/m+2\Pr(A\ne B).                           \tag{3}
$$
证明只需乘回报告密度，将同角项按 $m^{-1}$ 加权，异角项按总质量估计。记
$\widehat\pi(k)=\sum_j\zeta^{kj}\pi_j$，$|k|_m=\min_{d\in\mathbb Z}|k-md|$。逐个报告上有
$$
    |\widehat\pi(k)|\le \frac{C\,m}{|k|_m}\sum_j|\pi_j-\pi_{j-1}|,
                   \qquad |k|_m>0 .                                \tag{4}
$$
这是乘 $1-\zeta^k$ 后的分部求和。

在 $[m/4,3m/4]$ 内等距取 $n$ 个整数 $k_j$，舍入后仍有 $|k_i-k_j|_m\ge c m|i-j|/n$。对列 $1,\zeta^{k_1 A},\ldots,\zeta^{k_n A}$ 的条件 Gram 矩阵，非对角的最大绝对行和由 (4) 至多为
$$
              C n\log(2n)\sum_j|\pi_j-\pi_{j-1}|.
$$
其期望由 (2)、(3) 趋零，因 $\sigma+3\gamma+\theta<1/2-\rho$。故这个条件 Gram 矩阵在算子范数中依概率趋于单位阵。

## 由切口恢复高荷

对每个 $k_j$，以 $\zeta^{k_j A}$ 为检验，按[未观测的活动切口](lock.md#二不依赖报告的慢变量)构造 $g_j$。在每个切口处，$\zeta^{k_j B}$ 都是可替代的另一端估计，平方损失至多四倍 (2)。同一望远镜论证给
$$
  \mathbb E|g_j-\zeta^{k_j A}|^2
                       + R^2\mathbb E\mathcal D_Y(g_j)
                        \le C e^{-c T^{2\rho}},
$$
对 $k_j$ 无额外损失。切口处的噪声和信号在旋转下共同变换，故所得函数有指定的特征标。也可最后对循环群作正交投影，保持上界。将误差和能量按 $n$ 项求和，仍有同类指数小量。由 Markov 不等式，以趋于一的概率，两项条件总和都至多 $C e^{-c_3 T^{2\rho}}$，常数 $c_3$ 稍小。Cauchy 使任意单位线性组合的误差都受此控制。因此将 Gram 矩阵的列改成 $1,g_1,\ldots,g_n$ 仍给算子范数收敛，投掉常数得到 (1)。

这给出另一个排除大曲率的充分条件。在该循环柱试验下，若对某组上述 $\rho,\sigma,\gamma$ 能以不趋零的报告概率将扩散时间单位下 $[0,T^{-K}]$ 内的低谱维数压至 $o(T^\sigma)$，其中 $K>0$ 任意固定，即可排除无界纪录。这个多重数检验不要求后验动力学对所有非恒定函数有统一谱隙。
