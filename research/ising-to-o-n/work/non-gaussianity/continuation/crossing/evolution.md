# 跨行求解后，线性预测能付多少逐根协方差

**研究推导，待复核。** [固定分辨率的混合测试](../beyond/mixed.md)可以消去受限的早期试探。这里用实际磁腿满足的全部矩阵方程，不作分块截断。得到一个任意精度、含显式非线性修正的恒等式 (5)，以及沿 W 的逐根绝对值结论 (9)。它们还给出[剔除线性预测的全程检验](residual.md)。

## 单位和结论所用的过程

用[矩阵稿](screen.md)的 $D,a_i,\delta,B,\Gamma,R_s,\Gamma_s$，以及[连续旋转](../beyond/joint.md#记号)的 $r_i,\iota_i,\pi_i,p_i,D_{ij}$。全文用磁精度 $s$，把原过程取在 $t=s/(ng)$，包括 $p_i$ 和 $D_{ij}$，不改其值的单位。报告和预测则重新缩放为
$$
 y=Y_D/\sqrt{ng},\quad dO=y\,ds+dW,\qquad
 \widehat y^{\,i}(s)=\mathbb E_{\pi_i}[y\mid\mathcal F_s],\qquad
 m(s)=\Gamma_s O(s).
$$
即 $O$ 是原报告乘 $\sqrt{ng}$。$m$ 是未偏置律下的最佳线性预测。普通桥律 $\pi_i$ 是原 $Y$ 边缘按 $\mathbb E[X_i M\mid Y]/a_i$ 偏置后附独立噪声，$a_i=\mathbb E X_i M$。$\widehat y^{\,i}$ 与 $m$ 均为整列向量。定义
$$
 \begin{aligned}
 A_{ij}(s)&=\frac{a_i}{\sqrt{ng}}\,
          \mathbb E_{\pi_i}[p_i(s)\widehat y^{\,i}_j(s)],\\
 A^{\rm lin}_{ij}(s)&=\frac{a_i}{\sqrt{ng}}\,
          \mathbb E_{\pi_i}[p_i(s)m_j(s)],\qquad
 E(s)=A(s)-A^{\rm lin}(s).
 \end{aligned}
$$
在有限图上 $a_i,u_i>0$。据[联合费用 (2) 至 (4)](../beyond/joint.md#正的剩余量)，$p_i$ 是 $\pi_i$ 下从零出发、直至无穷二阶有界的鞅，且
$$
 \sum_i u_i a_i\,\mathbb E_{\pi_i}p_i(\infty)^2\le\delta,\qquad
 \frac{\mathbb E D(s)}{ng}=B-A(s)-A(s)^\top.                         \tag{1}
$$
第一节至 (5) 是有限图恒等式，无需空间假设，甚至 $ng$ 也可取任意正精度单位。

## 只用报告的一次式即可闭合矩阵递推

把 $O(s)$ 分成桥律下的创新布朗运动和 $\int_0^s\widehat y^{\,i}(v)dv$，以 $p_i(s)$ 配对。创新项按磁精度的系数为 $D_{ij}/(r_i\sqrt{ng})$，由桥律换回原律后，乘上外因子得到 $\mathbb E D_{ij}/(ng)$。漂移项按鞅性质得到 $\int_0^s A_{ij}(v)dv$。再右乘 $\Gamma_s$，用 (1) 即有
$$
            A^{\rm lin}(s)=
                \int_0^s [B-A(v)^\top]\,dv\,\Gamma_s .              \tag{2}
$$
这里的转置来自 $D$ 的对称性。逐行单独解标量方程一般会少掉此项。

设 $U(s)=B-A^{\rm lin}(s)-A^{\rm lin}(s)^\top$。用 $\Gamma_s'=-\Gamma_s^2$，
$$
  (A^{\rm lin})'=(U-E^\top)\Gamma_s,\qquad
  U'=-U\Gamma_s-\Gamma_s U+E^\top\Gamma_s+\Gamma_s E .
$$
以 $1+s\Gamma$ 从两侧相乘后求导。记
$L_{s,T}=(1+s\Gamma)R_T=1-(T-s)\Gamma_T$，得到
$$
 U(T)=R_T B R_T+
    \int_0^T\big(L_{s,T}E(s)^\top\Gamma_T+
                         \Gamma_T E(s)L_{s,T}\big)ds .               \tag{3}
$$
所有传播矩阵 $L_{s,T}$ 都是正半定收缩。

给任意确定的对称矩阵 $\Lambda$，定义每行不同的读数
$$
 F_i^\Lambda(T)=(\Lambda m(T))_i+
     \int_0^T\big[L_{s,T}\Lambda\Gamma_T
                      (\widehat y^{\,i}(s)-m(s))\big]_i ds.         \tag{4}
$$
取 (3) 与 $\Lambda$ 的内积，把积分内的 $p_i(s)$ 换成 $p_i(\infty)$，可得
$$
 \boxed{\quad
  2\sum_i\frac{a_i}{\sqrt{ng}}\,
         \mathbb E_{\pi_i}[p_i(\infty) F_i^\Lambda(T)]
              =\langle B-R_T B R_T,\Lambda\rangle .
 \quad}                                                            \tag{5}
$$
这里 $\Lambda$ 与 $\Gamma$ 无需交换。特别注意积分内的两个乘子，左侧是 $L_{s,T}$ 而右侧是 $\Gamma_T$。积分按行使用各自的普通桥预测，毋须知道磁腿。$p_i(\infty)$ 也可换成 $p_i(T)$。

## 不含指数损失的误差

现加上[矩阵稿的假设](screen.md#两个范数)及其 (2)，并设 $a_i\asymp\sqrt g,\ u_i\asymp1/(n\sqrt g)$。定义
$$
 \varepsilon(s)=\sup_{i\in D,\ \|v\|_2\le1}
       \|v^\top(\widehat y^{\,i}(s)-m(s))\|_{L^2(\pi_i)} .
$$
这里 $v$ 为确定向量，可依赖行、时间和格距。令 $\Lambda$ 遍历对角收缩，(5) 给出
$$
 \boxed{\quad
 \sum_i|A^{\rm lin}_{ii}(T)|
   \le C T\delta^{1-\kappa/3}
          + C\sqrt\delta\,\|\Gamma_T\|_{\rm HS}
                           \int_0^T\varepsilon(s)ds .
 \quad}                                                            \tag{6}
$$
确实右侧第一项用[确定收缩 (3)](screen.md#任意精度不要求二荷比的正底)。积分项用 (1) 和 Cauchy，因 $a_i/(ng u_i)\le C$，各行预测误差二阶范数平方和至多为
$\varepsilon(s)^2\|L_{s,T}\Lambda\Gamma_T\|_{\rm HS}^2$，即得第二项。由该文 (4)，其时间前因子还随 $T$ 按幂衰减。

为回到实际预测，记
$$
  I_i^0=\mathbb E[X_i Z_i M Z_u],\qquad d_i=I_i^0/a_i,\qquad
  Z_i^*(s)=\sqrt{ng}\,\widehat y_i^{\,i}(s)/d_i,
  \qquad c_i(s)=\sqrt{ng}\, m_i(s)/a_i .
$$
$Z$ 为第三根实轴。允许各行任选停时 $\tau_i\le T$。令
$$
       \rho(T,\tau)^2=\frac1n\sum_i
              \mathbb E_{\pi_i}|Z_i^*(\tau_i)-c_i(T)|^2 .
$$
以 $p_i(T)$ 配对并在第一项作可选停止，(6) 再给
$$
 \sum_i\frac{a_i^2}{ng}\left|
      \mathbb E_{\pi_i}[p_i(\tau_i)Z_i^*(\tau_i)]\right|
 \le C T\delta^{1-\kappa/3}+
       C\sqrt\delta\left(\rho(T,\tau)
              +\|\Gamma_T\|_{\rm HS}\int_0^T\varepsilon(s)ds\right).
                                                                    \tag{7}
$$
至此不使用 W。对大精度，(5) 通常比 (7) 更值得用，因其保留预测误差的方向和符号。


## W 下各行取绝对值仍趋零

采用[公共时钟 (6)](../further/clock.md#在普通桥下保留正确的振幅)的全部假设，即 W、可积二荷纪录及磁链子列，取上述带正底的窗。用那里的逆时钟 $\tau_i=v(T)$，每个固定 $T$ 有
$$
    \rho(T,\tau)+\int_0^T\varepsilon(s)ds=o_T(1).                   \tag{8}
$$
第一项直接用所引 (6)。$c_i(v(T))$ 可换成 $c_i(T)$，因两者只在桥概率趋零的集上相异，且有一致高于二阶的矩。为见高矩，$\sqrt{ng}\,\Gamma(i,\cdot)/a_i$ 的二范数有界，乘 $R_s$ 仍有界，关于 $s$ 的一阶导数亦然。沿路径 $O(s)=sy+W(s)$，信号部分用下述确定方向矩界及时间积分控上确界，噪声部分用分部积分和布朗极大值。

对第二项，对每个固定 $s$ 和任意移动的单位向量 $v$，沿用[混合稿 (5) 的额外报告论证](../beyond/mixed.md#公共时钟上的证明)。具体地，在 $s$ 以后再读精度一。两段报告的联合律在普通桥与原律下总变差趋零，由 $s+1$ 处桥密度的二阶收敛。任意确定单位方向的 $y$ 投影在这两律下有一致的各阶矩，因为额外报告按[密度界 (1)](../beyond/strength.md#结论)可用 Hölder 与标准高斯比较，再减去独立噪声。$v^\top m(s)$ 同样有高矩，界在 $s\le T$ 一致。故对所有第一段绝对值至多一的测试，乘以额外报告在 $v$ 上的投影或 $v^\top m(s)$ 后，换律误差仍一致趋零。原律的预测差二阶趋零由[整盒后验 (2)](../../replica/noise.md#结论)。取上确界先得桥律一阶收敛，再插值得二阶收敛。由此 $\varepsilon(s)\to0$，一致矩界允许积分。

$\delta\to0$ 由 W，$1-\kappa/3>1/2$，故
$$
 \boxed{\quad
   \sum_i\frac{a_i^2}{ng}
      \left|\mathbb E_{\pi_i}[p_i(v(T))Z_i^*(v(T))]\right|
                        =o_T(\sqrt\delta).
 \quad}                                                            \tag{9}
$$
同样有 $\sum_i|A^{\rm lin}_{ii}(T)|=o_T(\sqrt\delta)$，此句在确定时刻成立。式 (9) 不限制试探次数。它使用实际磁腿的跨行方程，仅有 $p_i$ 的能量界和各自逐点配平没有给出这个量级。也没有使用 $d_i/a_i$ 有正下界。

## 周期极限的含义

以上涉及 $p_i$ 的全格结论可解释为先固定 $R$ 取周期体积极限，再取所列格距极限。给出细节以避免只凭自旋弱收敛断言随机积分收敛。令 $\xi_i=(X_i M)$，$\zeta=M^2$。在原物理时间下，将[联合稿 (1)](../beyond/joint.md#记号)中的 $dW_i$ 写成 $dO_i-Y_i dt$。于是
$$
 r_i p_i=\widehat{(\zeta-V_0)Y_i}
     -\sum_{j\in D}\widehat{\xi_j Y_i}\int_0^t p_j\,dO_j
     +\sum_{j\in D}\widehat{\xi_j Y_iY_j}\int_0^t p_j\,dt .
$$
帽子只需有限个真实自旋的边缘。以 Wiener 报告为共同参考，在有界时间、报告值有界的紧集上，每个系数及其报告导数一致收敛。理由是似然为 $\exp(O^\top Y_D-t|Y_D|^2/2)$，所有自旋有界，$r_i$ 在紧集上一致有正底，由 $u_i>0$ 和给定 $Y$ 的横向二点非负，或给定剩余坐标后第一轴符号的铁磁性可得。极限亦然。以上是关于两个积分向量的线性随机方程。停在报告离开紧集时，用布朗极大值和 Gronwall 得各有限时段上的一致依概率收敛，随后放开紧集。逆时钟亦收敛，因为积分速率至少为一且局部一致收敛。原律和桥律在固定 $R,T$ 的报告密度有一致高矩，故收敛可换回这些律。(1) 的二阶界保证乘有界预测的期望收敛，线性读数可再用其高矩截断。全格过程继承鞅性质及二阶界。由此 (5) 至 (9) 的有限时间读数均可在极限上使用。涉及无限时间的 (5) 只需把 $p_i(\infty)$ 换成 $p_i(T)$，后文的全程费用则直接取有限图不等式的极限。
