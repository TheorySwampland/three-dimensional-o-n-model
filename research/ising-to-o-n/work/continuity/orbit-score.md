# 正密度沿转角轨道的高斯刚性

三维最近邻 XY，固定一个有序温度，取磁化 $me$ 的零场平移遍历态 $\nu$，$m>0$。坐标沿用[平面预测](plane-stiffness.md)，$A=A_T$，$\rho$ 是零动量刚度。记格点整面为 $\Sigma=\{i_1=0\}$，$\mathsf P$ 为给定该面全部真实自旋的条件期望。取左半空间中的实光滑紧支向量场 $u$，令
$$
           f=-\operatorname{div}u,\qquad F_R=J_R(u)-\frac mA\Phi_R(f).
$$
若 $b$ 是实光滑紧支函数，$b_0(x')=b(0,x')$，记
$$
       B_b=R^{-1/2}\sum_i b(i/R)\partial_{\theta_i},\qquad
       \widehat{\mathcal P f}(p)=
           \int_{-\infty}^0 e^{|p|s}\widehat f(s,p)\,ds .
$$
这里 $\widehat{\ }$ 只对切向两个坐标作 Fourier 变换，采用核 $e^{-\mathrm i p\cdot x'}$。

## 结论

在所有有限阶 $L^q(\nu)$ 中有
$$
 \boxed{\qquad
         B_b\mathsf P F_R\longrightarrow
               \left(\rho-\frac{m^2}{A}\right)
                                 \int_{\mathbb R^2} b_0\,\mathcal P f .
       \qquad}                                                       \tag{1}
$$
特别是**导数本身的方差趋于零**。此外
$\nu[(\mathsf P F_R)\Phi_R(g)]\to0$ 对任何实光滑紧支 $g$ 成立。证明只使用[角流与磁窗的联合高斯极限](../lee/ward.md)、格点反射与给定整面后的条件独立。关键是将半空间中的角流变分解释为面上正密度平方根的比，因而可以用非负正定函数中的高斯极端性。

## 一　一个轨道引理

设随机正函数 $q(t)$ 的样本为 $C^2(\mathbb R)$，$q(0)=1$。记
$$
          (S_s q)(t)=q(t+s)/q(s).
$$
设对每个固定 $s$ 与有界连续泛函 $\Psi$ 都有
$$
     \mathbb E[q(s)^2\Psi(S_s q)]=\mathbb E\Psi(q),\qquad
     \mathbb E q(s)= e^{-a s^2/2},\qquad a>0,                       \tag{2}
$$
且 $\mathbb E\sup_{[0,1]}q^2<\infty$。则几乎处处
$$
                        q(s)=\exp(sL-a s^2)                        \tag{3}
$$
对某个实随机变量 $L$ 成立。特别有 $(\log q)''(0)=-2a$。

先由同律把 (2) 用于非负可测泛函。于是 $\mathbb E\sup_{[n,n+1]} q^2$ 与整数 $n$ 无关。几乎处处，$q$ 在这些单位区间上的最大值至多按 $1+|n|$ 增长，且 $\int(1+|s|)q(s)\,ds<\infty$。故 $I=\int q(s)^2ds$ 有限且为正。取归一自相关
$$
       C_q(t)= I^{-1}\int q(s)q(s+t)\,ds.
$$
它连续、非负、正定，$C_q(0)=1$。对每个 $s$ 用 (2) 取 $\Psi(q)=q(t)q(-s)^2/I$，再对 $s$ 积分，得
$$
                    \mathbb E C_q(t)=\mathbb E q(t)=e^{-at^2/2}.
$$

给定任意事件 $E$，令 $C(t)=\mathbb E[\mathbf1_E C_q(t)]$。则 $0\le C(t)\le e^{-at^2/2}$，其 Fourier 概率质量的子测度也逐集由相应高斯控制。这是因为 $C_q$ 的谱是 $|\widehat q|^2/(2\pi I)$，两部分都非负。故 $C$ 全纯延拓到整个复平面，且 $|C(x+\mathrm i y)|\le e^{a y^2/2}$。下面给出临界型的 Hardy 论证。令
$D(z)=e^{az^2/2}C(z)$，则 $|D(x+\mathrm i y)|\le e^{a x^2/2}$，在实轴上至多为一。对于 $0<\varphi<\pi/2$，在第一象限的扇形 $0\le\arg z\le\varphi$ 上考察
$$
                   D(z)\exp(\mathrm i(a/4)\cot\varphi\, z^2).
$$
它在两边界上模至多一。因增长至多为 $e^{C_\varphi|z|^2}$，内部的模也至多为一。具体地再乘
$\exp[-\epsilon(e^{-\mathrm i\varphi/2}z)^p]$，其中 $2<p<\pi/\varphi$，对截断扇形用最大模原理，送外半径趋无穷、$\epsilon\downarrow0$。再送 $\varphi\uparrow\pi/2$，得到 $|D|\le1$。实值及偶性给出其它象限。于是 $D$ 是常数，故 $C(t)=\Pr(E)e^{-at^2/2}$。先取可数稠密的 $t$ 再用连续性，即 $C_q$ 几乎处处为同一个高斯。

最后，在每条这样的轨道上，概率密度 $q/\int q$ 的两个独立样本之差为方差 $1/a$ 的中心高斯。简述分解的唯一性。该密度的矩母函数 $M$ 对所有实参数有限，由正积分因子分解可知。它整延拓且 $M(z)M(-z)=\exp(z^2/(2a))$。因此有整对数，取其在零处为零。用 $M(-x)\ge e^{-xM'(0)}$，得 $\Re\log M(z)\le C(1+|z|^2)$。对半径 $r$ 的圆上实部取 Fourier 系数，其平均为零，故绝对值积分平均也至多 $2C(1+r^2)$。由此 $\log M$ 中三次及以上 Taylor 系数均为零。于是该密度本身是方差 $1/(2a)$ 的高斯，用 $q(0)=1$ 即为 (3)。

## 二　平面预测的内积

对于 $p\ne0$ 置 $k=|p|$，令
$$
      \mathcal L u(p)=\int_{-\infty}^0 e^{ks}
           \big(\widehat u_1(s,p)-\mathrm i\,p\cdot\widehat u'(s,p)/k\big)\,ds,
 \qquad
      (a,b)_\partial=\int_{\mathbb R^2}
          \frac{k}{2}a(p)\overline{b(p)}\,\frac{dp}{(2\pi)^2}.
$$
$u'$ 表示切向两分量。本节也允许 $u$ 和 $v$ 的左侧极限在面上非零，右侧作零延拓。记 $\vartheta$ 为普通的空间向量反射，$P$ 为梯度正交投影。由切向变换后牛顿核为 $e^{-k|s-t|}/(2k)$，
$$
              (Pu,\vartheta v)=(\mathcal L u,\mathcal L v)_\partial .
                                                                    \tag{4}
$$
可先对支撑离面有正距离的测试用分部积分，再按平方可积逼近。这里 $\mathcal L$ 从左侧 $L^2$ 连续到边界范数空间，由 Cauchy 即得。特别地，若 $w=\mathbf1_{\{x_1<0\}}\nabla b$，则 $\mathcal L w=\widehat b_0$，没有边界上的分布项加入 $w$。若 $b$ 取关于该面偶的延拓，则 $w+\vartheta w$ 是整空间梯度，因而
$$
              \|(1-P)w\|_2^2=(Pw,\vartheta w)
                                  =\|\widehat b_0\|_\partial^2 .      \tag{5}
$$

由[整面拼接](glue.md#沿整层接合)，取任意两个只读左闭半空间的实自旋读数 $D,E$ 有
$$
               \nu[(\mathsf P D)(\mathsf P E)]=\nu[D\,\vartheta E] .
$$
结合[零场角流公式 (3)](../lee/ward.md#结论)，
$$
        \nu[(\mathsf P J_R(u))(\mathsf P J_R(v))]
                       \longrightarrow \rho(\mathcal L u,\mathcal L v)_\partial .
                                                                    \tag{6}
$$
实际边权可取任意格胞延拓后在二阶范数中趋于所取测试的权，要求每条边的两端都在左闭半空间。所用近似只需[角流次高斯界 (2)](decouple.md#联合极限与散度)，它对有序纯态由取固定角边界盒同样成立。极限交叉项中普通 $L^2$ 内积为零，因两侧仅在零测面相交。注意 (6) 中出现的是 $\rho$，包括与磁场相关的部分。

## 三　面上边缘的平方根

先取 $b$ 光滑紧支且对法向偶，$b_0\ne0$。置 $\xi_i=R^{-1/2}b(i/R)$。在原 Gibbs 指数中把 $\theta$ 换为 $\theta+t\xi$，按左侧边、面内边、右侧边分三份，跨入该面的边归入其所在侧。记左侧改变量加面内改变量的一半为 $L_R(t)$，整格改变量为 $L_R(t)+\vartheta L_R(t)$。令
$$
           J^-_R(b)=-L'_R(0),\qquad
           q_R(t)=\mathsf P \exp L_R(t) .
$$
$J_R^-(b)$ 对应 (5) 中的 $w$，面内边的半权在极限二阶范数中可略。给定整面后两侧条件独立且为反射像，于是
$$
            q_R(t)^2=\mathsf P\exp[L_R(t)+\vartheta L_R(t)] .
$$
右边是面上边缘在角移位 $t\xi$ 后的密度比。精确地，固定平面上未移动的角，移动的有限组角的条件密度记为 $p$，则
$$
              q_R(t)=\sqrt{p(\theta_\Sigma+t\xi_\Sigma)/
                                      p(\theta_\Sigma)}.             \tag{7}
$$
这只需对支撑内有限组变量换元，先按整格 DLR 计算密度比，再投影到面上。$p$ 可取严格正的光滑版本，因为有限组条件密度及各固定阶导在原外部条件上一致有界，并有正下界。故可对所有 $t$ 同时使用 (7)。由换元，
$$
                 \nu[q_R(s)^2\Psi(S_s q_R)]=\nu[\Psi(q_R)] .        \tag{8}
$$
同一论证适用于任意有限组面上角度方向。

在 $t$ 的任意紧区间上有
$$
            L_R(t)=-t J_R^-(b)-\frac{t^2}2 c_* \|w\|_2^2+o(1)
                              \quad\text{在各有限阶均值下} ,        \tag{9}
$$
其中 $c_*=\beta\nu(s_0\cdot s_{e_1})$。确实边上角差至多 $C_b R^{-3/2}$，二阶读数是余弦的加权空间平均，由遍历性得到极限；三阶绝对和为 $O(R^{-3/2})$。二阶及以上固定阶导在紧区间一致有界。$J_R^-$ 有一致的全部指数矩，故 (9) 可传到指数期望。由零场联合高斯极限，
$$
   \lim_R\nu q_R(t)
       =\exp\big[-t^2\rho\|(1-P)w\|_2^2/2\big]
       =\exp(-a t^2/2),\qquad a=\rho\|\widehat b_0\|_\partial^2>0 .
$$
最后的正性来自 $\rho A\ge m^2$。

对每个固定紧区间、每个固定阶数，$q_R$ 和各阶导数的上确界有一致全部有限阶矩，由指数矩及条件 Jensen 即得。$q_R$ 的倒数也如此，因为 $q_R^{-1}\le\mathsf P e^{-L_R}$。故在 $C^2_{\rm loc}$ 下紧，任意极限严格正，由 (8) 及一致可积性满足 (2)。轨道引理给出
$$
           -(\log q_R)''(0)\longrightarrow 2\rho\|\widehat b_0\|_\partial^2
                    \qquad\text{在任意有限阶 }L^q .
$$
由 (7) 及 $-(\log q_R)'(0)=\mathsf P J^-_R(b)$，左边正是 $B_b\mathsf P J^-_R(b)$。对方向极化，利用它是同一对数密度在两方向的对称二阶导，得到
$$
     B_b\mathsf P J^-_R(c)
               \longrightarrow 2\rho(\widehat c_0,\widehat b_0)_\partial .
                                                                    \tag{10}
$$
这里 $c$ 先取光滑偶延拓；$b$ 对 $\mathsf P$ 后的函数只读面上值，因而可取任意光滑紧支方向。

## 四　传到任意左源

以下反复使用一个简单的微分估计。若 $D_R$ 为光滑局部读数或此类读数的平面条件期望，则
$$
   \|B_b D_R\|_2^2
       \le \|D_R\|_2
           \big(\|B_b^2 D_R\|_2+
                      \|J_R^\nabla(b)\|_4\|B_b D_R\|_4\big) .        \tag{11}
$$
这是对 $B_b(D_R B_bD_R)$ 用整格角度分部积分，其中 $J_R^\nabla(b)$ 用精确格边差。平面条件期望的微分可直接用
$$
       B_b\mathsf P D=\mathsf P B_bD
           -\mathsf P(D J_R^\nabla(b))
           +(\mathsf P D)(\mathsf P J_R^\nabla(b)).                 \tag{12}
$$
例如对平面上有限组角作换元后微分，分母用 (7) 的平方，即得 (12)。对不偶的 $b$ 亦可直接计算整个密度比。对 $\mathsf P J_R(u)$ 和 $\mathsf P J^-_R(c)$，$B_b$ 的前两阶导数在每个有限阶范数中有界，上极限只需 $u,\nabla c$ 的二阶范数有界。因为真实角流的一次转动由两份边权的二阶范数之积控制，更高次转动只多一致有界的边差。对 (12) 迭代用 Hölder 即可。

取光滑紧支偶函数 $c_j$，使
$\widehat{(c_j)_0}\to\mathcal L u$ 于边界范数，且 $\|\nabla c_j\|_2$ 有界。可取切向变换为 $e^{-k|s|}\mathcal L u(p)$ 的调和延拓，再在齐次一阶 Sobolev 范数中用光滑紧支偶函数逼近；其能量由 (4) 有限，迹的收敛也由 (4) 或一维分部积分给出。更具体地可先在 $p$ 上用光滑环带截断，此时延拓属于非齐次 $H^1$，再作普通截断及光滑化。于是由 (6)
$$
           \lim_{j\to\infty}\limsup_R
             \|\mathsf P J_R(u)-\mathsf P J^-_R(c_j)\|_2=0 .
$$
用 (11) 传一次导数，再由 (10) 得
$$
               B_b\mathsf P J_R(u)
                \longrightarrow 2\rho(\mathcal L u,\widehat b_0)_\partial
                           =\rho\int b_0\,\mathcal P f,              \tag{13}
$$
其中用 $\widehat{\mathcal P f}=k\mathcal L u$，因原 $u$ 支撑离面有正距离。各阶范数的结论用高阶一致有界性插值。

对于 $\mathsf P\Phi_R(f)$，只需用右侧磁窗直接逼近。取光滑紧支 $l_j$ 在
$L^2(dp/((2\pi)^2\,2k))$ 的 Fourier 范数中逼近 $\mathcal P f$。可取普通的空间截断，因为平面 Poisson 延拓的读数 $\mathcal P f$ 有界且以 $O((1+|x'|)^{-3})$ 衰减，截断误差在 $L^1$ 及 $L^2$ 中均趋零。用质量一的非负光滑函数 $\zeta_j$ 支在 $0<s<1/j$，置 $g_j(s,x')=\zeta_j(s) l_j(x')$。则
$$
      \lim_j\limsup_R
             \|\mathsf P\Phi_R(f)-\Phi_R(g_j)\|_2=0 .
$$
事实上平方的第一项由反射给出极限
$A\int|\widehat{\mathcal P f}|^2 dp/((2\pi)^2\,2k)$，混合项直接去掉投影，因为 $g_j$ 在右侧。用牛顿核的切向表示，混合项和右窗的范数平方在双重极限中同趋上述值。

右窗的真实旋转导数由遍历性在固定 $j$ 时趋于 $m\int b g_j$，二次导数趋零。二者的上极限一致有界，因为可取 $\|l_j\|_1$ 有界。被投影项用 (12) 也有导数矩界，故 (11) 及插值给
$$
               B_b\mathsf P\Phi_R(f)
                          \longrightarrow m\int b_0\,\mathcal P f .
$$
合并 (13) 得 (1)。最后对右侧磁窗，与 $\mathsf P F_R$ 的配对可直接去掉投影，极限由角流和磁场的分解为零。对左侧磁窗先反射到右侧。一般测试在面附近作截断，用[格林方差界](spin-wave.md#齐向态的协方差)去掉任意薄的层即可。

此处的刚性适用于整平面上的预测。没有假定全部平面可测的极限变量都是高斯变量，也没有从一般的二份联合高斯性推出条件协方差恒定。正密度平方根的转角关系 (7)–(8) 用于这一步。
