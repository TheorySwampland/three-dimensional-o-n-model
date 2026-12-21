# 逐渐变薄的真观测区上必有正曲率

取[薄区单窗估计](thin.md)的三维临界 XY 自由态及增长前提
$$
       X=X_R,\qquad X_j/X\le C_0(j/R)^{3/2}\quad(1\le j\le R).
$$
令
$$
       A_R=2+\max_{j\le R}X_j/j^{3/2},\qquad
       \Gamma_R=A_R^4\log^{3/2}(2+R).
$$
以下结论不要求高斯极限，也不要求整面预测与整面线性预测有间隙。代价是使用的观测集随 $R$ 改变。

## 结论

取 $H=H_R\to\infty$，$H\le cR$，其中 $c>0$ 为小常数。记 $r=\limsup_R\log\Gamma_R/\log H$。设 $r<1/4$，取
$$
    0<\alpha<\tfrac23(1-4r),\qquad v=H^{-\alpha},\qquad
    1<\kappa<\frac{\frac43(1-r)-\alpha}{1-\alpha/2}.
                                                                    \tag{1}
$$
有一个确定的长方体壳 $D$，支在一固定有界宏观过去薄盒内，壳厚为 $\asymp vR$ 个格层。对 $U_D=(s_i/\sqrt X)_{i\in D}$，观察 $Y_s=s U_D+W_s$，$W$ 为独立实布朗运动，记 $C_s=\operatorname{Cov}(U_D\mid Y_s)$。有常数 $a=c_1/\sqrt v$ 及确定时刻 $a\le s_R\le H$，使
$$
 \boxed{\begin{aligned}
     \Pr\left\{\sup_{a\le s\le H}s\|C_s\|_{\rm op}>\kappa\right\}
                   &\ge c_\kappa H^{-\kappa(1-\alpha/2)},\\
     \Pr\{s_R\|C_{s_R}\|_{\rm op}>\kappa\}
                   &\ge c_\kappa H^{-(5/2-\alpha)-\kappa(1-\alpha/2)} .
 \end{aligned}}                                                      \tag{2}
$$
在标准坐标 $Y_s/\sqrt s$ 中，报告对数密度的 Hessian 是 $s C_s-I$。当 $r=0$ 时可让 $\alpha$ 接近 $2/3$、$\kappa$ 略高于一，第一行概率指数可接近 $2/3$，第二行可接近 $5/2$。若更看重曲率大小，可取小的 $\alpha>0$，此时允许的 $\kappa$ 接近 $4/3$。这些都是对真实观测律的下界。

## 取条件预测变化较少的一段

取任意固定的非零非负光滑正时间窗 $w$。记 $U=Z_R(w)$，$P$ 为给定全部真过去的条件期望。则 $\|PU\|_2\ge c_w>0$。事实上[整面反射 (3)](../mirror/window.md)把平方范数写成两镜像磁窗的配对，用[纪录处的位置比较](../../large-charge/conedrop.md#纪录处的轴差分)中只依赖单尺度增长的二点下界，在固定正比例的分离距离上 $G\gtrsim X/R^3$，即得结论。

取固定的 $\eta<c_w/10$，使用[磁窗附近厚壳构造](../speed/curvature.md#更弱精度的厚壳)中的嵌套长方体 $D_i$，$0\le i\le L$，$L\asymp R$，$M_i=\mathbb E[U\mid s_{D_i}]$，$\|M_i-PU\|_2\le\eta/4$。基本壳厚取
$$
 h=\left\lceil K A_R^2(H/X)^{-2/3}\log(2+R)\right\rceil,\qquad
        h/R\lesssim_K(\Gamma_R/H)^{2/3}=o(v).
$$
$K$ 固定充分大。对每个基本壳 $D_{i+h}\setminus D_i$，$i=0,h,2h,\ldots$，记 $T_i$ 为只由该壳上强度 $H$ 的报告预测 $U$ 的条件均值。由该文的分隔和望远镜求和，
$$
                  \sum_i\mathbb E|T_i-M_i|^2\le C_w .
$$
分成每段 $n=\lfloor v L/h\rfloor$ 个连续壳，最后不足一段的略去。完整段数至少 $c/v$。选其中一段，使本段误差平方和至多 $C_w' v$，$D$ 即取这段的并。

与[厚壳平均](../posterior/shell.md#消去独立观测噪声)一样，令 $\mathcal W$ 为本段各 $T_i$ 投影到半径 $B$ 圆盘后的平均，$V=\mathbb E[\mathcal W\mid (s_i)_{i\in D}]$。截断误差用 $U$ 的四阶矩界，取 $B$ 充分大。因为 $n\to\infty$，有 $|V|\le B$、$\|V-PU\|_2\le\eta$。给定真自旋后的各壳噪声独立，故
$$
    F(H)=\mathbb E\operatorname{Var}(V\mid Y_H)
       \le\mathbb E|\mathcal W-V|^2
       \le C v/n^2
       \le C v^{-1}(\Gamma_R/H)^{4/3}.                               \tag{3}
$$
仅在全段求和前先取误差小的连续子段，才能在分母中只损失一个 $v$。

另一方面，$D$ 包含于六个厚度 $O(v)$ 的宏观坐标层之并，$Y_a$ 只用过去和独立噪声。因此选 $c_1$ 小，由[单窗估计 (1)](thin.md)有
$$
     \|\mathbb E[PU\mid Y_a]\|_2=\|\mathbb E[U\mid Y_a]\|_2=o(1).
$$
对 $V$ 用投影压缩即得 $F(a)\ge c_2>0$。这一步利用了真实预测 $PU$ 的范数下界，允许 $PU$ 完全属于线性包。

## 两种时间

由 (1)、(3)，$F(H)=o((a/H)^\kappa)$。[停止公式](../posterior/hazard.md#同一个停止公式)取累计阈值 $\kappa\log(H/a)+1$，即给出 (2) 第一行。

给出固定时刻所需的上界。对于上述 $D$，在[似然幂界 (2)](renyi.md)中可将 $T=2H$ 时的 $L_R(T)$ 改成
$$
                 C (1+vH)(H^{3/2}+H\log(2R)).
$$
实际上先按 [精度凸性 (3)](renyi.md#有限维精度凸性) 把六个坐标层分开，每点只分配给一层，单层精度乘六。在各层分别用其法向分带，每份只需 $O(1+vH)$ 条带。按[单带估计 (6)](renyi.md)和该文 Hölder 乘积即得。这里可将 $H\le cR$ 中的 $c$ 先减小以容纳精度放大。因为 $vH\to\infty$ 且 (1) 给 $\log R\lesssim H^{1/6}$，新上界为 $O(vH^{5/2})$。由[历史极大估计](tail.md#历史极大值)原证，除去积分费用 $O(H^{-10})$ 的上尾后，$s\|C_s\|_{\rm op}$ 可统一用 $C vH^{5/2}$ 控制。

故[确定时刻的积分](tail.md#固定阈值的必要概率)给
$$
       c_2 a^\kappa\le H^\kappa F(H)
        + C v H^{5/2}\int_a^H s^\kappa
                \Pr\{s\|C_s\|_{\rm op}>\kappa\}\frac{ds}{s}+o(1).
$$
代入端点即得 (2) 第二行。论证没有把此壳的条件协方差下界传给扩大的观测集，增加报告时最大特征值并无这样的逐样本单调性。
