# 只在有限个块平均报告的大值处可能损失均方

**研究推导，待复核。** 沿用[一访分母的整程估计](uniform.md)，三维最近邻零场铁磁球面模型，固定有限 $N\ge3$，周期磁化率端点 $\beta_*$，W 和磁链子列，$1<\rho<3/2$ 的可积二荷纪录，$R g_R\ge c_0>0$。允许 $b_R/g_R\to0$。以下全部期望用未偏置的真报告律。把[小正幂](uniform.md#结论)提升到任意固定阶，只需限制事先选定的有限个**线性报告**，无需按后验一访或端点向量选事件。

## 结论

取任意固定 $T>0,\ 1\le p<\infty$。在 $D$ 读布朗报告 $O(t)=t y_D+W(t)$，$y=Y/\sqrt{n g}$，$n=R^3,\ g=g_R$。将 $D$ 分成边长与 $\epsilon R$ 可比的长方块，$P$ 为各块的平均正交投影，$Q=I-P$。块数与 $R$ 无关。$\epsilon>0$ 只须按固定参数取得足够小，允许依赖 $T,p$。记
$$
    B_t=\sup_{s\le t}\|P O(s)\|,\qquad
    E_i(t)=
       \left|\frac{a_i(t)}{\iota_i(t)}-c_i(t)\right|
       +\left|\frac{a_i(t)^2}{I_i^0\iota_i(t)}-c_i(t)^2\right|.
$$
这里 $a_i=\widehat{X_iY_iX_f}$，$\iota_i=\widehat{X_iZ_i X_f Z_f}$，$c_i=m_i^{\rm lin}/r_i^0$，仍用[原格点单位](root.md#结论)。对每个固定 $M<\infty$ 有
$$
 \boxed{\begin{aligned}
      \sup_{i\in D,\ t\le T}
       \mathbb E\big[\mathbf1_{\{\|P O(t)\|\le M\}} E_i(t)^p\big]
                                  &\longrightarrow 0,\\
      \sup_{i\in D}
       \mathbb E\big[\mathbf1_{\{B_T\le M\}}\sup_{t\le T}E_i(t)^p\big]
                                  &\longrightarrow 0 .
 \end{aligned}}                                                     \tag{1}
$$
第一行只截当时的报告。两行的指示分别还可换为 $e^{-C\|P O(t)\|^2}$ 和 $e^{-C B_T^2}$，其中 $C$ 为充分大的固定数。这里没有得到 $C=0$。因此若固定剂量区间内的一访费用未按高斯公式收敛，其误差必须落在有限张块平均报告的大值处。

## 横向后验在这种限制下的指数尾

使用[最大特征值](perron.md)的归一化 $G_t=\widehat{zz^*}$ 和 $K_t,\lambda_t$，$z=x+\mathrm i w$。$G_t$ 在包含根、磁窗及报告的大盒计算。以 $\gamma$ 为纯噪声报告律，$L_s$ 为真实报告到 $s$ 的密度，$L_{i,s}$ 为一访偏置报告的密度。令 $\rho_s=L_{i,s}/L_s=\iota_i(s)/I_i^0$。以下任意预先给定的 $a<\infty$，可在选取 $\epsilon$ 时保证
$$
 \boxed{\quad
  \mathbb E\left[\mathbf1_{\{B_t\le M\}}
       \sup_{s\le t}\big(e^{a\|G_s\|_{\rm HS}}+L_s^a+\rho_s^{-a}\big)\right]
                         \le C_a e^{C_a M^2}\quad(0\le t\le T).
          \quad}                                                     \tag{2}
$$
先在 $x$ 的大盒上另选一份固定块投影 $P_x$，用[高频指数矩 (1)](rough.md#任意强度的高通指数矩)把 $(I-P_x)G(I-P_x)$ 的指数强度取成任意指定值。因 $G$ 半正定，
$$
     \|G\|_{\rm HS}\le 2\|(I-P_x)G(I-P_x)\|_{\rm HS}
                                +2\operatorname{tr}(P_x G P_x).
$$
可由分块正交分解及 $G\preceq2[(I-P_x)G(I-P_x)+P_x G P_x]$ 得到该界。

置 $F=\exp(c\|P_x x\|^2)$。由[有号实源支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)可取 $c>0$ 使 $\mathbb E F^2$ 有界，做法同[低频平方矩](rough.md#任意强度的高通指数矩)。令
$$
    L_s(F)=\mathbb E\left[F\exp\big(y_D\cdot O(s)-s\|y_D\|^2/2\big)\right],
$$
这里右端只对自旋积分，$L_{Q,s}(F)$ 表只用 $Qy_D,QO(s)$ 的相同量。对任意预定整数 $k\ge2$，选 $\epsilon$ 充分小，有
$$
         \mathbb E_\gamma L_{Q,T}(F)^k\le C_k,\qquad
         \mathbb E_\gamma L_{t_*}(F)^k\le C_k                         \tag{3}
$$
其中 $t_*=t_*(k)>0$ 足够小。事实上首项展开 $k$ 份独立自旋后为
$$
      \mathbb E\left[\prod_{r=1}^k F^{(r)}
          \exp\left(T\sum_{r<r'}(y_D^{(r)})^{\mathsf T}Q y_D^{(r')}\right)
               \right].
$$
对乘积与指数作 Cauchy，乘积平方只需 $(\mathbb E F^2)^k$。再对所有副本对作 Hölder，每一对用[删掉块均值的两次支配 (3)](high.md#删去块均值的报告)，所需强度为 $2T\binom k2$。长方块的 Laplace 谱用三条边长分别代入即可。对次式使用全格有号源支配，大盒上格林核除以 $ng$ 后算子与 Hilbert–Schmidt 范数均一致有界，取 $2t_*\binom k2$ 充分小即可。若 $T<t_*$ 只须次式。

在纯噪声下，两种 $L_s(F)$ 都是正鞅。用 (3) 及极大值界，结合 $s\ge t_*$ 时
$$
                  L_s(F)\le e^{\|P O(s)\|^2/(2s)} L_{Q,s}(F)
$$
可见 $\mathbf1_{\{B_t\le M\}}\sup_{s\le t} L_s(F)$ 具有预先指定的 $k$ 阶矩界 $C_k e^{C_k M^2}$。同样可用 $F=1$。而 $L_s^{-1}, L_{i,s}^{-1}$ 是纯噪声下的正次鞅，末时有[全部固定负矩](visitnoise.md#补缝和降精度)。由[整盒的小正矩](high.md)，$L_T$ 在纯噪声下有一个严格大于一的矩，故选择足够大的 $k$ 后，这些估计也可在真实报告下使用。最后由
$$
          \exp\big(c\,\operatorname{tr}(P_x G_s P_x)/2\big)
                     \le L_s(F)/L_s
$$
及 Hölder 得 (2)。$x,w$ 两轴条件二点相同给出这里的因子二。

## 从整程限制收回到一个时刻

由[最大特征值的对数漂移及变差](perron.md#整程的某个正幂)，在 (2) 中还可加入 $\lambda_s^a$，只须一开始选更大的指数。具体地把 $\log(\lambda_s/\lambda_0)$ 写成局部鞅加有限变差项，后项绝对值和鞅变差至多 $C\int_0^s\|G_r\|_{\rm HS}\,dr$。对局部鞅用参数 $4a$ 的指数局部鞅，其整程上确界的二分之一次矩有界。余下的变差指数由 (2) 支付。

对任一只读 $O(t)$ 的非负量 $Z$，
$$
   \mathbb E[\mathbf1_{\{\|P O(t)\|\le M\}} Z]\le
                   2\mathbb E[\mathbf1_{\{B_t\le M+C\}} Z].
$$
确实给定末值，$O(s)-sO(t)/t$ 是与信号无关的布朗桥，投影后的维数固定。故可取固定 $C$ 使这份桥的上确界以至少一半的概率不超过 $C$，对 $t\le T$ 一致。因此 (2) 及所加的 $\lambda$ 界对每一个末时量，只需截末时。

## 带权散度的高矩

令 $U_t=a_i(t)/I_i^0$，$J=K_t f|_D$，$f$ 在此式取小写单位。按[原报告律的散度](uniform.md#加权散度)，对标准噪声坐标 $O(t)/\sqrt t$ 的密度 $\pi$ 有
$U_t=\sqrt t\,\mathcal D J$，$\mathcal D v=-\pi^{-1}\operatorname{div}(\pi v)$。对任意 $1<r<\infty$，
$$
     \|\mathcal D v\|_{L^r(\pi)}
           \le C_r\left(\|\ |v|\ \|_{L^r(\pi)}
                       +\|\ \|\nabla v\|_{\rm HS}\ \|_{L^r(\pi)}\right).
                                                                    \tag{4}
$$
因为 $\pi$ 是标准高斯平移的混合，$\mathcal D v$ 等于各平移下高斯散度的后验均值。对每一份平移用[Maas，命题 11.22](https://www.janmaas.org/papers/phd-thesis.pdf#page=241)的标量高斯散度估计，再用 Jensen。该命题对统一高斯空间内的柱函数适用，故常数与维数无关。

取 $\psi$ 为 $P O(t)$ 的光滑截断，模至多一，半径 $M$ 以内为一，半径 $M+1$ 以外为零，前两阶导数有一致上界，先取 $M\ge1$。用 (4) 于 $\psi J$，注意对标准噪声坐标微分时实源导数多乘 $\sqrt t$。[最大特征值微分 (1)](perron.md#在最优方向及其附近)及 (2) 的末时版本因此给任一预先给定的 $r$，
$$
        \sup_{i,\ t\le T}
          \mathbb E[\mathbf1_{\{\|P O(t)\|\le M\}}\,|U_t|^r]
                      \le C_r e^{C_r M^2}.                          \tag{5}
$$
此处及下文只须有限多个矩阶，按最大所需阶数一次选取块宽。联合 $\rho_t^{-1}$ 的相同界、线性预测的固定高矩及[小正幂的收敛](uniform.md#结论)，用插值即得 (1) 第一行。

## 时间上确界

对 $U_t$ 的整程高矩也可按线性报告截断。$U$ 是真实报告律的鞅。对 $\psi(P O(t))^2 U_t^{2m}$ 作 Itô，$m\ge1$ 为整数。二次协变差项由正项 $m(2m-1)\psi^2 U_t^{2m-2}d[U]_t$ 吸收后，漂移率至少是
$$
            - C_m \mathbf1_{\{\|P O(t)\|\le M+1\}} U_t^{2m}
                                                     (1+\|m_t\|),
$$
其中 $m_t=\widehat y_D$，$P$ 秩固定。负下界的绝对值的时间积分均值至多 $C_m e^{C_m M^2}$，由 (5) 取 $4m$ 阶及[预测矩](noise.md#结论)。把相应正积分加回去得到非负次鞅，末时期望亦有此界。固定 $R$ 时 $U$ 为有界读数的条件均值除以正常数，故可直接取条件期望。用极大值尾界积分，得到
$$
       \mathbb E\left[\mathbf1_{\{B_T\le M\}}\sup_{t\le T}|U_t|^m\right]
                                                       \le C_m e^{C_m M^2}.
$$
由 (2) 对 $\rho^{-1}$ 可直接取时间上确界，故得 (1) 第二行。对第一行及第二行分别按 $M$ 的相邻整数分档，取指数权的常数大于对应的增长常数，支配求和即得所述加权版。
