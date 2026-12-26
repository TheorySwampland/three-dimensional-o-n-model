# 真实角流实倾斜的确定性二次补偿及整张自旋表的变分

**定理，研究推导待复核。** 取三维最近邻自由 XY，$\beta=\beta_\chi$。在任意有限自由子图上允许逐键弱化 $0\le J_e\le\beta_\chi$，或在原全格自由态中使用。记
$$
   D_e\theta=\theta_{e^+}-\theta_{e^-},\quad
   C_e=\cos D_e\theta,\quad j_e=J_e\sin D_e\theta,\quad
   b_e=J_e E C_e .
$$
取支于 $Q_R$ 内诸键的任意实表 $a$，$|a_e|\le C_0/R$。定义
$$
  P_a=\exp\sum_e J_e[\cos(D_e\theta-a_e)-C_e],\qquad
  W_a=\exp\sum_e [a_e j_e-b_e a_e^2/2].
$$
存在 $\epsilon>0$，使
$$
      \boxed{\quad E|W_a-P_a|\le C R^{-\epsilon}.\quad}              \tag{1}
$$
常数不依赖原格系数的光滑性。左边还可在绝对值前乘
$\exp(\sum h_x\cdot s_x)$，只要求实向量表满足
$$
      E\exp(2\sum_x h_x\cdot s_x)\le C_1
                                                                    \tag{2}
$$
并在下文去相位时逐点把 $h_x$ 的方向换成同一轴向后仍满足此式。特别包括 $|h_x|\le C (R^3 X_R)^{-1/2}$ 且支在 $Q_{CR}$ 内的表，$X_R$ 为全格点积二点盒和，由[逐色 Wick 界](../../os/cluster.md)可见。这里不假设柱曲率或磁极限。

若 $a_e=\xi(e^+)-\xi(e^-)$，$\xi$ 有限支撑，则对任意可读**全部格点真角**且 $|F|\le1$ 的测试，
$$
           \boxed{\quad
                 |E[F(\theta) W_a]-E[F(\theta+\xi)]|
                                      \le C R^{-\epsilon}.
                 \quad}                                              \tag{3}
$$
这是 (1) 及原格角变量代换。特别地 $E W_a=1+O(R^{-\epsilon})$，归一化后的实角流倾斜与角度变换在总变差下相同到上述误差。没有断言 $W_a$ 未加权的固定高阶矩有界。

## 无符号限制的键能量指数矩

令 $G$ 是原图的点积二点矩阵。对实数边表 $u$，取对称非负矩阵 $A$ 满足
$$
                       z^\mathsf t A z=\sum_{e=(x,y)} |u_e|z_x z_y.
$$
矩阵只在相关端点上取。令 $B=G^{1/2} A G^{1/2}$。当 $8\|B\|_{\rm op}<1$ 时，
$$
  \boxed{\quad
     E\exp\sum_e u_e(C_e-E C_e)
                 \le \det(1-64 B^2)^{-1/2}.
      \quad}                                                        \tag{4}
$$
这里用[两份能量差的同号腿 (3)](../arm/even.md#有限图的偶次不等式)。取独立同分布 $C'$，由 Jensen 可先把中心化的左边换成 $C-C'$。其奇数阶矩全为零。对偶数阶 $m$ 展开，逐项将系数取模，用所引不等式上盖为 $4^m$ 乘同号双腿的所有赋号角矩之和。由[复 Wick 上界](../../loop/overlap.md)将这些矩再放大成协方差 $G$ 的圆对称复高斯向量 $Z$ 的同号腿矩。于是恰有
$$
     E\exp\sum_e u_e(C_e-C_e')
        \le E\exp\{4(Z^\mathsf t A Z+
                                   \bar Z^\mathsf t A\bar Z)\}.
$$
设 $Z=G^{1/2}(X+\mathrm iY)/\sqrt2$，$X,Y$ 独立实标准高斯。指数为 $4(X^\mathsf t B X-Y^\mathsf t B Y)$，求积分得 (4)。这里 $A$ 逐项非负，不要求作为算子半正定。

取[磁二点的严格增益](../../large-charge/magneticpower.md#结论)中的 $0<\epsilon<1/2$。若 $u$ 支在 $Q_R$，$\max |u_e|\le C L/R^2$，则
$$
              \|B\|_{\rm op}\le C' L R^{-\epsilon},\qquad
                   \operatorname{tr} B^2\le C' L^2 R^{-2\epsilon}.   \tag{5}
$$
确实 $\|G\|\le C R^{2-\epsilon}$，$\operatorname{tr} G^2\le C R^{4-2\epsilon}$，有限弱化图由 Ginibre 同样成立。$\|A\|\le C L/R^2$，再用 $|\operatorname{tr}(AG)^2|\le\|AG\|_{\rm HS}^2$。故 $L=c R^\epsilon$，$c>0$ 固定充分小时，(4) 右边一致有界。这一步同时允许向两个符号的小幅径向修改。

## 在相位权下比较对数

令 $H=\log(W_a/P_a)$，$|t|\le c R^\epsilon$。则
$$
          E\left[P_a e^{tH}\exp(\sum h_x\cdot s_x)\right]\le C .     \tag{6}
$$
事实上在配分中，原键的余弦、正弦系数除以 $J_e$ 后是向量
$$
        v_e=(\cos a_e,\sin a_e)
                       +t(1-\cos a_e,a_e-\sin a_e).
$$
$J_e=0$ 的键不计。对实 $t$，先用 Fourier 展开把所有键相位改为零，各磁场方向改为同一方向，配分只会增加。新边强度是 $J_e|v_e|$。对 $R$ 充分大，
$$
                    |v_e|=1+\tfrac12 t a_e^2
                                   +O((|t|+t^2)|a_e|^4).
$$
故令 $u_e=J_e(|v_e|-1)$ 后，有
$$
         \left|\sum_e u_e E C_e-\frac t2\sum_e b_e a_e^2\right|
                       \le C(|t|+t^2)R^{-1}\le C .
$$
第二项恰好来自 $tH$ 的补偿常数。对中心化能量及同向磁场用 Cauchy，由 (2)、(4)、(5) 得 (6)，取 $c$ 足够小。有限多个小尺度用有限支撑和有界键直接估计。

取 $T=c R^\epsilon\ge 2$，则 $|e^H-1|\le C T^{-1}(e^{T H}+e^{-T H})$。在所述权下用 (6) 得 (1)。所有估计可固定 $R$ 后送自由极限。由于只需对差的绝对值积分，不要求与之配对的 $F$ 只读有限区域。

## 很弱的非梯度部分

若另有 $E P_a\ge c_2>0$，(1) 给两份归一化倾斜的总变差幂界。充分条件是相位方向 $a$ 的零角曲率一致有界，见[扭角二次界](../../continuity/cumulant.md)。特别当有标准柱曲率上界、$a$ 为[光滑体积试验](../screen/touch.md#结论)时成立。梯度情形没有这项假设。对一般跳动实表 (1) 比较的是未归一化权。
