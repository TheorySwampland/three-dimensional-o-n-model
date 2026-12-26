# 在消角区内只支付旋度平方的涨落

**研究推导，待复核。** 参数与磁窗权按[一倍相关长度](magnetic.md)，$M=M(c)\asymp R^{-1}$，首先 $v/R\to\infty$，$\lambda v^2\ge L_0$。本页处理体积很大的中间盒。下一页[积掉小角](projected.md)时，真空均值所付的费用会完全消去。

## 插值

在有限环面内取任意链集 $J$，$T_J$ 为对应旋度列，$T'$ 为将这些列置零的 $T=*d$。置
$$
      Y=n+T'b/(2\pi),\qquad B(Y)=\|T_J^\mathsf T Y\|^2.
$$
保留标量跳跃，面权改为
$$
     \exp\{-\|Y\|^2/(2c)+s B(Y)\},\qquad
                 A_s^{-1}=c^{-1}I-2s T_J T_J^\mathsf T .
$$
$s=0$ 表撇号积分，$m=E'_0 B(Y)$ 表相应真空均值。取 $0\le s\le K_0/v^2$，$K_0$ 任意固定。记
$$
             d^2=\frac{|J|}{M v^4},\qquad \eta=\frac{1}{M^2 v^2}.
$$
设 $d$ 有界。在先送周期的意义，有
$$
   \boxed{\quad
      1\le E'_0 e^{s(B-m)}\le e^{C d^2}.
      \quad}                                                       \tag{1}
$$
这里 $s$ 可随 $v$ 取值，$J$ 在每层固定，周期只需任意大。若 $0\le2s\le K_0/v^2$，对所有[普通磁窗权](magnetic.md#盒单位与热导数)有
$$
 \begin{split}
   \sum w\,[q;(e^{s(B-m)}-1)^2]' &\le C_j(d^2+\eta),\\
   \sum w\,[q;e^{2s(B-m)}]'&\le C_j .
 \end{split}                                                       \tag{2}
$$
纯真空第一行可去掉 $\eta$。式子理解为各左端的周期上极限，$m$ 在每一周期取该周期自身的值。

## 逐链估计

以 $V_s$ 表 $s$ 下真空 $Y$ 的方差矩阵，有
$$
    V_c^{\rm V,per}\preceq V_s
             \preceq V_{c+C_2/v^2}^{\rm V,per}+C_3 v^{-2} I .
                                                               \tag{3}
$$
说明上界在 $A_s$ 与 $T'T'^\mathsf T$ 不交换时仍成立。令 $U_0=uT'T'^\mathsf T/(2\pi^2)$，其中 $u=K/v^2$ 为[短时热核](kernel.md)的时间。按[混合正核](bracket.md#由两份不同的键权比较)换成热核链后，整数表的矩阵是 $C_s=A_s+U_0$；给定整数 $n$ 时，$Y$ 条件均值为 $D_s n$，$D_s=A_s C_s^{-1}$，方差为 $A_s-A_s C_s^{-1} A_s$。这些公式由对先验协方差 $U_0$ 的高斯作平方完成得到，奇异情形按连续性。这里 $\|I-D_s\|\le C v^{-2}$ 且条件方差至多 $C v^{-2}I$。由冻结矩阵序及标量参数下的高斯支配，得
$$
     D_s V^{\rm V,per}_{C_s}D_s^\mathsf T
                     \preceq V^{\rm V,per}_{c+C_2/v^2}+C v^{-2}I.
$$
下界只需令另一份链角为零。以上全在相同周期，所有常数对 $J$ 一致。

取 $D=V^{\rm V,per}_{c+C_2/v^2}-V^{\rm V,per}_c\succeq0$。每个对角元在送周期后至多 $C/(M v^2)$，由[冻结能量行和 (5)](energy.md#温度块的指数矩)对参数积分及[周期局部极限](threshold.md#正外权与完整整数窗)。故每根链的 $T_l^\mathsf T D T_l$ 也有同阶上界，因只有四个非零分量。由 (3)，
$$
           E_s B-m\le C |J|/(M v^2)+o_{\rm per}(1).
$$
这里 $o_{\rm per}(1)$ 只使用固定的两个标量冻结端点，不需要 $s$ 变化时的周期收敛速度。把它从零积分到 $s$ 即得 (1)。

## 带荷平方差

以 $z_s(q)$ 表相应 $A_s,T'$ 的带荷比值。按[矩阵夹逼 (4)](magnetic.md#把矩阵夹逼用于带荷总质量)，
$$
      z_c^{\rm V,per}(q)\le z_0(q)\le z_s(q)
                          \le z^{\rm V,per}_{c+C_2/v^2}(q).
$$
中间一步由同一 $T'$ 的[双副本正性](../gauge/duplicate.md#和差核)，$\partial_s z_s$ 是 $B$ 的带荷二次差，非负。又有
$$
        [q;e^{s(B-m)}]'=z_s(q) E'_0 e^{s(B-m)} .
$$
因此 (2) 中第一行的左端至多
$$
     \sum w\,(z_{2s}(q)-z_0(q))
           +\big(E'_0 e^{2s(B-m)}-1\big)\sum w z_{2s}(q).
$$
第一项在送周期后由[磁矩导数 (5)](magnetic.md#把矩阵夹逼用于带荷总质量)至多 $C_j\eta$，第二项用 (1) 及统一总质量。第二行同理。
