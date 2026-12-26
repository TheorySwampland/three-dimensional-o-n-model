# 改柱生成元在原图上的完整外部交换

**格点推导，待复核。** 在[真空酉的起点](transport.md)取三维各向同性 XY 的 $\beta_\chi$ 真自由平面，$A$ 为原归一转移。只在中心方窗 $Q_{\epsilon R}$ 的每步横键或竖键改变强度，$M$ 为绝对强度变化量之和。记 $K$ 为[相对能量分开式 (3)](transport.md#只旋转相对能量分开的块)在原图的生成元。以下同时允许所有改动位置，误差对 $M$ 线性。与[有限变动](cost.md#局部搬动的增强)不同，这里只取起点导数，无须 $M$ 小。

## 结论

令 $P=\mathbf1_{[e^{-u/R},1]}(A)$，$u$ 固定。$Y$ 为 $Q_R$ 的整个补因子和任意辅助空间的联合收缩。则
$$
    \boxed{\qquad
        \|P Y K P\|+\|P K Y P\|\le C_u M R^{-\eta} .
               \qquad}                                               \tag{1}
$$
每种次序分别估计，$\eta$ 仍是[二点严格幂](../../large-charge/magneticpower.md)。因 $K$ 反厄米，(1) 给出了沿改动真空的整个外部边缘的迹范数导数界，也对任意低能态（含参考）被同一酉曲线搬动时成立。

## 证明

用 $L=1-A$，$P_h=\mathbf1_{L\le h}$。取 $h=(1+u)/R$，$P\le P_h$。按[单步改动 (2)](transport.md#一步改动的共同小量)与[生成元估计](transport.md#只旋转相对能量分开的块)，有
$$
  \|P_s\dot A P_s\|\le C M s^{1+\eta},\qquad
  \|P_{4h} K P_h\|\le C M h^\eta .
$$
对 $1-P_{4h}$ 的输出，(3) 的谱比已分开，恰有
$$
      (1-P_{4h}) K P_h
                =\sum_{j\ge0}(1-P_{4h}) A^j\dot A A^{-j-1} P_h .
$$
取 $r=\lfloor c R\rfloor$，$c$ 固定且小于[同层相遇 (2)](contact-band.md#结论)允许的常数。对 $j>r$ 按输出 $L$ 的谱值 $[b,2b)$ 从 $4h$ 倍增。每项至多 $C M b^{1+\eta}e^{-j b/2}$，求和得到 $C_{u,c} M R^{-\eta}$。对 $j\le r$，负幂有界，去掉左侧排除的 $P_{4h}$ 只付 $C M (r+1)h^{1+\eta}$。最后剩下的
$$
                 \|P Y A^j \dot A P_h\|
                              \le C_u M R^{-1-\eta}
$$
由[同层相遇](contact-band.md)直接成立，因为 $\dot A$ 是一步磁块且已有低能界。对 $j$ 求和后即得第一种次序。对 $Y^*$ 使用相同结论后取伴随得到另一种。以上使用的谱投影上限可整体乘固定常数，故 $1-A$ 与 $-\log A$ 两种标记相容。

特别，若 $U_s$ 是[真空酉](transport.md)，对原带内任一带参考态 $\rho$，有
$$
          \left\|\left.\partial_s\right|_{s=0}
             \operatorname{Tr}_{Q_R}(U_s\rho U_s^*)\right\|_1
                                         \le C_u M R^{-\eta}.
$$
按迹与算子范数对偶即得。这里不把起点估计外推到已经改变过的背景。
