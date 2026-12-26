# 保留整个外半环后的磁窗预测误差

研究推导，待复核。沿用[四分段核](spread.md#从四段路径检测绕数)的三维零场偶周期盒，$N\ge2$，$L$ 为充分大偶整数，$K=\mathbb E W^2$ 为一根时间绕数方差。取一段长度 $L/4$ 的内区间 $I$，在其对面留一段长度 $L/2$ 的外区间 $O$，两处间隙长度都为 $L/8+O(1)$。端点可以在自旋层或相邻层之间的高斯切面，下文明确选择。记 $\mathcal F_O$ 为外段所有自旋生成的资料，还可以包含两端的切面记录。

## 任意非负磁窗

取 $I$ 内任意非零非负系数表 $f_x$，可只用一层，也可在层内变化。记
$$
              S=\sum_{x\in I} f_x s_x,\qquad b_f=\mathbb E |S|^2 .
$$
$X$ 是固定单位轴，$S^X=X\cdot S$。给定
$$
                 0<\xi<\frac{N-1}{2(2N-1)} ,
$$
有
$$
 \boxed{\quad
     \mathbb E\left[\sup_{a\in\mathbb R}
            \Pr\left(\left.|S^X-a|\le
                    r\sqrt{\frac{b_f}{1+K}}\,\right|\,\mathcal F_O\right)\right]
                             \le C_{N,\xi}\,r^\xi\qquad (0<r\le1).
       \quad}                                                       \tag{1}
$$
这对每份外部资料都允许另取预测中心。没有把外部资料换成任意指定的确定性边界。特别地，对 $0<\kappa<\xi/2$，
$$
            \mathbb E\left[\left(
              \frac{b_f}{(1+K)\operatorname{Var}(S^X\mid\mathcal F_O)}
                        \right)^\kappa\right]\le C_{N,\xi,\kappa},   \tag{2}
$$
这里指先取括号中比值的 $\kappa$ 次幂再平均。取预测中心为条件均值，用条件 Chebyshev 即给这个比值的 $O(t^{-\xi/2})$ 上尾。

例如取 $f$ 为整个内四分段的平均权，则 $b_f\asymp \mathbb E|\bar s|^2=:b$。下界用零频贡献，上界用权至多 $C/V$ 及二点非负。零磁化点 $K=o(L)$，故对任意 $\mathcal F_O$ 可测实读数 $\widehat S$，
$$
           \sqrt{L/b}\ |S^X-\widehat S|
                           \longrightarrow\infty\qquad\text{依概率}.
$$
这相对于[逐层乘子的光滑转动](motion.md)需要两段空隙，但保留的预测资料可以是外半环的任意联合函数，而且误差尺度直接使用 $K$。

## 两个空隙的荷

空白时间步仍记 $T$，$Z=\operatorname{Tr}T^L$。取 $I$ 从一个自旋层到长度 $L/4$ 处，最后一点在 $L\equiv2\pmod4$ 时为高斯切面。两空隙长度取一个为 $\lfloor L/8\rfloor$，另一个为 $L/4-\lfloor L/8\rfloor$，按需要排列使 $O$ 两端都在自旋层。内段有界乘子 $F$、外段有界乘子 $G$，两者的模至多一。内段核的 Schatten 四范数至多 $Z^{1/4}$，外段核的二范数至多 $Z^{1/2}$，都是逐点取绝对值再用空白段积分。

在内段整体作任一内平面上的转角 $\theta$，记 $F_\theta$ 为旋转后的读数。内段核在两个端点同时作这个转动的酉变换。对任意间隙长度 $m$，其核 $B_m$ 若 $m$ 整数即 $T^m$，若半整数则按[高斯分解](spread.md#从四段路径检测绕数)取 $T^{m-1/2}G_0$ 或其伴随，$G_0G_0^*=T$。这些核均交织两端的旋转。在间隙上取 Schatten 指数 $p=L/m$，有
$$
 \begin{aligned}
      \|B_m\|_p^p &= Z,\\
      \|B_m(U_\theta-1)\|_p^p
                  &=Z\,\mathbb E|e^{\mathrm i\theta W}-1|^p
                    \le Z\,2^{p-2}\theta^2 K .
 \end{aligned}                                                       \tag{3}
$$
确实每荷上的奇异值正是相应单步本征值的 $m$ 次幂。上式对左乘也成立。将内段核转动的两个因子分别移到空隙，以差分拆开，四因子的迹 Hölder 给任意 $0<\tau<1/4$，
$$
  \boxed{\quad
      |\mathbb E(F_\theta-F)G|
                 \le C_\tau\min\big(1,(|\theta|\sqrt K)^\tau\big).
          \quad}                                                    \tag{4}
$$
这里 $2m/L\to1/4$，故只需 $L$ 充分大。精确整分时可以取 $\tau=1/4$。同一论证适用于 $\mathcal F_O$ 中保留高斯记录的情况。以 $G$ 取所有模至多一的外段函数，还给出了条件期望差的一阶范数界。

## 整个横向空间的短角平均

写 $d=(N-1)/2$，令 $Y=S/\sqrt{b_f}$，$Y_\perp$ 为其在 $X^\perp$ 上的投影。记
$$
                 F=\exp(\mathrm i u\sqrt{1+K}\,Y^X).
$$
在 $X^\perp$ 的单位球内取非负光滑紧支密度 $\psi$，积分一。给定 $0<a\le 1/4$，令 $s=a/\sqrt{1+K}$。把观察轴换成 $\sqrt{1-s^2|v|^2}\,X+s v$，所需平面转角至多 $2s$。按 (4) 对 $v$ 平均，得到
$$
 \begin{aligned}
    |\mathbb E F G|
        &\le C_\tau a^\tau+\mathbb E|H(Y)|,\\
     H(Y)&=\int \psi(v)
       \exp\left(\mathrm i u\sqrt{1+K}
          [\sqrt{1-s^2|v|^2}\,Y^X+s v\cdot Y_\perp]\right)dv .
 \end{aligned}                                                       \tag{5}
$$
由整体方向均匀，$|Y_\perp|\le4s|Y^X|$ 的概率至多 $C_N s^{N-1}$。在其余部分沿 $Y_\perp/|Y_\perp|$ 分部任意固定 $j$ 次，给出
$$
                         |H(Y)|\le C_j(1+|u|a |Y_\perp|)^{-j}.
$$
事实上指数中方括号沿该方向的导数至少 $s |Y_\perp|/2$，二阶及以上固定阶导数都至多 $C_j s^2|Y^X|\le C_j s|Y_\perp|$，故分部常数一致。对任意 $0<\gamma<d$，由[非负磁窗的投影负矩](../../../ising-to-o-n/work/non-gaussianity/cascade/radius.md)，$\mathbb E |Y_\perp|^{-\gamma}\le C_{N,\gamma}$。故 (5) 至多为 $C(a^\tau+(1+|u|a)^{-\gamma})$。

取 $a=\frac14(1+|u|)^{-\gamma/(\tau+\gamma)}$。使 $\tau,\gamma$ 分别充分接近 $1/4,d$，便得
$$
       \mathbb E\left|
          \mathbb E\left(e^{\mathrm i u\sqrt{1+K}\,Y^X}
                                      \mid\mathcal F_O\right)\right|
                              \le C_{N,\xi}(1+|u|)^{-\xi}.
$$
将区间指标由 $(\sin t/t)^2$ 的常数倍盖住，对条件特征函数先取模再在 $|u|\le 2/r$ 上积分并乘 $C r$，最后取原图期望，得到 (1)。
