# 从一色高频记录恢复原格的低频与未知位移

**原格定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 假设 [W](../normalization.md)。记 $q=2\Delta$，[真二荷指数](../endpoint/coincidence.md)满足 $1<q<D_2<3/2$。下文只用一色实磁记录。报告可以缺少一张维数随盒长按正幂增加的低频表。即使缺失部分是由全部自旋选出的随机函数，仍能从其余数据按幂精度恢复。不需标准柱曲率、单盒磁恢复或磁场共形。

## 一张实际表

取 $R=2^n$，$G(x)=E[s_0\cdot s_x]$，在 $D=[0,1)^3$ 上写格胞常值场
$$
        X(x)=\frac{s^1_{\lfloor R x\rfloor}}{\sqrt{G(Re_1)}},
          \qquad v=E X(x)^2=\frac1{2G(Re_1)} .
$$
记 $P_j$ 为在边长 $2^{-j}$ 的二进小立方体上分别取空间平均，$X_j=P_j X$，$\sigma_j^2=E X_j(x)^2$ 与小立方体无关。只给 $Y=X+U$，$U=P_n U$ 允许是原样本及其它随机性的任意函数。以下混合范数同时对样本和 $D$ 内 Lebesgue 测度取。假设
$$
       \frac{\Delta^2}{D_2-\Delta}<\alpha<\Delta,\qquad
       \|U\|_2+\max_{0\le j<n}2^{\alpha j}\|U-P_j U\|_2\le A .
                                                                    \tag{1}
$$
所取区间非空。若有更高的正则度，降低 $\alpha$ 即可。

取
$$
      1-\frac{\alpha}{\Delta}<\lambda<
                \frac{D_2-q}{D_2-\Delta},\qquad
       m=\lfloor\lambda n\rfloor,\qquad k=\lfloor m/3\rfloor .
$$
记 $[u]_B=\max(-B,\min(B,u))$。对某个充分小的 $\kappa>0$ 取 $B=R^\kappa$，定义
$$
        \widehat U=P_k\!\left[
            \left[\frac{P_m Y}{\sigma_m}\right]_B
                    \frac{P_m(Y^2-v)}{2\sigma_m}\right] .
$$
存在 $\eta>0$，仅依赖指数选择及模型，使
$$
             \boxed{\qquad
             \|\widehat U-U\|_1\le C(1+A)^2 R^{-\eta}.
             \qquad}                                                 \tag{2}
$$
因此 $Y-\widehat U$ 在所有绝对值至多一的窗上恢复 $X$，允许同时取窗的上确界。所需的 $v$ 和 $\sigma_m$ 只用原格二点。

## 三个尺度估计

写 $o(n)$ 表绝对值除以 $n$ 趋零的确定量，以下一致于 $0\le j\le n$。由 W 下的[轴向正规变化](../normalization.md#标度和指数)和立方体内二点平均，
$$
                   \sigma_j=2^{\Delta j+o(n)},\qquad
                    \|X_j/\sigma_j\|_p\le C_p .                     \tag{3}
$$
第二式由单色 Wick。第一式也可直接用二进半径的对数增量求和，格胞等宽且 $X_j$ 对一整个原格小盒取平均。

第二个估计使用真格点而不作磁点裂。$X^2-v=(\Re z^2)/(2G(Re_1))$，$z=s^1+\mathrm i s^2$，由转动不变性，
$$
       E[(X(x)^2-v)(X(y)^2-v)]
            =\frac{E[z_{\lfloor R x\rfloor}^2
                       \bar z_{\lfloor R y\rfloor}^2]}{8G(Re_1)^2}.
$$
[真二荷正规变化](../pole/harmonic.md#结论)给
$$
          \|P_m(X^2-v)\|_2
                     \le 2^{-n(D_2-q)+mD_2+o(n)} .                  \tag{4}
$$
确实，原格半径 $L$ 的二荷盒平均二阶矩至多 $C E[z_0^2\bar z_{L e_1}^2]$。由二荷二点的分离紧集一致收敛，把每一壳的二荷二点以同半径轴值的常数倍作上盖。取小的 $\epsilon>0$，以 $2D_2+\epsilon<3$ 求和至 $L$ 即得。用 $L=2^{n-m}$ 给出 (4)，已包括真格点重合项。

第三个估计只用普通二点。任取 $0<q'<q$，有
$$
       \left\| P_j\left(X_m^2/\sigma_m^2-1\right)\right\|_2
                 \le C_{q'} 2^{-q'(m-j)}\qquad (j\le m).            \tag{5}
$$
事实上两个 $m$ 胞的磁平均 $Z_1,Z_2$ 有
$0\le\operatorname{Cov}(Z_1^2,Z_2^2)\le2(E Z_1 Z_2)^2$，
分别由 Ginibre 和单色 Wick。相隔 $d$ 个胞宽时 $|E Z_1 Z_2|/\sigma_m^2\le C(1+d)^{-q'}$，由原格二点正规变化对整段二进尺度求和。因 $2q'<3$，按 $j$ 胞内所有 $m$ 胞求和即得 (5)。

## 二进差分消去未知位移

写 $U_j=P_j U$，$\delta_j=P_j-P_{j-1}$。有逐样本恒等式
$$
         P_m(XU)-X_m U_m
                    =\sum_{j=m+1}^n P_m[(\delta_j X)(\delta_j U)] .
                                                                    \tag{6}
$$
这是在每一级先取上一级的空间平均，两个交叉项均消掉，不需要样本之间独立。故按 (1)、(3)，
$$
      \|P_m(XU)-X_m U_m\|_1
                  \le C A\,2^{n(\Delta-\alpha)+o(n)} .
$$
将 $P_m(Y^2-v)$ 展开成 $P_m(X^2-v)+2P_m(XU)+P_m(U^2)$，再除以 $2\sigma_m$，得到
$$
  \left\|\frac{P_m(Y^2-v)}{2\sigma_m}
                      -\frac{X_m}{\sigma_m} U_m\right\|_1
      \le C (1+A)^2 2^{-\eta_0 n+o(n)}
$$
其中可取
$$
      \eta_0=\min\{D_2-q-\lambda(D_2-\Delta),\
             \alpha-(1-\lambda)\Delta,\ \lambda\Delta\}>0 .
$$
这一步使用的是 (4) 的真二荷增益。取 $0<\kappa<\eta_0/4$，乘以所用截断因子和再取 $P_k$ 后误差仍有严格幂。

令 $Z=X_m/\sigma_m$。剩下的乘积用 $Z^2 U_m$ 代替，其一次范数代价至多
$$
       3 E\int_D |U_m| Z^2\mathbf1_{\{|Z|>B/2\}}
                     + C B\|U_m\|_2^2/\sigma_m .
$$
这是在 $|Z|\le B/2$ 时用截断函数的一阶差，在余下时直接用 $B\le2|Z|$。由 (3) 第一项至多 $C A/B$。最后用 (1)、(3)、(5) 得
$$
    \|P_k(Z^2 U_m)-U\|_1
      \le C A\left(2^{-\alpha k}+2^{-q'(m-k)}\right) .
$$
确实先把 $U_m$ 换成 $U_k$，再把 $U_k$ 提出空间平均。合并各项即得 (2)。

## 可以消去多少低频

取 $j=\lfloor\epsilon n\rfloor$，直接给出 $Y=(I-P_j)X$，只有每个 $j$ 胞内部的差，所有胞的均值都未知。对 $U=-P_j X$，(3) 使 (1) 的 $A$ 至多为 $C 2^{(\Delta+\alpha)j+o(n)}$。固定足够小的 $\epsilon>0$，(2) 仍有严格幂，故可同时补回 $2^{3j}$ 个均值的一次空间平均误差。若要求对所有均值取最大绝对误差，再将 $\epsilon$ 缩小，使这个界能多支付 $2^{3j}$。对每个颜色分别处理即可恢复双轴表。

同一估计允许先给全部观测，再任意选择低频改值，只须最后仍满足 (1)。这不保证在给定真实报告加独立白噪声后能以同样精度恢复缺失方向。证明中的关键乘积 $Y^2$ 用到了未加噪的原格测量。
