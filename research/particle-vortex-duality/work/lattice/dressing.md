# 球面反演时的确定联络补偿

**研究推导，待复核。** 采用[共形变换的推前](conformal.md)，$DF=\lambda O$，$\sigma=\operatorname{sgn}\det O$。令 $q=\sum_i d_i\delta_{x_i}$ 为中性整数荷表，点互异且不在极点，$q'=\sum_i \sigma d_i\delta_{F x_i}$。用三维定向将二形式写为向量，置
$$
    U_q=-2\pi\nabla(-\Delta)^{-1}q,\qquad
    (F_*U_q)(F x)=\sigma\lambda(x)^{-2}O(x)U_q(x).
$$
对于一形式 $b$，变换仍用 $F_* b=\lambda^{-1}O b$ 在 $F x$ 处读取。定义
$$
       \beta_F(q)=\operatorname{curl}(-\Delta)^{-1}(F_*U_q-U_{q'}).
$$
两种 $F_*$ 分别是磁场与联络的真实次数。这里 $F$ 用于变换，下标有荷列表的 $F_{\boldsymbol d}$ 始终是[无质量行列式的有限部分](fusion.md#布朗回路的有限部分)。

## 结论

对 $b\in H^1(\mathbb R^3;\mathbb R^3)$ 令
$$
   \mathscr V(q;b)=e^{-F_{\boldsymbol d}(x)}
         \exp\int[\cos(\Phi_q+\Phi_b)-\cos\Phi_q]\,d\Lambda .
$$
$\Phi_q$ 是[单荷角的和](poisson.md#同一回路的连续读数)。定义中允许整数荷任意大，没有把 $e^{-F}$ 当成某个点处的有界随机量。若 $b$ 光滑紧支且避开变换极点，则
$$
   \boxed{\qquad
      \mathscr V(q;b)=
          \prod_i\lambda(x_i)^{\Delta_{d_i}}\,
           \mathscr V\big(q';F_* b+\beta_F(q)\big).
          \qquad}                                                  \tag{1}
$$


取 $b=0$ 时右边一般不可省去 $\beta_F(q)$，否则与[四点反演检验](inversion.md#结论)矛盾。下面只证明反演和相似变换，合成时改变相似坐标即可，$\beta$ 的合成约定见[联合律](covariance.md)。

## 补偿势的正则性

对于相似变换 $\beta=0$。对反演 $F=\iota$，两份磁场之差 $W$ 无散。在像点附近 $W=O(|z-Fx_i|^{-1})$，因为在 $x_i$ 做一阶相似近似时两份二次奇性相同，Taylor 的误差只留一次奇性。$W$ 在像原点附近也是 $O(|z|^{-1})$，因为原中性磁场在无穷远为 $O(|x|^{-3})$，二形式推前再乘 $|x|^4$。在无穷远 $W=O(|z|^{-3})$，原点处原磁场光滑。以上估计也说明在奇点处无额外散度测度。故
$$
   W\in L^2\cap L^{6/5},\qquad
         \beta_F(q)\in H^1,\qquad
           \operatorname{curl}\beta_F(q)=W .
$$
后一行由 Fourier 乘子及 Sobolev 对偶。位置在避极点的紧集内时，常数只依赖紧集和固定标号。即使标签合并，仍按各自的一次奇性之和估计，远处的中性改进也一致。故 $W$ 在上述两个空间、$\beta$ 在 $H^1$ 对位置连续。特别对缩至零的中性对，$\beta\to0$。


另有 $\log\mathscr V(q;b)+F_{\boldsymbol d}(x)$ 在固定荷数下对 $b$ 的 $H^1$ 范数局部 Lipschitz，常数独立于位置，且在各标签合并时趋于合并表的相应值。事实上任一时长 $t$，在根点与桥的乘积测度上，
$$
       \|\Phi_b\|_2\le C\min(t\|\nabla b\|_2,\sqrt t\|b\|_2).
$$
可先投影到无散势，各半桥除去同一根点值后用 Itô 等距、平移的 $L^2$ 差分界给第一项，直接用等距给第二项。用[单荷相位界](holonomy.md#两个连续函数的估计) $\|e^{i\Phi_q}-1\|_2\le C t^{3/4}$ 和 $|\sin(\Phi_q+\Phi_b)|\le|e^{i\Phi_q}-1|+|\Phi_b|$，两端时间积分收敛，给所述连续性。在每个固定时长，合并用单荷的二阶平移连续。特别当 $\beta\to0$ 时，此额外对数确实趋零，即使 $F_{\boldsymbol d}$ 自己发散。

## 从两份互离的实势取极限

对两份互离中性表 $q,r$，记
$$
  \mathscr X(q,b;r,c)
      =\frac{\mathscr V(q+r;b+c)}
                {\mathscr V(q;b)\mathscr V(r;c)}.
$$
这里允许某一张表为空。证明
$$
   \mathscr X(q,0;r,0)
        =\mathscr X(q',\beta_F(q);r',\beta_F(r)),\qquad
   \mathscr X(q,0;0,b)
        =\mathscr X(q',\beta_F(q);0,F_*b).                          \tag{2}
$$
第二式的 $b$ 如 (1)。由有限部分的定义，$\log\mathscr X$ 是
$$
    \int\operatorname{Re}
       [(e^{i(\Phi_q+\Phi_b)}-1)(e^{i(\Phi_r+\Phi_c)}-1)]\,d\Lambda
$$

的值。两组位置不交，短时不同单荷的交叉绝对可积可见下段，含 $b,c$ 的项由前节界给出。

选紧支整系数有向折线链 $\gamma$，$\operatorname{div}\gamma=q$，另一份 $\zeta$ 对应 $r$，两份链互不相交且不碰反演极点。三维中可先配对，再取折线的一般位置。令
$$
       A_\eta=-2\pi\operatorname{curl}(-\Delta)^{-1}
                                  (\gamma*\psi_\eta),
$$
$\psi_\eta$ 为光滑近似单位。另一份同样做。先乘一枚固定实切口 $\chi$，在两份链附近为一，在极点附近及无穷远为零。取
$$
     \frac{\chi_*(\chi A_\eta+\chi B_\eta)}
          {\chi_*(\chi A_\eta)\chi_*(\chi B_\eta)},\qquad
                  \chi_*(b)=E e^{iK_*(b)} .
$$
第二式中把 $\chi B_\eta$ 换为 $b$。每份平滑势同时作 $F_*$，比值都不变，由[物质流的共形律](conformal.md#结论)。对数为相位交叉的积分，不含单条线的自项。

先令 $\eta\downarrow0$。对推前前后，两份链或其像仍为互离的分段光滑曲线。每份势的一阶导数在距相应曲线 $d$ 处至多 $C_\chi(d+\eta)^{-2}$，支撑固定。故[互离曲线的交叉界](../gauge/string.md#互离曲线的可积控制)逐项适用。具体地，停于半径 $(d+\eta)/4$ 的球内，两半桥各减同一常量，漂移也只花一阶导数，故短时相位减一的二阶范数至多 $C_\chi t/(d+\sqrt t)^2$。

互离时按根点积分的乘积为 $O_\chi(t^2(1+|\log t|))$，因为管体积为 $O(\rho^2)$。长时两势紧支，用触球的根点积分 $O_\chi(1+t)$。固定时长用停路，桥几乎必不碰这些曲线。像曲线的零命中概率也可用其 $H^1$ 容量为零得到，下面给一直证。对一条光滑紧弧，取弧长测度与 $G$ 的卷积，在弧外为正调和，距弧 $\rho$ 内至少 $c\log(1/\rho)$。以此正势在进入细管或离开大球时停止，得到从弧外碰到弧的概率为零。半桥比较后结论相同。

记 $A$ 为未平滑弦势，$b_\chi=(\chi-1)A$。撤去平滑后，$\chi A$ 的相位就是 $\Phi_q+\Phi_{b_\chi}$。推前后的相位则是
$$
               \Phi_{q'}+\Phi_{\beta_F(q)+F_* b_\chi}.
$$
确实 $\operatorname{curl}A=U_q-2\pi\gamma$。按二形式推前，弦项成为 $\sigma$ 倍相应的像链，故 $F_*A$ 与这条像链的弦势再加 $\beta_F(q)$ 相差无旋的分布。推前的微分等式在无穷远的像点附近没有额外项，因为推前势在那里有界，截断小球的边界代价趋零。在全空间无旋即为分布梯度，在远离奇集处可按普通光滑梯度使用。像链的弦势在闭路上的相位仍等于 $\Phi_{q'}$，由[整数交数及分段平行移动](../gauge/string.md#去除细管的自项)的同一证明。$H^1$ 余势在避奇集处光滑，按局部截停及 $H^1$ 逼近读 Stratonovich 积分即可。


最后取 $\chi$ 在 $2/R<|x|<R$ 为一，在 $|x|<1/R$ 和 $|x|>2R$ 为零，过渡带导数按相应尺度取。则 $b_\chi$ 与 $\iota_* b_\chi$ 均在 $H^1$ 趋零。前者由 $A$ 在原点附近光滑、无穷远 $O(|x|^{-2})$ 及导数 $O(|x|^{-3})$。后者在反演像的原点附近有界、导数至多 $C/|x|$，在无穷远满足同样的二次与三次衰减，切口导数也合乎这些界。由前述连续性得到 (2)。相似变换无需切口极限。

## 确定单表因子

第二个比值公式与 $\chi_*(F_*b)=\chi_*(b)$ 表明，(1) 的右边除以左边的比值 $R(q)$ 独立于 $b$。在 $b=0$ 视之为正实数。由 (2) 第一式，互离的中性表满足
$$
             R(q+r)=R(q)R(r),\qquad R(-q)=R(q)
$$
后一式由同时共轭。把 $-q$ 作趋于零的平移成为 $r$，保持互离。则 $R(r)\to R(q)$，另一方面 $\beta_F(q+r)\to0$。由[分组的合并律 (7)](fusion.md#分组的合并律)，$q+r$ 的纯角振幅以相对误差趋零等于各同位近邻反荷对振幅的乘积。像表同样。每对的距离满足
$$
            |F x-F y|=\sqrt{\lambda(x)\lambda(y)}\,|x-y| .
$$
因此两点幂次由 (1) 的权逐对抵消，得 $R(q+r)\to1$。故 $R(q)^2=1$，由严格正性证得 (1)。这一项的确定不需要知道单条平滑弦除去自项后的有限常数。
