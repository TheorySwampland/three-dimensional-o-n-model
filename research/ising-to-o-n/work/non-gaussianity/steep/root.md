# 在真正的根闭迹上换成二荷单位

**研究推导，待复核。** 取[整盒预测](capacity.md)的谱平台，$N\ge3$，另假定 W 及[宽二荷纪录磁链](../tensor/apply.md)的条件，按其结论取得共同极限。令 $b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，一访系数 $\alpha$ 用该文规范。位置 $a_R/R\to a$ 与固定观测长方体 $B$ 有正距。令
$$
                 H=(H_B\delta_a,H_B\delta_a)_\nabla .
$$
普通桥 $\mu_{a_R a_R}$ 仍用质量 $2/N$。则
$$
 \boxed{\qquad
   \limsup_R\limsup_{\rm vol}
       \frac{\mu_{a_R a_R}\{\gamma\cap B_R\ne\varnothing\}}{b_R}
               \le \alpha H,\qquad
       \limsup_R \alpha\frac{b_R}{g_R}\le\frac{N}{N+2}.
       \qquad}                                                      \tag{1}
$$
这比[普通预测 (2)](capacity.md#硬命中)用于合并两端时有严格因子。它不把两个端相距正比例的普通桥当作根迹。$B$ 为固定横向半径 $r$ 的细长柱时，$\alpha H\le C/\log(1/r)$，即使 $b_R/g_R$ 趋零，仍然使用 $b_R$ 单位。

## 磁预测及其方向

令 $P_R$ 为给定 $B_R$ 上的全部真自旋，以
$$
       M_R=\sqrt{2/g_R}\,P_R s_{a_R},\qquad
         Q_R=\frac{1}{b_R}P_R(s_{a_R}s_{a_R}^{\mathsf T}-I/N)
$$
表示一阶和二阶预测。$Q_R$ 的每个分量二阶范数有界。确实对任意 $B_R$ 上二阶范数一的读数，用分离镜面反射，原点单枚二荷与镜像的二点为 $O(b_R^2)$，由[固定倍率比较](../twoplane/envelope.md#二荷纪录处的固定倍率比较)及内部旋转即可。$M_R$ 由[整盒的线性逼近 (1)](capacity.md#盒内的全部真自旋)在 $L^2$ 中由 $B^\circ$ 内的平滑磁窗逼近。具体取 $G*k_j\to H_B\delta_a$ 于能量范数，$k_j\in C_c^\infty(B^\circ)$。则相应磁窗向量 $X_R(k_j)$ 满足
$$
       \lim_j\limsup_R\mathbb E|M_R-X_R(k_j)|^2=0.
$$
按 W 的磁高斯，在 $R\to\infty$ 时 $M_R$ 趋于各分量独立、方差为 $H$ 的中心高斯向量 $M$。$H>0$，因为 $G(\cdot-a)$ 在 $B^\circ$ 内非零。

对任意实对称无迹矩阵 $T$ 及有界连续函数 $A$，
$$
     \lim_R \mathbb E[(T:Q_R) A(M_R)]
                  =\frac\alpha2\,\mathbb E[(M^{\mathsf T}T M) A(M)] .
                                                                    \tag{2}
$$
先用固定的 $k_j$。$B^\circ$ 中的磁窗与 $a$ 有共同坐标分面，单张量和磁腿的[磁链公式 (2)](../tensor/apply.md#结论)给出的唯一连通项是该张量接两根磁腿，系数
$\alpha (G*k_j)(a)^2$ 乘颜色矩阵元。单一 $T$ 可按坐标分解到各个平面中，普通磁腿颜色可任取。余下普通腿只作高斯配对。相应积分按[坐标分面源积分](../tensor/domain.md#分离核和磁源)或磁窗高矩截断取得。故对于多项式 $A(X_R(k_j))$，极限为将张量换成 $\alpha M^{\mathsf T}T M/2$ 后的高斯混合矩；这里与该窗共同取高斯，$M$ 各轴同窗相应轴的协方差是 $(G*k_j)(a)$。连续有界 $A$ 由多项式在高斯 $L^2$ 中稠密、磁矩收敛和 $Q_R$ 的二阶界取得。最后用所写 $L^2$ 逼近令 $j\to\infty$，即得 (2)。没有对 $Q_R$ 的纯张量部分作高斯假设。

令 $e_R=M_R/|M_R|$，零向量时任取一个固定方向。在 (2) 可取 $A$ 为单位方向投影矩阵的各分量，因 $M$ 在零无原子，先去掉小球可用二阶界控制。于是
$$
    \lim_R \mathbb E[e_R^{\mathsf T}Q_R e_R]
           =\frac\alpha2(1-1/N)\mathbb E|M|^2
           =\frac{\alpha(N-1)}2 H .                                 \tag{3}
$$

## 回到硬命中

在有限图上用[实向量路径式 (5)](../../continuity/real-wick.md#反射图和二阶球谐)的条件论证。给定 $B_R$ 后，条件自旋均值方向为 $e_R$。每条与 $e_R$ 正交的实轴上条件二点至多是排除触盒的路径核。取正交补中的迹，恢复单点自旋的单位长度，再按实际条件律积分，给
$$
       \frac{\mu_{a_R a_R}\{\gamma\cap B_R\ne\varnothing\}}{b_R}
           \le\frac{2}{N-1}\mathbb E[e_R^{\mathsf T}Q_R e_R].
$$
这里 $2/N$ 是从点积桥换回实际质量。该条件论证不要求 $B_R$ 是整张镜面。为避免条件均值恰为零时的体积极限问题，在 $|M_R|\le\epsilon$ 上把右边的二次型放大成矩阵范数，其余部分用连续截断。固定 $R$ 的边缘传递如[硬命中](capacity.md#硬命中)，再由高斯无原子和 $Q_R$ 的二阶界撤销截断。代入 (3) 即有 (1) 首项。

最后，单位球面在任意非负磁窗 $f$ 上有
$$
     \tfrac12\langle \bar z_{a_R}^2 z_f^2\rangle
                         \le \frac{N}{N+2} F_{a_R f}^2 .
$$
由[固定活动点后的公式 (4)](../traceaxis/pole.md#固定活动点的方向)，$P-Q=m^2-G\le m^2$，$F_{a_R f}=2m/N$。取一份非负、不恒零、与 $a$ 分离的固定磁窗，其格点权为 $f(u/R)/(R^3\sqrt{g_R})$。两侧分别除以 $b_R$ 和 $g_R$ 的极限因子为 $\alpha (G*f)(a)^2$ 和 $N(G*f)(a)^2/(N+2)$。所以 (1) 第二项成立。

该证明只在合并端点使用单位长度的信息。若 $a_R,a'_R$ 取不同的宏观极限，平面二阶预测的磁腿已可直接按四点 Wick 配对，两根标签没有上述同点折减，不能直接把 (1) 的严格因子带到分离端。
