# 两个高斯系数的 Schur 消元

**研究推导，待复核。** 本页接[两次键角变化 (3)](probe.md#读数与结论)。固定粗细比 $s=5^{N-h}$ 和一份有限支粗键 $w$。体积趋于无穷时用原格的标准 Fourier 积分归一，$G=\mathcal L^{-1}$。取 $A_s=b_s(w)$ 为[纯角线性解](../current/hessian.md#结论)的 Landau 代表，$Q_s A_s=w/\sqrt s$，$B=A_s/\sqrt s$。以下 $P_{\rm tr}$ 表示细格到横向键的投影，$P_{\rm f}$ 为细格到恰当二形式的投影。

## 两个恒等式

令 $K(u)=\nabla_{uB}^*\nabla_{uB}+\alpha_s s^{-2}U_u^*P_s U_u$，$U_u$ 是[复合树相位](../current/hessian.md#结论)。则
$$
 \boxed{\begin{aligned}
   \tau_s(D_w-J_w^2)&=s^{-2}\|P_{\rm tr} A_s\|_2^2,\\
   \partial_u^2\log\det_{\mathbb C} K(0)
      +\mathbb E_{\rm G}(D_w-J_w^2)
           &= \mathcal P(B).
 \end{aligned}}                                                     \tag{1}
$$
左侧第二式的记法指在 $u=0$ 取二阶导数。右侧是一个无质量复标量的键角方向对数行列式二次型，按下文[格动量积分](#无质量的键角二次型)解释。这里行列式方向导数都先在有限格定义，再按指定顺序取极限，不使用零质量有限环面上的奇异行列式。

## 标量常量方向

在[合并高斯能量](../diagonal/tree.md#合并高斯消元)中，给定粗标量 $Z$，细复标量 $\psi$ 的作用为
$$
   \mathscr S(u,\psi,Z)=
        \tfrac12\|\nabla_{uB}\psi\|^2+
              \tfrac{\alpha_s}2\|Z-\sqrt s\,p_s U_u\psi\|^2 .
\tag{2}
$$
对 $\psi$ 消元后的驻定值即 $E_s(u;Z)$。$u=0$ 时是 $\tfrac12(Z,A Z)_{\mathbb R}$，其中 $A=C_s^{-1}$ 为[自由标量粗核](green.md#粗协方差和插值)，不是上面的角场 $A_s$。定义
$$
                L(Z)=\partial_\lambda J_w(Z+\lambda)|_{\lambda=0}
$$
其中 $\lambda$ 为实常量。$J_w$ 在实常量上为零，由电荷共轭。对 $Z+\lambda$ 展开并用共同相位不变性得
$$
    \tau_s(D_w-J_w^2)=D_w(1)-\mathbb E_{\rm G}L(Z)^2
                                  =D_w(1)-(L,C_s L) .              \tag{3}
$$
最后一项将实线性泛函与实系数表认同。两实分量的协方差均为 $C_s$。只有二次系数在 (3) 中留下，共同相位不变保证它等于 (3) 所用实射线的系数。即使保持无质量，也可对各局部系数逐项操作，因为固定 $s$ 时 $L$ 有指数尾，$C_s$ 核有界。

右边为
$$
            \inf_z\{D_w(1)+2 L(z)+(z,A z)_{\mathbb R}\}.
$$
在粗 $\ell^2$ 上取下确界即可。确实在 Fourier 侧 $A$ 只在零频率退化，$\int \widehat L^*\,\widehat C_s\,\widehat L$ 有限。截去零频率小邻域作极小，再恢复得等式。此二次式是 $E_s(u;1+u z)$ 的二阶导数，故也可在 (2) 中以 $\psi=s^{-1/2}+u v$ 同时对 $v,z$ 极小。具体地，零点残差与梯度均为零，二次变分正好是
$$
       \|\nabla v+iB/\sqrt s\|_2^2
          +\alpha_s\|z-\sqrt s\,p_s v-p_s U'_0 1\|_2^2 .
$$
对固定 $z$，细 Hessian 严格正，故先极小 $v$ 就是驻定解的一阶变分。反过来先选 $z$ 可消掉第二项，余下对梯度的距离平方是 $s^{-1}\|P_{\rm tr}B\|_2^2$。所有常量只用于方向展开，$v,z$ 属于各自的平方可和空间，因 $B$ 和 $U'_0$ 作用于常量仍有平方可和的系数。这就证明 (1) 第一式，特别不需对细势先删去树相位。

## 复行列式

在 (2) 中加 $\tfrac12 m^2\|\psi\|_2^2$，$m>0$，先取有限环面。实高斯积分按 $d\psi\,dZ$，每站有两个实分量。先积 $Z$ 只得常数，余下负对数配分的 $u$ 二阶导数为
$\partial_u^2\log\det_{\mathbb C}(\nabla_{uB}^*\nabla_{uB}+m^2 I)|_0$。先积 $\psi$ 则得
$$
         \partial_u^2\log\det_{\mathbb C}(K(u)+m^2 I)|_0
                          +\mathbb E_{{\rm G},m}(D_{w,m}-J_{w,m}^2),
$$
因为实常向量二次型的期望一阶导数在零点为零。这里 $J_{w,m},D_{w,m}$ 为加了细质量后同样的方向导数。行列式没有实标量的 $1/2$ 因子。

固定 $s$，先取体积极限，再取 $m\downarrow0$。带钉项的逆在零质量处仍有正下界所给的一致指数尾，未加钉的粗高斯协方差则由
$s p_s(\mathcal L+m^2I)^{-1}p_s^*+\alpha_s^{-1}I$
逐核趋向 $C_s$，按三维频率积分有一致局部界。这些配对中凡有方向导数都含至少一份 $B$ 或其树相位，按固定 $s$ 有指数尾。由此可先截有限范围再取极限。若 Landau 代表随环面变化，可先按[线性核的指数界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L118)取逐点极限；任意两个极限的旋度由变分唯一，最终两式均不依赖代表。$K(0)$ 原本已可逆，所以 $m=0$ 的带钉二次导数先取体积极限给同一结果。

## 无质量的键角二次型

在键中点作 Fourier 变换，记 $\xi_i(p)=2\sin(p_i/2)$，$\lambda(p)=|\xi(p)|^2$。有
$$
 \mathcal P(B)=\int_{[-\pi,\pi]^3}
      \widehat B(k)^*\,\Pi(k)\,\widehat B(k)\,\frac{d^3k}{(2\pi)^3},
$$
其中
$$
 \Pi_{ij}(k)=4\int_{[-\pi,\pi]^3}
           \sin q_i\sin q_j
          \left[\frac1{\lambda(q)^2}
               -\frac1{\lambda(q+k/2)\lambda(q-k/2)}\right]
                                               \frac{d^3q}{(2\pi)^3}.
\tag{4}
$$
确实在正 $m$ 的迹公式中，二阶键导数给
$2\delta_{ij}\int \cos q_i/(\lambda(q)+m^2)$，按 $q_j$ 分部积分等于 (4) 的第一项，各分母加 $m^2$。一阶导数的相邻频率矩阵元是两个有向键给出的 $2\sin q_i$ 乘键中点 Fourier 系数，$q$ 是两标量动量的中点。两个一阶导数的迹给负的第二项。这些式子在体积极限对固定 $m$ 由普通 Riemann 和得到。因为 $|\sin q|$ 可由 $|\xi(q+k/2)|+|\xi(q-k/2)|$ 的常数倍控制，二阶被积函数由两份平移的 $1/\lambda$ 之和控制，$m\downarrow0$ 可积。键中点坐标在动量折回时相应分量乘负号，按原积分胞用 (4) 即可。规范不变性给 $\Pi(k)\xi(k)=0$。

有
$$
         \|\Pi(k)\|\le C|k|,\qquad
         \lim_{\gamma\downarrow0}\gamma^{-1}\Pi(\gamma p)
                              =\frac{|p|}{16}\Pi_T(p),\quad p\ne0 .
\tag{5}
$$
在 $|q|\le2|k|$ 内用上述可积上界，积分为 $O(|k|)$。余下部分由二阶 Taylor 界为 $C |k|^2 |q|^{-4}$，因两个相反平移消去一次项。重标 $q=\gamma y$ 后，可先限制到 $|y|\le C_1|p|$，其外的归一误差 $O(|p|/C_1)$，故极限积分将 $\sin q$ 换为 $y$、$\lambda$ 换为模平方。旋转协变及横向性只剩一个系数。取 $p$ 沿第三轴，第一分量的对角积分用 $1/(ab)=\int_0^1(ta+(1-t)b)^{-2}dt$ 合并分母，沿第三轴平移，得到
$$
      4\int_0^1dt\int_{\mathbb R^3} y_1^2
            \left[\frac1{|y|^4}
                 -\frac1{(|y|^2+t(1-t)|p|^2)^2}\right]
                                        \frac{d^3y}{(2\pi)^3}.
$$
平移可先在大球中作，边界一阶项因奇性为零，二阶误差 $O(|p|^2/R)$，故不引入常数。令 $m=|p|\sqrt{t(1-t)}$，内积分由第一坐标分部积分为
$\tfrac12\int(|y|^{-2}-(|y|^2+m^2)^{-1})\,d^3y/(2\pi)^3=m/(8\pi)$。
$\int_0^1\sqrt{t(1-t)}\,dt=\pi/8$ 即给 $1/16$。

## 两次极限下的面窗

记 $\mathcal C_s=B_s P_{\rm f}B_s^*$ 如[条件投影](../diagonal/projection.md#有限环面)。由 $dQ_s=s^{-1}\mathcal Q_s d$ 及变分正交性，对任意细键 $b$，
$$
     (v_s(w),B_s d b)
              =(H_s w,\sqrt s Q_s b)=(d A_s,d b).
$$
因此
$$
              d A_s=P_{\rm f}B_s^* v_s(w),\qquad
                   \mathcal C_s v_s(w)=d w .
\tag{6}
$$
(6) 也说明第一式右边不依赖 $v_s(w)$ 的恰当面正交补。对固定 $w$，由统一指数尾可取 $s\to\infty$ 的面表子列极限 $v$，有
$\mathcal C_\infty v=d w$。下列各式只依赖这一方程的投影解，因为 $\mathcal C_\infty$ 在恰当面上有[统一正下界](../diagonal/projection.md#有限环面)。记 $h_v$ 为[帐篷向量测试](../diagonal/projection.md#两次极限)，
$$
           \mathcal D_j(v)=\int_{\mathbb R^3}
                |p|^{-j}|P_T(p)\widehat h_v(p)|^2
                                      \frac{d^3p}{(2\pi)^3},\qquad j=0,1,2 .
$$
则
$$
   (w,H_s w)\to\mathcal D_0(v),\qquad
   s^{-2}\|P_{\rm tr} A_s\|_2^2\to\mathcal D_2(v),\qquad
   \mathcal P(A_s/\sqrt s)\to\mathcal D_1(v)/16 .
\tag{7}
$$
第一项由 (6) 及[面平均的强极限](../diagonal/projection.md#两次极限)。后两项写成细面 Fourier 二次型。第二项在 $d A_s$ 上的乘子为 $1/(s^2\lambda(k))$，第三项在 $d A_s$ 上按细横向键与恰当面之间的等距识别为 $\Pi(k)/(s\lambda(k))$。由 (5)，置 $p=s k$ 后分别趋于 $|p|^{-2}$ 和 $1/(16|p|)$，且范数分别受 $C|p|^{-2}$ 和 $C|p|^{-1}$ 控制。确实 $|k|\le C|\xi(k)|$ 在主胞。$B_s^* v_s$ 的重标 Fourier 函数（乘 $s^{-3/2}$）逐频趋于 $\widehat h_v$ 的二形式表示，见[折回符号 (3)](../diagonal/projection.md#有限环面)。由于 $v_s$ 的绝对和有界，重标变换一致有界，零附近奇性可积。大频端由总平方范数一致有界乘 $\sup_{|p|>R}|p|^{-j}$ 控制。由此得 (7)。

从 (6) 还得到 $H_s=d^*\mathcal C_s^\dagger d$。有限环面按格上主频使用同式，常量上取零，故体积极限是对应的无限格算子。固定 $s$ 的指数局部性也可由前述小场核的周期极限得到。(2) 型的树面读数在连续律中按[真实面平均换算](../diagonal/projection.md#两次极限)就是 $Y(a^{-3/2}h_v(\cdot/a))$；若 $v$ 改一份核内向量，其连续测试的横向部分为零，不改变任何读数。
