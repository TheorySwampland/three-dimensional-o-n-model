# 端点预测沿整段报告同时逼近

**研究推导，待复核。** 在[带分母预测](score.md)的假设下，任意固定有限 $N\ge3$，周期磁化率端点 $\beta_*$，$R g_R$ 有正下界，允许 $q_R=b_R/g_R\to0$。利用[最大特征值](perron.md)把时间积分下的结论提升到整程上确界。以下期望均按**原报告律**。

## 结论

取 $T>0$ 固定。物理精度为 $t/(ng)$，$0\le t\le T$，$n=R^3,\ g=g_R$。取同一布朗耦合。仍用[移动根](root.md)的原格点单位，令
$$
    a_i(t)=\widehat{X_iY_i X_f},\qquad
    \iota_i(t)=\widehat{X_i Z_i X_f Z_f},\qquad
                  c_i(t)=m_i^{\rm lin}(t)/r_i^0 .
$$
记 $\rho_t=\iota_i(t)/I_i^0$。有某个固定 $\eta>0$，允许依赖 $T$，使
$$
 \boxed{\quad
    \sup_{i\in D}\mathbb E\sup_{t\le T}\left[
        \left|\frac{a_i(t)}{\iota_i(t)}-c_i(t)\right|^\eta+
        \left|\frac{a_i(t)^2}{I_i^0\iota_i(t)}-c_i(t)^2\right|^\eta
                                            \right]\ \longrightarrow0 .
       \quad}                                                       \tag{1}
$$
未证明可取 $\eta=1$。另有对每一时刻的加权均方结论。按[一访矩阵](perron.md)取 $\lambda_t=\lambda_{\max}(K_t)$，则
$$
      \boxed{\quad
       \sup_{i\in D,\ t\le T}
        \mathbb E\frac{|a_i(t)/I_i^0-c_i(t)|^2}{(1+\lambda_t)^4}
                                              \longrightarrow0 .
            \quad}                                                  \tag{2}
$$
下文所有收敛均一致于所选的移动根，不在一份样本上对所有根同时取上确界。

## 原报告律下的鞅

用小写坐标与小写单位的 $f$，同[端点报告](terminal.md#结论)。报告写成 $O(t)=t y_D+W(t)$，记 $B=\mathbb E[y_Dy_D^{\mathsf T}]$。定义
$$
       J(t)=(K_t f)|_D,\quad J_0=J(0),\quad
       U_t=a_i(t)/I_i^0,\quad c_t=J_0^{\mathsf T}(I+t B)^{-1} O(t).
$$
$J$ 与 $U$ 是鞅，且 $2J=\rho P$。[一访报告总变差](visitnoise.md#结论)及末时密度比的鞅极大值不等式给 $\sup_{t\le T}|\rho_t-1|\to0$ 依概率成立。再用[端点二范数 (3)](score.md#从端点一阶误差到散度)并将历史律换回原报告律，得
$$
          \sup_{t\le T}\|J(t)-J_0\|\to0,\qquad
              \int_0^T\sum_l\|\partial_l J(t)\|^2dt\to0
                                   \quad\text{依概率}.               \tag{3}
$$
第二项由在偏差达到 $\epsilon$ 时停止的鞅等距得到，$\partial_l$ 是对 $y_l$ 的实源微分。用[最大特征值微分 (1)、(3)](perron.md#整程的某个正幂)，在每份报告上
$$
         \|J(t)\|\le C\lambda_t,\qquad
       \sum_l\left(\|\partial_l J(t)\|^2+|\partial_l\lambda_t|^2\right)
                         \le C\lambda_t^2\|G(t)\|_{\rm op} .          \tag{4}
$$

在 $c_t$ 中用 $J_0$ 代替 $c_i$ 所需的确定向量，二范数差为 $o(1)$，见[线性项](score.md#余下的线性项)。记 $m_t=\widehat y_D,\ m_t^{\rm G}=B(I+tB)^{-1}O(t)$。对任一确定向量 $u$，
$$
 d\big[u^{\mathsf T}(I+tB)^{-1}O(t)\big]
     =u^{\mathsf T}(I+tB)^{-1}
                      \big[dW^{\rm in}(t)+(m_t-m_t^{\rm G})dt\big] ,
$$
其中 $W^{\rm in}$ 为创新布朗运动。由[全后验张量](noise.md#结论)，预测差二范数的所有固定矩趋零，且关于时间一致。因此 $\sup_{t\le T}|c_t-c_i(t)|$ 在所有固定阶矩下趋零。两个线性读数的时间上确界各有一致的全部固定矩。

## 加权散度

令 $\chi_t=(1+\lambda_t)^{-4}$，$H_t=1+\|G(t)\|_{\rm HS}^2$。$G$ 为[端点方程](perron.md)中的矩阵，$H_t$ 和 $\sum_l|\partial_l H_t|^2$ 在固定时刻有一致的任意固定阶矩。后者只需将 $\partial_l G$ 写成三阶后验矩减二阶与一阶后验矩的乘积，然后用[全后验张量 (2)](noise.md#结论)。

置 $\Delta_t=U_t-c_t$。对标准噪声单位 $O(t)/\sqrt t$ 的真实密度 $\pi$，写 $\mathcal D v=-\pi^{-1}\operatorname{div}(\pi v)$。同[共同转动](score.md#从端点一阶误差到散度)，这次用原报告律，得
$$
    U_t=\sqrt t\,\mathcal D J(t),\qquad
    \Delta_t=\sqrt t\,\mathcal D(J(t)-J_0)
                           -t J_0^{\mathsf T}(m_t-m_t^{\rm G}).
$$
本节证明
$$
                       \mathbb E\int_0^{T+1}H_t\chi_t\Delta_t^2\,dt
                                   \longrightarrow 0 .              \tag{5}
$$
上述固定剂量结论均可先用于 $T+1$。令 $b=(H_t\chi_t)^{1/2}$，$F=J(t)-J_0$。对 $bF$ 用[分部两次的散度界](score.md#从端点一阶误差到散度)，再用 $b\mathcal D F=\mathcal D(bF)+F\cdot\nabla b$ 及 $\nabla=\sqrt t\,\partial$，只须
$$
 \mathbb E\int_0^{T+1}\left[
      b^2\|F\|^2+b^2\sum_l\|\partial_l F\|^2
                 +\|F\|^2\sum_l|\partial_l b|^2\right]dt\to0.
$$
各项由 (3) 在时间与报告的联合测度下依测度趋零。具体地，
$$
        \sum_l|\partial_l b|^2\le
                 C\chi_t\left(\sum_l|\partial_l H_t|^2
                                           +H_t\|G(t)\|_{\rm op}\right).
$$
由 (4)，每项都由 $H_t$、$\sum_l|\partial_l H_t|^2$ 的固定多项式控制，因 $\chi_t(1+\lambda_t)^2\le1$。故一致可积，证明 (5)。密度分部可先对每个固定格盒作大球截断，二阶导数只须用于高斯平移密度的对数。

## 取时间上确界

由[最大特征值的漂移 (3)](perron.md#整程的某个正幂)，
$$
       |\operatorname{drift}(\chi_t)|
                  \le C\chi_t\|G\|_{\rm op},\qquad
           d[\chi]_t/dt\le C\chi_t^2\|G\|_{\rm op}.
$$
对 $Z_t=\chi_t\Delta_t^2$ 作 Itô，二次协变差用正项 $\chi_t\,d[\Delta]_t$ 吸收，$c_t$ 的漂移用前述创新式，得到
$$
          \operatorname{drift}(Z_t)\ge
                  -C\big[H_t Z_t+\|m_t-m_t^{\rm G}\|^2\big]=:-b_t^* .
$$
于是 $Z_t+\int_0^t b_s^* ds$ 为非负次鞅。固定格盒上 $U_t$ 为有界读数的条件均值除以正常数，$c_t$ 的上确界有各固定矩，$\chi_t\le1$，故可先局部化再取条件期望。由 (5) 及后验均值的误差，可选确定的 $T_*\in[T,T+1]$ 使该次鞅在 $T_*$ 的均值是 $o(1)$。因而 $\sup_{t\le T}\mathbb E Z_t=o(1)$，并且任意固定 $0<p<1$ 都有 $\mathbb E\sup_{t\le T} Z_t^p=o(1)$，最后用次鞅极大值尾界积分。换回 $c_i(t)$ 即得 (2)。

最后，[最大特征值的小正幂 (4)](perron.md#整程的某个正幂)及 Hölder 给 $\sup_{t\le T}|U_t-c_i(t)|$ 的某个正阶矩趋零。对 $\rho$，末值有[小负矩 (6)](visitnoise.md#补缝和降精度)，正阶一次矩等于一。对正鞅和其负幂次鞅用极大值界，得 $\sup_{t\le T}(\rho_t+\rho_t^{-1})$ 有某个一致正阶矩。结合 $\sup_{t\le T}|\rho_t-1|\to0$ 依概率成立并再次缩小幂，用 $a_i/\iota_i=U_t/\rho_t$ 及 $a_i^2/(I_i^0\iota_i)=U_t^2/\rho_t$ 即得 (1)。
