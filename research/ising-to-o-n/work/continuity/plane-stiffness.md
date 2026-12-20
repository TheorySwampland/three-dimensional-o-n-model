# 有序 XY 的分离预测与刚度等号

固定三维最近邻 XY 的一个有序温度，磁化 $m>0$，取最大磁化的方向 $e=(1,1)/\sqrt2$，$\nu$ 为该零场纯态。写 $Y_i=e^\perp\cdot s_i$，$e^\perp=(-1,1)/\sqrt2$。取[角流与磁场](../lee/ward.md#结论)的 $J_R,\Phi_R$，后者表示横向磁窗。令 $A=A_T$ 是[纯态的横向振幅](spin-wave.md)，$\rho$ 是零动量刚度，
$$
        Z_R(u)=J_R(u)-\frac mA\Phi_R(-\operatorname{div} u),
            \qquad \delta=\rho-m^2/A\ge0 .
$$
$u$ 为实光滑紧支空间向量场。写 $P$ 为 $L^2(\mathbb R^3;\mathbb R^3)$ 到梯度的正交投影。由该文 (3) 有
$$
    \lim_R\nu[Z_R(u)Z_R(v)]
             =(c_*-\rho)(u,v)_2+\delta(Pu,v)_2,\qquad
                        c_*=\beta\nu(s_0\cdot s_{e_1}).
                                                                    \tag{1}
$$
只须这个二点结论。所有测试在取极限前固定。令 $t$ 为全部象限角，$\mu$ 为其分布，$\lambda_t$ 是给定 $t$ 的条件期望，$D$ 为光滑柱函数在 $L^2(\mu)$ 上的闭角梯度。

## 一个充分条件

记 $\Omega_\pm=\{\pm x_1>0\}$，$\vartheta$ 为关于中面的反射，对空间向量也反射第一分量。固定
$$
   u=e_1\varphi,\quad 0\le\varphi\in C_c^\infty(\Omega_-),\quad
                          \varphi\not\equiv0 .
$$
取 $B_j=[1/j,j]\times[-j,j]^2$，$j\ge2$。采用[有界角能量的桥 (1)](scalar-variance/bridge.md#有界扩散能量的读数与梯度流)给出的一列 $R$。假设对每个固定 $j$，在这列或其子列上可以找只看 $\Omega_+$ 上自旋的 $H_R$，满足
$$
 \begin{aligned}
    &\limsup_R\|H_R\|_2\le C_u,\qquad
                          \liminf_R\nu(H_R Z_R(u))\ge0,\\
    &\nu[(H_R-Z_R(u)) Z_R(v)]\longrightarrow0
                  &&(\operatorname{supp}v\subset B_j^\circ),\\
    &\nu[(H_R-\lambda_t H_R) Z_R(v)]\longrightarrow0
                  &&(v\text{ 任意}),\\
    &\lambda_t H_R\ \text{可在二阶范数中由有界角能量的列一致逼近}.
 \end{aligned}                                                     \tag{2}
$$
最后一项指对任意 $\epsilon>0$ 有 $G_R(t)$ 使
$\limsup_R\|G_R-\lambda_t H_R\|_2\le\epsilon$ 且
$\limsup_R R\|DG_R\|_2<\infty$，后一个上界允许依赖 $j,\epsilon$。第三项只须对梯度 $v$ 成立即够。则
$$
                            \rho A=m^2.                             \tag{3}
$$

## 两个半空间的符号

先在每个 $j$ 上取协方差子列，再令 $j$ 趋于无穷。由 (1)、(2) 及可数稠密测试，可以把 $\nu(H_R Z_R(v))$ 的相应极限写为 $(V,v)_2$，$\|V\|_2\le C$。具体地，先在可数测试线性包上取极限，所得线性泛函按 (1) 一致有界，再作弱紧性选择。可取测试分别在各个开盒内稠密，并含稠密的梯度和旋度族。于是
$$
     (V,u)_2\ge0,\qquad V=\delta Pu\text{ 于 }\Omega_+,\qquad
             \operatorname{div} V=0\text{ 于 }\mathbb R^3 .         \tag{4}
$$
第三项由有界角能量的桥对 (2) 的逼近列给出。把梯度换成相应格点梯度的二阶误差趋零，由[任意边权二阶界](decouple.md#联合极限与散度)即可。这里需要散度在**整个空间**为零。

在 $\Omega_-$ 内还有 $\operatorname{curl}V=0$。事实上，若 $v=\operatorname{curl}w$，$w$ 光滑紧支于 $\Omega_-$，则 (1) 给 $\nu[Z_R(v)Z_R(\vartheta v)]\to0$，因为此时梯度投影为零且支撑分离。$H_R$ 只读另一侧，反射正性 Cauchy 给 $\nu[H_R Z_R(v)]\to0$。反射正性适用于[选定的纯态](glue.md)，向量测试在反射时带法向负号。

令 $V_+=\delta Pu$ 限制在右半空间。它在右半空间为调和势的梯度。定义 $\widetilde V$ 在右侧等于 $V_+$，在左侧等于 $-\vartheta V_+$。它在整个空间无散度，因为法向分量在面上相等。这里 $u$ 支撑离面有正距离，右侧场在面的邻域光滑。于是 $V-\widetilde V$ 只支在左闭半空间，在内部无旋，在整空间无散。这样的平方可积场必为零。为见这一点，将它在左侧的限制按普通向量反射延拓。延拓的场仍无散，因为两份各自无散。它也无旋，因为切向镜像相同。后一句可将旋度的测试与反射合并，得到在面上切向分量为零的测试，从而可先在宽度 $\epsilon$ 的薄带内截断，截断导数与该切向分量的乘积有界，配对误差趋零。整空间平方可积的无散无旋场由 Fourier 变换必为零。

由此
$$
                     (V,u)_2=-\delta(Pu,\vartheta u)_2 .
$$
而 $(Pu,\vartheta u)_2>0$。令 $p\in\mathbb R^2$ 是切向频率，于分离的两个半空间，$P_{11}$ 核为 $-|p| e^{-|p||x_1-y_1|}/2$，反射再给一个负号。故内积为
$$
    \int \frac{|p|}{2}
        \left|\int_{-\infty}^0 e^{|p|s}\widehat\varphi(s,p)\,ds\right|^2
                       \frac{dp}{(2\pi)^2},
$$
由零频附近得严格正。与 (4) 合并即得 (3)。

## 有限盒的预测

对固定 $j$，取略大于 $B_j$ 的固定长方体，闭包仍在 $\Omega_+$。令 $S$ 为其在格子上的小幅随机变动，确定包含 $R B_j$ 及其一层邻域。取
$$
    F=Z_R(u),\qquad H_S=\nu(F\mid s|_S),\qquad
    H_R=\mathbb E_{\rm cut} H_S,\qquad
    W(S)=\nu(H_S^2).
$$
$S$ 是有限点集。用该预测，(2) 的前两行由
$\nu(H_S F)=W(S)\le\nu(F^2)$ 及右侧测试已在观察集内而成立。下面证明第三行且给出两条导数界，
$$
 \begin{aligned}
  R^2\sum_i\nu|\partial_{\theta_i} H_R|^2&\le C_j,\\
  R^2\sum_i\mu|\partial_i(\lambda_t H_R)|^2
                            &\le C_j\log^{C}(2R).                   \tag{5}
 \end{aligned}
$$
第一式的 $\theta_i$ 是圆周真角，第二式的 $\partial_i$ 是象限角导数。证明使用[符号条件协方差](scalar-variance/field.md)和[预测的随机截面](scalar-variance/mass.md#三多尺度随机截面)。固定 $u$ 有 $\nu(F^2)\le C$ 及 $\|F\|_\infty\le C R^{3/2}$。

令 $\Gamma(S)$ 为 $S$ 的内边界。有限点集上的条件密度给 $H_S$ 光滑版本，且只读 $\Gamma(S)$。内点可在给定边界后直接重抽。微分只需使用旋转 $s_i$ 时涉及相邻边的局部密度比，补集无限也适用。对 $i\in\Gamma(S)$，
$$
      \nu|\partial_{\theta_i}H_S|^2
                  \le C\sum_{z\notin S:\,z\sim i}
                                     (W(S\cup\{z\})-W(S)).
$$
事实上它是给定 $s_S$ 后 $F$ 与跨界边导数的协方差之和，边导数只多读邻点。设
$$
    \Delta_l(i,S)= W(S\cup Q_l(i))-W(S\setminus Q_l(i)).
$$
只在下文距 $\Gamma(S)$ 至多 $2l$ 时使用此量。

可选择同一个截面分布，使得当 $1\le l\le R^{1/8}$ 为二次幂时，
$$
   \sum_i\left(\mathbb E_{\rm cut}
       \mathbf1_{\{\operatorname{dist}(i,\Gamma(S))\le 2l\}}
                          \sqrt{\Delta_{2l}(i,S)}\right)^2
                                   \le C_j l^C/R^2 .                \tag{6}
$$
说明从上述随机截面到 (6) 的细节。将格点到长方体各个面的有号内距的最小值记作 $\rho(x)$，在盒内为正，最近邻差至多一。在距盒边小于 $c_jR$ 的区域使用
$$
      S=\{x:\psi(x)\ge z\},\quad
      \psi(x)=\rho(x)+\sum_{b,a}p_{b,a}(x)\xi_{b,a},
$$
其余点沿用原内外，$c_j$ 取足够小。这里 $b$ 取至 $R^{1/8}$ 的二次幂，$p_{b,a}$ 是网宽 $D_b=\lceil A b^2\rceil$ 的三线性分片函数，每个尺度上和为一，只取支撑接触使用区的有限多个。$\xi_{b,a}$ 独立，双边指数密度 $(2b)^{-1} e^{-|t|/b}$，再一起条件于 $|\xi_{b,a}|\le bR^{1/4}$，$z$ 在 $[-c_jR/2,c_jR/2]$ 独立均匀。条件事件概率至少一半。此时真实边界远离人工端面，且全部集合符合前述包含要求。

以 $k\ge1$ 划分 $\psi$ 在 $Q_{4l+2}(i)$ 上最近邻差绝对值最大值的上取整，零也取一。对任意预定 $B$，选择 $A$ 充分大，由[斜率尾 (11)](scalar-variance/mass.md#三多尺度随机截面)，第 $k$ 组且距截面至多 $2l$ 的概率对每个 $i$ 至多
$C_{B,j} l^4 k e^{-Bk}/R$。分母来自满足 $|z-\psi(i)|\le Ckl$ 的阈值区间。对这一组只将一个在 $Q_{2l}(i)$ 上至少为 $1/16$ 的参数 $\xi_{l,a}$ 平移 $\pm Kkl$，使小盒整个选入或删去。由 $W$ 单调，按[参数平移 (12)](scalar-variance/mass.md#三多尺度随机截面)，本组中 $\Delta_{2l}$ 的期望再对 $i$ 求和，至多
$$
               C_j D_l^3\, kl\,e^{Kk}/R .
$$
确实将平移差写成该参数的单调导数积分，去掉分组与条件只付常数，密度换元至多付 $e^{Kk}$。每个参数至多对应 $C D_l^3$ 个点。在同一尺度将这些偏导相加等于负的阈值导数，因同步改变该尺度的全部参数是常数移动。对阈值积分后只需 $0\le W\le C_u$，阶梯函数可先与光滑非负核卷积。将这两个上界相乘，即按 Cauchy 控制第 $k$ 组在 (6) 中的平方和。取 $B>K+1$，按 $\ell^2$ 三角求和即证 (6)。

在 (6) 取 $l=1$，合用前面的真角导数界得 (5) 第一式。再令 $D_i^{\rm loc}$ 为作用指数的象限角导数，固定符号时
$$
    \partial_i(\lambda_t H_S)=
       \lambda_t(\partial_i H_S)
                    +\operatorname{Cov}_{\lambda_t}(H_S,D_i^{\rm loc}).
                                                                    \tag{7}
$$
第一项仍有相同的能量上界。对第二项及任意固定支撑形状、一致有界的局部函数 $C_i$，有
$$
 \sum_i\left\|\operatorname{Cov}_{\lambda_t}(H_R,C_i)\right\|_2^2
                    \le C_j R^{-2}\log^C(2R).                        \tag{8}
$$
取 $l$ 为不小于 $K'\log^4(2R)$ 的最小二次幂。距截面至多 $2l$ 时，先减去 $H_{S\setminus Q_l(i)}$，差的二阶范数至多 $\sqrt{\Delta_{2l}}$。所减项只读小盒外自旋，由[符号协方差的局部函数估计](scalar-variance/field.md#正钉扎的代价)，其条件协方差的二阶范数至多 $C R^{3/2}e^{-c l^{1/4}}$。该估计只按 $C_i$ 的支撑和所有小盒外点对求和，另一函数只使用一致范数。远于 $2l$ 时直接对 $H_S$ 使用同一估计，以到截面的距离代替 $l$。截面都在一个固定倍 $R$ 的盒内，取 $K'$ 足够大，尾项的平方和可忽略。对第一项先平均截面再用 (6) 即得 (8)。

在 (7) 对条件均值用有限正边界符号盒逼近即可得到闭梯度版本。固定 $S,R$ 时，局部坐标的导数按分部公式收敛，支撑外尾部一致可和，由[钉扎比较](scalar-variance/field.md#正钉扎的代价)及 (8) 同一证明中不减去小盒的估计可知。因此 (7)、(8) 给 (5) 第二式。对格点流及横向自旋分别取 $C_i$，由系数列的 $\ell^2$ 范数一致有界和 (8) 得 (2) 第三行，误差 $O_j(R^{-1}\log^C(2R))$。

## 所余条件

在 (5) 第二行目前有对数损失。若能去掉它，或只证明 $\lambda_t H_R$ 可由满足无损失估计的函数在二阶均方中一致逼近，便可用 (2)。等价的逼近条件是
$$
      \lim_{\epsilon\downarrow0}\limsup_R
      \|(1-P_{\epsilon R^2})\lambda_t H_R\|_2=0,
$$
这里 $P$ 为[象限角扩散](scalar-variance/diffusion.md)的标量半群。必要性用能量界及压缩，充分性用 $P_{\epsilon R^2}$ 的谱估计。对数损失只允许在 $\epsilon$ 随 $R$ 充分快地趋零时作此比较。[磁窗与终点输运](scalar-variance/mass.md#二速度与截面导数)的无损估计使用与一个逐点有界速度的配对，直接用于 (8) 时未提供同样的平方范数上界。
