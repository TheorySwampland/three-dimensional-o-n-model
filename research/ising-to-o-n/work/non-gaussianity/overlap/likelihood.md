# 从首尾同点转到首根的反射能量

**研究推导，待复核。** 取[首达当前图](../fock/spike.md#结论)的三维最近邻零场单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点、该温度的周期热力学极限、W 及宽二荷纪录。设 $w\ge0$ 非零光滑紧支在开负侧，$h=\theta w$，$\theta$ 是过零面的镜像。用同一未扣量真面和全部微观前缀。下文只在首尾同点的一项条件费用有界的部分撤掉真面后的噪声。三、四分量的首根已消失，主要用途在 $N\ge5$。

## 两个方向的首达

取 $w\to h$ 普通桥概率 $P_R$，总质量记作 $c_R\to G(w,h)>0$。由两端各自读到首次入零面的格步，未读新位置的停留。正向报告记为 $\omega$，另一端反射回同一侧后记作 $\omega'$。以 $Y,Y'$ 表二者在同一真面上的实际格点。记正向首达时剩余平方半径表为 $q$。体窗 $X(f)$ 按 $R^{-3}\sqrt{2/g_R}$ 与实际半径求和，单点处另记 $\widetilde X_i=\sqrt2\,s_i$，也含实际半径。用单色读数
$$
  r_\omega=\langle\widetilde X_Y X(h)\rangle_q,\qquad
  \ell_\omega(f)=\langle\widetilde X_Y X(f)\rangle_q/r_\omega,\qquad
  a_\omega=\langle X(h)^2\rangle_q-G_R(h,h).
$$
即 $r_\omega$ 在真点端**不除** $\sqrt{g_R}$。$G_R$ 是原图磁二点。$r_\omega>0$ 于报告律几乎处处。对一个确定的真面格点概率表 $\lambda_i>0$，允许随 $R$ 变化，置
$$
        \gamma_R(\omega)
              =\frac{r_\omega^2}{\lambda_Y}
                               P_R(Y'=Y\mid\omega).
$$

给定实光滑紧支 $f$ 在开正侧。对任意 $\epsilon>0$ 及 $C<\infty$ 有
$$
        \boxed{\quad
             P_R\left\{\gamma_R\le C,\
                  a_\omega\ell_\omega(f)^2>
                      \tfrac2N G(f,\theta f)+\epsilon\right\}
                                              \longrightarrow0 .
                  \quad}                                          \tag{1}
$$
在一批 $\gamma_R$ 依概率紧的报告上，对可数窗表作联合极限，即可同时对其有理线性包得到 $a\|\ell\|_{G(\,\cdot\,,\theta\,\cdot\,)^*}^2\le 2/N$，$a=0$ 时只读每个窗的式子。这把[任意前缀 (3)](../spur/direction.md#结论)中的 $G(f,f)$ 换成反射二次型。取 $\lambda_i$ 正比于 $(1+|i|/R)^{-4}$，若 (1) 内第二项在真面一个定标紧区内有正概率，则在这份事件上必有
$$
                 R r_\omega\,P_R(Y'=Y\mid\omega)^{1/2}
                                      \longrightarrow\infty         \tag{2}
$$
于条件概率。特别在 $R r_\omega$ 有界的部分总有 (1) 给出的较强限制。

## 当前图的标量密度

以 $\pi$ 表原图真面自旋的边缘。在每份当前图上写
$$
              b_\omega(\xi)=\frac{d\pi_q}{d\pi}(\xi)
$$
为真面边缘的似然比。每个有限前缀只在开负侧改动有限个半径，固定真面时开正侧的自旋律仍为原律。用 $d\nu$ 表入步时的裸前缀测度，按 $dP_R(\omega)=r_\omega d\nu(\omega)/c_R$ 定单位。

任给报告权 $0\le J\le1$，有
$$
       \boxed{\quad
       \left\|\int J(\omega)b_\omega\,dP_R(\omega)\right\|_{L^2(\pi)}^2
               \le\frac{N}{2c_R}\int J(\omega)^2\gamma_R(\omega)
                                                     \,dP_R(\omega) .
               \quad}                                             \tag{3}
$$
证明时先按 $Y=i$ 分组，组密度记为 $B_i$。展开平方，用[两份前缀拼接](../slow/march.md#前缀和内积)，有
$$
        \|B_i\|_2^2
          =\frac{N}{2c_R}\,
             E_{P_R}\left[\mathbf1_{\{Y=Y'=i\}}
                    J(\omega)J(\omega')r_\omega r_{\omega'}\right].
                                                                    \tag{4}
$$
事实上两份 $b$ 在面上相乘后积分，恰是两侧改半径的配分比，两个活动点此时都在 $i$。将各侧各乘一根 $\widetilde X_i$ 就多出 $2/N$，因 $i$ 上仍为单位球面且合图零场旋转不变。这样正好恢复两端都在 $i$ 首达的普通桥，中间从 $i$ 到 $i$ 的段不作限制，允许这段没有步。上述计算可先在有限区域、有限步数的前缀上进行，固定截断传热力学极限，再用正性放开。真实桥出大盒或在固定盒中走任意多步的尾按[前缀截断](../frame/face.md#保留单轴奇指标)消去。若先在偶周期上作，须同时守住周期对面。

最后 $\|\sum_i B_i\|_2^2\le\sum_i\lambda_i^{-1}\|B_i\|_2^2$。用两端同律和乘积至多为两平方的平均，得到 (3)。这里未把两侧配分比分解为两个常数，也不需要在两份活动点不同的情形比较双弱腿和单腿乘积。

## 撤去真面的条件噪声

对 $f$ 的全部 $N$ 个颜色组成的向量 $X(f)$，用[高阶磁张量 (1)](../fock/lock.md#结论)的一根颜色和全图旋转不变性，有对任意固定 $t\in\mathbb R^N$，
$$
       \left\langle e^{\mathrm i t\cdot X(f)}\right\rangle_q
          =e^{-|t|^2 G(f,f)/2}
                   \left(1-\tfrac12 |t|^2 a_\omega\ell_\omega(f)^2\right)
                       +o_{P_R}(1).                                \tag{5}
$$
说明从矩到特征函数。将 $f,h$ 同时放进一座正侧内盒，作收缩只用一根颜色反复出现，$N-2\ge1$。$a_\omega,\ell_\omega(f)$ 紧由所引[二点式](../fock/spike.md#结论)。沿任意候选违例报告列可使这两者收敛且所有固定阶误差同时消失。极限矩是高斯指数乘一个二次多项式的系数乘相应阶乘，满足矩确定性；也可直接用偶阶矩控制特征函数 Taylor 余项。故得 (5)。

在 $\{\gamma_R\le C\}$ 上，(3) 使当前图真面的混合边缘具有一致有界的二阶密度。记 $m_R(\xi)$ 为**原图**给定真面 $\xi$ 后 $X(f)$ 的均值。由[真面条件高斯 (2)](../positive/mirror.md#给定截至一张平面的真自旋)，
$$
   \left\langle e^{\mathrm i t\cdot X(f)}\right\rangle_q
       -e^{-|t|^2(G(f,f)-B)/2}
                   \int e^{\mathrm i t\cdot m_R(\xi)} b_\omega(\xi)\,d\pi(\xi)
                      \longrightarrow0,\qquad B=G(f,\theta f),    \tag{6}
$$
误差绝对值在所限报告上的积分趋零。确实先对真面条件式逐份取绝对值，再用 (3) 作 Cauchy。$\gamma_R$ 允许根据整份前缀选出，绝不能仅凭原图的条件收敛就按 $\pi_q$ 取平均。

若 (1) 不成立，按 (5)、(6) 可选出一串报告，使 $a_\omega\ell_\omega(f)^2\to b>2B/N$ 且可数稠密 $t$ 的误差趋零。于是
$$
                e^{-|t|^2 B/2}(1-|t|^2 b/2)
$$
在稠密有理向量集上是正定函数，由连续性在全空间也是。$B=0$ 时与有界性矛盾。$B>0$ 时它的逆 Fourier 变换是协方差 $BI_N$ 的高斯密度乘
$$
                  1+\frac{b}{2B^2}\big(|x|^2-NB\big),
$$
在原点附近为负，亦矛盾。这证明 (1)，再由所选 $\lambda_i$ 的量级得到 (2)。
