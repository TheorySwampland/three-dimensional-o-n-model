# 临界端点上不要求牛顿振幅下界的整程预测

**研究推导，待复核。** 这里用[一访矩阵](../../replica/perron.md)把[整程预测](../../replica/uniform.md)的加权估计扩展到 $R g_R$ 可能趋零的情形。另在一个对所有根相同的停时前去掉最大特征值权，带分母时再用一个依根的下停时。两次停止触发的概率都趋零。没有假定四点亏损乘 $\log R$ 趋零。和[按磁势给药](charges.md)不同，本页只在必要时整体关停，关停前剂量确定。

## 设定及结论

三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，用[周期磁化率端点和选态](README.md)。假设 W，取[磁链子列](../../tensor/apply.md#结论)和[一访报告](../../replica/visitnoise.md)所需的 $1<\kappa<3/2$ 可积二荷纪录。亦即以下使用该文及[低剂量校准](../../saturation/newton/match.md)的全部假设，$\kappa$ 是原来的 $\rho$。需要这些列存在才能应用本页。

用带 $\sqrt2$ 的三根原格点实轴 $X,Y,Z$，$g=g_R=\mathbb E X_0 X_{Re_1}$，$n=R^3$，$b=b_R$ 为该文二荷轴值。$D$ 是读数盒，$D'$ 是同时包含它和磁窗的定标大盒。$f$ 取非零光滑非负窗，与 $D$ 隔开正宏观距离。用小写坐标
$$
   (x,y,w)=(X,Y,Z)/\sqrt{ng},\quad z=x+\mathrm i w,\quad
       f_j=f_{\rm mac}(j/R)/\sqrt n .
$$
因而原单位的 $X_f,Z_f$ 在下文分别指 $x_f,w_f$，即用原权 $f/\sqrt{ng}$。读 $O(t)=t y_D+W(t)$，$W$ 为独立标准布朗运动，后验加帽。每根 $i\in D$ 置
$$
 \begin{gathered}
   I_i^0=\mathbb E X_i Z_i X_f Z_f\asymp b,\quad
   r_i^0=\mathbb E X_i X_f\asymp\sqrt g,\quad
   \rho_i(t)=\widehat{X_i Z_i X_f Z_f}/I_i^0,\quad
   U_i(t)=\widehat{X_i Y_i X_f}/I_i^0,\\
   c_i(t)=m_i^{\rm lin}(t)/r_i^0,\qquad
   G_t=\widehat{zz^*}\ \text{ 在 }D'\text{ 上},
 \end{gathered}
$$
$m_i^{\rm lin}$ 为原单位 $Y_i$ 对 $O(t)$ 的最佳线性预测。以 $\mu_i$ 记用 $\rho_i$ 改变的报告律，$\mathbb E$ 用原报告律。对任意固定 $T<\infty$，令
$$
 \sigma=T\wedge\inf\{t:\|G_t-G_0\|_{\rm HS}\ge1\},\qquad
 \sigma_i=\sigma\wedge\inf\{t:\rho_i(t)\le1/2\}.
$$
有 $\sup_i\Pr(\sigma_i<T)=o(1)$，改在各自的 $\mu_i$ 下也成立。任意固定 $1\le p<\infty$，
$$
 \boxed{\begin{aligned}
  \sup_i\mathbb E\sup_{t\le\sigma}|U_i(t)-c_i(t)|^p&\to0,\\
  \sup_i\mathbb E\sup_{t\le\sigma_i}\left(
     |U_i(t)/\rho_i(t)-c_i(t)|^p+
     |U_i(t)^2/\rho_i(t)-c_i(t)^2|^p\right)&\to0 .
 \end{aligned}}                                                     \tag{1}
$$
两行均可改用 $\mathbb E_{\mu_i}$。上确界在各次期望外取根，不能解释为同时停止某一异常根就仍有高概率不停。对不停止的固定精度则给出
$$
 \boxed{\displaystyle
    \sup_i\mathbb E\sup_{t\le T}
       \frac{|U_i(t)-c_i(t)|^p}{(1+\lambda_i(t))^p}\to0,\quad
    \lambda_i(t)=\lambda_{\max}(K_i(t)),\qquad
    v^\top K_i(t)v=
        \frac{\widehat{z_i^2\bar z_v^2}}{\mathbb E z_i^2\bar z_f^2}.
 }                                                                   \tag{2}
$$
例如在 $1+\lambda_i(t)\le M$ 且 $\rho_i(t)\ge\epsilon$ 时，(1) 第二行的被积量乘该时刻指示后可取至 $T$ 的上确界，$M,\epsilon>0$ 固定。无权的 $U_i/\rho_i-c_i$ 在整程上一致依概率趋零。

## 只用紧性先恢复端点向量

略去根下标，置 $J=(K f)|_D,\ P=2J/\rho$。$K,J,U,\rho$ 为原律下鞅，$P$ 为 $\mu_i$ 下鞅，$\rho=f^\top K f$。所有量在固定格盒都可用连续后验版本，有限报告的密度严格正。逐份的代数微分从有限周期图传来。由[一访报告 (2)](../../replica/visitnoise.md#结论)，$\rho_T\to1$ 在原律一阶均值成立，故 $\sup_{t\le T}|\rho_t-1|\to0$ 依概率成立，历史的两种律总变差也趋零。由[整盒后验张量 (2)](../../replica/noise.md#结论)及 Doob，
$$
 \mathbb E\sup_{t\le T}\|G_t-G_0\|_{\rm HS}^p=o(1) .                 \tag{3}
$$
这里读的是另一根轴，匹配高斯的 $G_t$ 恒为 $G_0$。$\|G_0\|_{\rm HS}=O(1)$ 由可积纪录。以上即给两个停时的概率断言。

令 $L_t=\|G_t\|_{\rm op}$，$\partial_l$ 表第 $l$ 个 $y$ 实源的导数。由[最大特征值 (1)、(3)](../../replica/perron.md)，只用其逐份微分，得
$$
 \|J\|\le C\lambda,\quad
 \sum_l\|\partial_lJ\|^2\le C\lambda^2 L,\quad
 |\operatorname{drift}(\log\lambda)|+
             d[\log\lambda]/dt\le C L.                               \tag{4}
$$
$\lambda_0=O(1)$ 由[一访二阶和](../../saturation/newton/moment.md#一只盒上的范数)。因 $L$ 在 $\sigma$ 前有确定上界，指数鞅或 Itô 加 Gronwall 给
$$
                \mathbb E\sup_{t\le\sigma}\lambda_t^p\le C_{T,p}.
                                                                        \tag{5}
$$
故在两种律下 $\sup_{t\le T}\|P(t)\|_2$ 均紧。这绕过了[端点鞅](../../replica/terminal.md)中先在偏置下估计整个 $G$ 的高矩及六腿差的步骤。

进一步对任意 $2<r<3/\kappa$，
$$
              \sup_{t\le T} n^{r/2-1}\sum_{j\in D} P_j(t)^r
                      \quad\text{在两种律下紧}.                      \tag{6}
$$
说明[空间幂证明](../../replica/terminal.md#再停较高空间幂)的输入。原律下 $B_r=n^{r/2-1}\sum_j\|G_{j,\cdot}\|^r$ 在 $\sigma$ 前有有界的期望上确界，因为[行的漂移及二次变差](../../replica/root.md#用行的对数矩控制大值)对 $n\|G_{j,\cdot}\|^2$ 给出分别至多本身和本身平方乘 $C L$ 的上界，首值一致有界。只读部分行指标时创新项更少。因此 $\sup B_r$ 在两律下紧。$\mu_i$ 下由[端点导数 (2)、(4)](../../replica/terminal.md#同号抽取的差)，$S=n^{r/2-1}\sum P_j^r$ 的漂移率至多
$$
  C_r\big(\|P\| B_r^{1/r}S^{1-1/r}
                       +\|P\|\|G f\|S\big).
$$
首值由该文的一远一近估计一致有界。停在 $\|P\|,B_r,\|G\|_{\rm HS}$ 三者之一过固定大数，Gronwall 后用非负次鞅极大值界，最后放开三者，得到 (6)。

现在[端点密度的总变差](../../replica/score.md#端点密度的总变差)给
$\mathbb E_{\mu_i}\|P(T)-P(0)\|_1/\sqrt n=o(1)$。为明确此步没有带回 $R g_R$ 条件，在该证明中只需 (6)、一访报告的总变差、保留一个自由位置的固定阶系数，以及 $P\cdot\mathbf1_D/\sqrt n$ 的一致可积性。最后一项由将磁窗换为 $f+\mathbf1_D/\sqrt n$ 的密度比得到，允许接触根的证明在所引小节，层估计只用 $2\kappa<3$。对任一更大固定剂量 $T'$ 以上紧性仍成立，所以该证明的 Hermite 降精度同样适用。由 Doob 的一阶弱型及 (6) 插值，$\sup_{t\le T}\|P(t)-P(0)\|_2\to0$ 依概率成立。换回原律，得到
$$
              \sup_{t\le T}\|J(t)-J(0)\|_2=o_{\Pr}(1).               \tag{7}
$$


## 从一次权的散度到任意阶

在真实报告律下，记 $B=\mathbb E[y_D y_D^\top]$，$m_t=\widehat y_D,\ m_t^{\rm G}=B(I+tB)^{-1}O(t)$，
$$
  c_*(t)=J(0)^\top(I+tB)^{-1}O(t),\quad
  \Delta_t=U(t)-c_*(t),\quad
  \chi_t=(1+\lambda_t)^{-1}.
$$
[保留根的一阶系数](../../replica/score.md#余下的线性项)给
$J(0)=\mathbb E[Y_iY_D]/(\sqrt{ng}\,r_i^0)+o_{\ell^2}(1)$。所以 $c_*-c_i$ 在时间一致范数的任一固定阶矩下趋零，两者本身的这些矩有界。具体地，任一确定列 $v$ 所给的 $v^\top(I+tB)^{-1}O(t)$ 的创新系数范数至多 $\|v\|$，漂移绝对值至多 $\|v\|\|m_t-m_t^{\rm G}\|$。后者的预测误差由[后验张量](../../replica/noise.md#结论)在任意固定矩下趋零，关于 $t$ 一致。用布朗积分极大值界即可。

对 $t>0$ 以 $O(t)/\sqrt t$ 的原律密度 $\pi$ 写 $\mathcal D v=-\pi^{-1}\operatorname{div}(\pi v)$。由[共同转动](../../replica/uniform.md#加权散度)，
$$
      \Delta_t=\sqrt t\,\mathcal D (J(t)-J(0))
                    -t J(0)^\top(m_t-m_t^{\rm G}).
$$
对 $F=J(t)-J(0)$，有 $\chi\mathcal D F=\mathcal D(\chi F)+F\cdot\nabla\chi$。$\nabla$ 是标准噪声坐标导数，即 $\sqrt t\,\partial$。由 (4)，
$$
        \chi\|F\|\le C,\quad
        \chi\|\nabla F\|_{\rm HS}\le C_T\sqrt L,\qquad
        |\nabla\chi|\le C_T\chi\sqrt L.
$$
积分量 $\int_0^T\sum_l\|\partial_lJ\|^2dt=o_{\Pr}(1)$，因将 (7) 中的鞅差停在范数首次达到 $\epsilon$，等距给停下前的积分期望至多 $\epsilon^2$，再令 $\epsilon$ 下降。故 $\chi F,\nabla(\chi F),F\cdot\nabla\chi$ 在时间与报告的乘积测度下趋零，由 (3) 和上式在任意固定阶矩下趋零。[高斯混合散度 (4)](../../replica/finite.md#带权散度的高矩)的常数与维度无关。对 $\chi F$ 逐时应用后得
$$
                \int_0^T\mathbb E|\chi_t\Delta_t|^r\,dt=o(1)
                            \qquad(1<r<\infty).                     \tag{8}
$$
该结论也可将 $T$ 换为 $T+1$。

任取偶整数 $r\ge2$，对 $Z_t=\chi_t^r\Delta_t^r$ 用 Itô。由 (4) 知 $|\operatorname{drift}\chi^r|\le C_r\chi^r L$，变差率至多 $C_r\chi^{2r}L$。协变差项用正项
$r(r-1)\chi^r\Delta^{r-2}d[\Delta]/2$
吸收，线性读数的漂移用 Young 不等式，得到
$$
       \operatorname{drift}Z_t\ge
        -C_r\big[(1+L_t)Z_t+\|m_t-m_t^{\rm G}\|^r\big]=:-e_t .
$$
故加上 $\int_0^t e_s ds$ 得非负次鞅。固定 $R$ 时 $U$ 有界，线性读数上确界有各阶矩，$\chi\le1$，可去掉局部化。由 (3)、(8) 及更高阶版本，上述积分至 $T+1$ 有 $o(1)$ 的期望。取 $T_*\in[T,T+1]$ 使 $\mathbb E Z_{T_*}=o(1)$。非负次鞅极大值尾界积分即给 $\mathbb E\sup_{t\le T}|\chi_t\Delta_t|^p=o(1)$ 对每个 $p<r$ 成立。选 $r>p$，换回 $c_i$，证毕 (2)。

## 去权与剩余费用

由 (5) 和 Hölder，(2) 在 $\sigma$ 前可去权。又 $\rho\le\|f\|^2\lambda$，故 $\sup_{t\le\sigma}|\rho_t-1|$ 在原律各固定阶矩下趋零。在 $\sigma_i$ 前除以 $\rho$ 至多付二，展开差即得 (1)。换到 $\mu_i$ 时，停时可测量只需乘停时的 $\rho$，由 (5) 和 Hölder 得到同一结论。固定 $M,\epsilon$ 的断言同理，因所保留的时刻 $\rho$ 有确定上界，$\sup|\rho-1|$ 依概率趋零。

若要计算[截断后的必要预测强度](../../saturation/newton/window.md#结论)，原单位在时刻 $t/(ng)$ 需要取 $I_i^0\,\mathbb E[U_i(t)^2/\rho_i(t)]$。以上给出了停时前的整程线性逼近。对固定剂量，异常费用可进一步只留给当前 $\lambda_i(t)>M$ 或 $\rho_i(t)<\epsilon$ 的部分。两者的概率可在先令 $R\to\infty$ 再令 $M\to\infty$ 后消掉，仍未证明其**带分母的费用**趋零。也未控制剂量倍率随 $R$ 增长时的尾部。因此不能把 (1) 直接代入无穷积分。

## 用补缝给出完全不停止的小正幂

用[改变报告律的补缝 (1)、(2)](seams.md)还可在本页假设下给出某个 $\epsilon_T>0$ 使
$$
 \boxed{\displaystyle
 \sup_i\mathbb E\sup_{t\le T}\left(
    |U_i(t)/\rho_i(t)-c_i(t)|^{\epsilon_T}
      +|U_i(t)^2/\rho_i(t)-c_i(t)^2|^{\epsilon_T}\right)\to0 .
 }                                                                    \tag{9}
$$
这就在 $R g_R$ 可以趋零时恢复了[原整程稿 (1)](../../replica/uniform.md#结论)。在各自的 $\mu_i$ 下亦成立，可缩小幂。

确实将 $y_D$ 的报告连同 $x,w$ 的一份单位精度独立报告给出，真实联合密度相对纯噪声有某个 $1+\eta$ 阶矩。这由大盒全部轴在精度 $T+1$ 的 (1) 加噪或删除坐标即得。于是
$$
                \mathbb E\exp(c\sup_{t\le T}\|G_t\|_{\rm HS})\le C
$$
对某个 $c>0$ 成立。为证末时版本，给定 $y$ 报告，取 $G_T$ 的 Hilbert–Schmidt 单位方向，用它在另外两张报告上测各自的二阶 Hermite 张量再相加。条件均值恰为 $\|G_T\|_{\rm HS}$，因横平面的反射及旋转不变性。纯噪声下给定首份报告，所得中心二次型的系数矩阵平方和至多二，故有固定的指数尾，直接正交对角化即可。用联合密度和 Hölder 后仍有指数尾，再用条件 Jensen，得到末时结论。对非负次鞅 $\exp(c\|G_t\|_{\rm HS}/2)$ 用 Doob 即可取上确界。

由 (4)，$\sup_{t\le T}\lambda_t$ 因此有某个一致正阶矩。具体地，为估计 $\sup\log(\lambda_t/\lambda_0)>u$，先排除 $C\int_0^T L_t dt>u/2$，余下对累计变差不超过 $u/2$ 时的鞅上越 $u/2$ 用指数鞅，合并给指数尾。另由补缝 (2) 和正鞅极大值界，$\sup_{t\le T}(\rho_t+\rho_t^{-1})$ 也有某个一致正阶矩。结合本页 (2) 及 $c_i$ 的各阶矩，(9) 括号中的两种误差都有某个正阶的一致矩。它们又依概率一致趋零，缩小幂即得 (9)。以 $\rho_T$ 换律再用 Hölder 即得偏置版。尚不知道 (9) 中的幂能否取到一。
