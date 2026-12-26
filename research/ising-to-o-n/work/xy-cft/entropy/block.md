# 格区报告到块均值的幂增长精度

三维零场自由 XY，$\beta_\chi$。取[非零全格距极限](../normalization.md)及[严格端点](../endpoint/strict.md)。格距 $a=L^{-1}$，观测区为固定有界长方体或立方壳 $D$，按格心划分。$S$ 是 $D$ 内全部真角，$U_i=a^{3/2}\phi_a(ia)$。固定 $0<\kappa<1$，把 $D$ 按[高频重叠](../risk/high.md)的格宽 $L^{1-\kappa}$ 分块，$\Pi$ 是逐块逐色平均。用 $X$ 表观测区外的真记录或其任意私有随机化。取

$$
       Y=\sqrt t\,U+W,\qquad Y_0=\Pi Y,\qquad W\ \text{为标准高斯}.
$$

另设 $X$ 与 $S$ 有如下反射范数界。以 $dx$ 为 $S$ 的积 Haar 概率，$\mu$ 为 $X$ 的真实律，令 $k_x(X)$ 为 $S$ 给定 $X$ 后在 $x$ 处的密度。要求

$$
             Q=\int \|k_x\|_{L^2(\mu)}\,dx\le C.                    \tag{1}
$$

若 $X$ 为整张坐标面及其另一侧，这就是[镜像对角积分](diagonal.md)的一致有界性。对于任意正距分离的 $X,D$，在标准柱曲率一致有界时，[真分隔壳](../../ising-ii/compact.md)给出 (1)。确实，若联合律被 $Kq_S\otimes q_X$ 支配，则 $\mathbb E_\mu\|dP(S\mid X)/dq_S\|_2^2\le K$，故 $Q\le\sqrt K$。改变 $S$ 的支配测度不改变 $Q$。

存在 $\eta,\delta>0$ 使对 $0\le t\le L^\eta$ 有

$$
   \boxed{\quad
     \int \left\|
       \frac{dP(Y\mid X)}{d\gamma}(y)
        -\frac{dP(Y_0\mid X)}{d\gamma_0}(\Pi y)
         \right\|_{L^2(\mu)}d\gamma(y)\le C' L^{-\delta}.
                   \quad}                                          \tag{2}
$$

$\gamma$ 是纯噪声律，$\gamma_0$ 是其投影。因而只读每个块一个两分量积分，权为 $\sqrt t$，在真 $X$ 的预测误差和平方根熵上可以代替全分辨率的同精度报告。熵结论另用原密度迹界，见末节。即使 $\kappa$ 很小，仍有某个正的 $\eta$。这里没有给 $\eta$ 接近 $3-2\Delta$ 的结论。

## 仅对坏的样本对使用整份指数

设 $\widehat P$ 为先抽 $X$ 再按条件律独立抽 $S,S'$ 的联合律，$P_0$ 为 $S$ 真实边缘的两份独立乘积。由 Gram 表示及[共享场 (1)](shared.md)同样的 Cauchy，

$$
          \int (d\widehat P/dP_0)^{3/2}\,dP_0\le Q,
$$

左边取 $(S,S')$ 的边缘。写
$$
          O=U\cdot U',\quad O_0=\Pi U\cdot\Pi U',
              \quad O_h=O-O_0 .
$$

由[全阶阶乘增益](../arm/moment.md)及[高频重叠 (2)](../risk/high.md)，有 $B,\rho<\infty$、$c>0$ 使

$$
 \mathbb E_0 e^{s|O|}\le C e^{C s^\rho}\quad(s\ge1),
        \qquad \|O_h\|_{L^n(P_0)}\le C n^B L^{-c} .                  \tag{3}
$$

第一式将 $\mathbb E_0 O^{2k}=\|\mathbb E U^{\otimes 2k}\|^2$
代入 $\cosh$ 的级数，按阶乘增益用 Stirling；$\rho$ 可取得很大。第二式中增大 $B$ 无妨。取 $n=\lfloor L^{c/(4B)}\rfloor$，$D_h=\{|O_h|>L^{-c/2}\}$，则 $\Pr_0(D_h)\le e^{-L^{c/(4B)}}$ 对大 $L$ 成立。故取充分小的 $\eta>0$，满足 $\eta<c/4$、$\eta\rho<c/(4B)$，有

$$
       \sup_{t\le L^\eta}
        \mathbb E_{\widehat P}[\mathbf1_{D_h}e^{tO}]
                \le Q^{2/3}(\mathbb E_0 e^{6tO})^{1/6}
                                 \Pr_0(D_h)^{1/6}
                  \le C e^{-c' L^{c/(4B)}}.                          \tag{4}
$$

只对 $D_h$ 才付增长的指数矩。在其余样本对上不对低频似然作二阶积分。

具体地，令 $f(y),f_0(y_0)$ 为 (2) 中两个 $L^2(\mu)$ 值密度，$y=y_0+y_h$ 正交分解。令
$$
       L_0(y_0,U)=\exp(\sqrt t\,y_0\cdot\Pi U-t\|\Pi U\|^2/2).
$$
固定 $y_0$，先对 $y_h$ 积分并用 $\int f\,d\gamma_h=f_0$，得到
$$
 \begin{aligned}
 \int\|f(y)-f_0(y_0)\|_2^2\,d\gamma_h
 &=\mathbb E_{\widehat P}
      [L_0(y_0,U)L_0(y_0,U') (e^{tO_h}-1)]\\
 &\le C L^{-c/4}\|f_0(y_0)\|_2^2+
      \mathbb E_{\widehat P}
         [\mathbf1_{D_h}L_0(y_0,U)L_0(y_0,U') e^{tO_h}].
 \end{aligned}                                                      \tag{5}
$$
对首项开方后用
$$
       \int\|f_0(y_0)\|_2\,d\gamma_0
        \le \int \|k_x\|_2
                  \left(\int L_0(y_0,U(x))d\gamma_0\right)dx=Q .
$$
末项开方后用 Jensen，在内部对 $y_0$ 积分恰好得到 (4)。这就证明 (2)，例如可取 $\delta=c/8$。若先对整份 $f$ 的平方积分使用 (3)，一般只能直接保留对数幂级的精度增长。

## 预测与熵

以 $\widetilde Y$ 表在 $Y_0$ 的正交补上补独立标准高斯。式 (2) 立即给
$$
 \|P(X,Y)-P(X,\widetilde Y)\|_{\rm TV}\le C L^{-\delta},
 \qquad
 \mathbb E\|P(X\mid Y)-P(X\mid Y_0)\|_{\rm TV}
                                  \le 2 C L^{-\delta}.
$$
第一式在右端任意再处理后保留，第二式由两个联合律及两个报告边缘的三角不等式得到。对[反射标量](shared.md)则有 $0\le R_a(t)-R_{a,\Pi}(t)\le C L^{-\delta}$。整个结论也适用于把 $X$ 改成任意私有通道输出，因条件平均在 $L^2$ 中收缩。

若 $P(X,S)$ 对某乘积概率的密度迹范数一致有界，特别是标准柱曲率有界且两区有固定间隙时，[先读后开方](read.md)的迹范数收缩和[连续模](continuity.md)给出
$$
       \sup_{0\le t\le L^\eta}
           |S_{\sqrt{P(X,Y)}}-S_{\sqrt{P(X,Y_0)}}|
                     \le C L^{-\delta/2}\sqrt{\log(2L)}.
$$
两种开方的右侧均提升到同一高斯空间，第一式的总变差给出 Hilbert 空间距离。该估计没有给出更高精度下对全部真角的预测。特别地，[原格精度尾 (L)](shared.md)仍要排除信息在越来越高的精度出现。
