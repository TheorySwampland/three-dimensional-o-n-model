# 周期正弦模的方差给自由体积窗的指数矩

下面是[带限指数矩](../../../ising-to-o-n/work/infrared/sharpness/amplification.md)在紧支测试上的局部化。条件推导，待复核。温度上端 $\beta_*$ 可取自由磁化率阈值 $\beta_\chi$，全篇不需要把它认作磁化阈值。

## 一个二阶输入

在 $n^3$ 周期立方体的 $\beta_*$ 零场 Fourier 净流中，取
$$
 J_n=\frac1n\sum_{t,x,y} I_0(t,x,y)
       \sin\frac{2\pi(x+1/2)}n\sin\frac{2\pi(y+1/2)}n .
$$
本页假设
$$
 \sup_{j\ge2}\operatorname{Var}J_{2^j}<\infty .                          \tag{S}
$$
这里用周期态的**非零横频**。一个充分条件是[周期法向直线](../../../ising-to-o-n/work/infrared/current.md#结论)上的 $|\mathbb E I_0(0)I_0(t e_0)|\le C t^{-4}$，$1\le t\le n/2$，只需二进边长。[两道对径折叠](period.md)进一步说明，仅控制二进环面的零绕数质量就已足够。单凭无限自由态的同一离对角界，本页没有推出 (S)。

对任一 $1/2<\alpha<1$ 及 $r\ge1$，取实向量窗 $u$ 支在半径一的立方体内，$\|u\|_{C^{0,\alpha}}\le 1$。窗可平移。令
$$
 X_r(u)=r^{-1}\sum_{e=(x,x+e_i)} u_i((x+e_i/2)/r) I_e .
$$
在任意 $\mathbb Z^3$ 的有限自由子图、任意 $0\le\beta_e\le\beta_*$ 的无源律中，以及相应的无限自由极限，均有
$$
 \boxed{\quad \log\mathbb E\exp(sX_r(u))\le C_\alpha(s^2+|s|^3)
                    \qquad(|s|\le c_\alpha r).\quad}                    \tag{1}
$$
对每个固定 $s$，全部 $r$ 的指数矩一致有界。小尺度 $r<|s|/c_\alpha$ 可用[固定有限边集估计](fold.md#记号)式 (1)。特别地[带源转移](fold.md#两个推论)的 (7) 可取 $\delta=0$ 及 $C_p=o(p)$。同一结论允许把该页全部 $C^d$ 换成 $C^{0,\alpha}$，因为证明只需乘固定光滑窗和限制到更小尺度。

## 先复制整块

选整格边长 $l\asymp r$，使所有所用边严格落在一个 $l^3$ 胞的内部，离边界至少 $2r$。将给定有限自由子图嵌入充分大的周期立方体，边长 $N$ 为 $2l$ 的倍数，在缺失的边上先取强度零。把子图外的测试补成上述完整测试 $A_e=r^{-1} u_i((x+e_i/2)/r)$。由[纯虚偏移增边比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，将边强度全升至 $\beta_*$ 只会增大 $\log\mathbb E e^{s A\cdot I}$。只须在这个大环面证明 (1)。

写 $b=N/l$。在一个坐标方向把所在的厚度 $l$ 板向外反复镜像，反射时有向边随几何变化并将全体净流反号，等价于把测试按负的几何反射复制。三个方向分别做完，记得到的 $2l$ 周期测试为 $A^{\rm rep}$。则
$$
 \log\mathbb E_N e^{s A\cdot I}\le b^{-3}
          \log\mathbb E_N e^{s A^{\rm rep}\cdot I}.                         \tag{2}
$$
确实，沿第一个方向读整数流板核，以跨面净流为指标，把跨面 Bessel 权的平方根分给邻板。原测试所在的板核记 $K$，空板为 $T$。带实指数的核实值，转置 $K^*$ 对应上述反射，$T^*=T$。有限横截面上为 Hilbert–Schmidt 核，因为内部边可去掉散度条件逐边求和，外部两组平方根权各平方可和。$b$ 是偶数，Schatten Hölder 给
$$
 \operatorname{Tr}(KT^{b-1})
 \le \big(\operatorname{Tr}(KK^*)^{b/2}\big)^{1/b}
           \big(\operatorname{Tr}T^b\big)^{1-1/b}.
$$
除以 $\operatorname{Tr}T^b$ 后取对数。另两方向也都只有一个板含测试，各贡献 $1/b$。所用边始终严格内置，无需给移动的穿面权指定反射符号。式 (2) 的稀疏因子使大环面上的估计与其体积无关。

## 再分横向频率

每个方向先单独处理，最后用三项 Hölder 将 $s$ 放大三倍。写 $A^{\rm rep}=r^{-1}U$，在每个固定法向层将横向函数连续延拓为 $2l$ 周期。按原窗反射即可，边缘零带保证归一至单位周期后的 $C^{0,\alpha}$ 范数有界，与层号和 $N$ 无关。

在这两个横向坐标上用乘积 Fejér 均值，取第一项及相邻二进次数均值之差，得
$$
 U=\sum_{j\ge0}U_j,\qquad
 \|U_j\|_\infty\le C_\alpha 2^{-\alpha j},
 \qquad k_j\le C b 2^j .                                                  \tag{3}
$$
这里 $k_j$ 是改在 $N$ 周期上计的各横坐标次数。误差界由一维 Fejér 核 $F_m(t)\le C\min(m,1/(mt^2))$ 在 $|t|\le1/2$ 上的 $\alpha$ 阶矩不超过 $C_\alpha m^{-\alpha}$ 得出，两坐标依次使用。这个分解无需法向正则性。

令 $w_j=c 2^{-(\alpha-1/2)j}$，归一到和一。对每个
$$
 N^{-1}F_j=(s/r) U_j/w_j
$$
有 $S_j=\|F_j\|_\infty\le C_\alpha |s| b 2^{-j/2}$。选 $c_\alpha$ 充分小，使 $|s|\le c_\alpha r$ 时 $S_j\le N$。由 (S) 及[带限指数矩式 (7)](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#二次上界与全部频率)，
$$
 \log\mathbb E_N e^{N^{-1} F_j\cdot I}
 \le C\big((1+k_j)S_j^2+S_j^3\big)
 \le C_\alpha b^3(s^2+|s|^3).
$$
按 $w_j$ 取凸组合即可复原 $s A^{\rm rep}$，有限截断可把剩余权给零测试后用 Fatou。代回 (2) 即得 (1)。这是先在同一大环面上比较，再处理固定有限支持的自由极限，未把周期最低频率等同于全格的小动量极限。
