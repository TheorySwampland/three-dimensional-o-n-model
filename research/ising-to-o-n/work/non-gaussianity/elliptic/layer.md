# 一串横色报告与真实横色同时投入平方分解

**研究推导，待复核。** 用[两次旋转](space.md)的图、真实 $Y$ 和 $r,Q,C,\mathcal E$。把报告分成任意有限批。在第 $a$ 批，点 $i$ 的精度为 $t_{ai}\ge0$，允许只依赖已读各批。只在 $t_{ai}>0$ 的位置读
$$
               O_{ai}=Y_i+\xi_{ai}/\sqrt{t_{ai}},
$$
各份噪声为新的独立标准正态。精度表可在有限图上任意大，只须每次发出报告时为有限值。$I_i=Q_{ii}$。

## 同时控制

固定 $f>0$。给定任何上述实验及 $\epsilon>0$，存在以下一组旋转系数。

* $b_{ai}$ 只读到第 $a$ 批，在本批报告上是光滑梯度场，没读处为零。记 $D_j^a=\partial/\partial O_{aj}$，未用指标的导数为零。
* $c_i$ 看完报告和真实 $Y$，在固定报告后是关于 $Y$ 的光滑梯度场。$D_j^0=\partial/\partial Y_j$，始终保持报告不动。

有
$$
 \boxed{\begin{aligned}
   \mathbb E\left[
         \mathcal E(c)
         +\sum_{ij}Q_{ij}\left((D_j^0c_i)^2+
                           \sum_a(D_j^a b_{ai})^2\right)
         +\sum_{ai}t_{ai} I_i(c_i-b_{ai})^2
                      \right]\le \delta+\epsilon .                 \tag{1}
 \end{aligned}}
$$
并且对于只读真实 $Y$ 的光滑 $H$，同时有
$$
      \left|\operatorname{Cov}(H,M^2)
                  -\mathbb E\sum_i r_i c_i D_i^0 H\right|
                             \le\sqrt\epsilon\,\|H\|_2 .             \tag{2}
$$
精度表确定时还可在 (2) 中用依赖各批报告的光滑紧支测试，此时导数项换成
$$
   \mathbb E\sum_i r_i\left(c_i D_i^0 H+\sum_a b_{ai}D_i^a H\right).
$$
各阶段另有一项非负的条件两腿差没有计入。没有对格点张量加实指数权。

## 一批的恒等式

把读当前批以前的所有记录固定，当前自旋律即原律乘各点的对数二次权。已有磁腿系数写成
$$
                 h_i=h_i^0+\sum_{l<a}t_{li} b_{li}(Y_i-O_{li}) .
$$
$h^0$ 给定记录后确定，初始 $h=f$。取本批报告上的光滑紧支梯度 $b_i=b_{ai}$，$t_i=t_{ai}$。将系数更新为
$$
                  h_i'=h_i+D_i^a b_i+t_i b_i(Y_i-O_{ai}).
$$
固定所有真实 $Y$，只对新噪声平均，有
$$
  \mathbb E_{\rm new} h_i'=h_i,\qquad
  \mathbb E_{\rm new}[(h')^\top Qh']
     =h^\top Qh+\mathbb E_{\rm new}\left[
           \sum_i t_i I_i b_i^2+\sum_{ij} Q_{ij}(D_j^a b_i)^2\right].
                                                                    \tag{3}
$$
直接按噪声分部积分，见[散度形式](test.md#后验不等式的散度形式)。这里 $Q$ 和 $h$ 被固定，不影响分部积分，最后用本批梯度的对称性。

给定以往记录，记 $\bar m=\mathbb E[r^\top h\mid\text{以往}]$。选择本批的 $b$ 可使 $\bar m'=\mathbb E[r^\top h'\mid\text{以往及本批}]$ 在二阶均方下任意接近 $\bar m$。确实，当前批报告密度 $p$ 光滑正，其条件下 $\bar r_i=\mathbb E[r_i\mid\text{以往及本批}]$ 也光滑正且有界。两项更新在后验平均下给 $p^{-1}\sum_iD_i^a(p\bar r_i b_i)$，用[值域稠密](test.md#值域稠密)。若本批没有精度，则无须作选择。依次作上述选择，最末的 $\bar m$ 是一个均值 $V_0$ 的鞅终值，方差可任意小。

## 最后一层的旋转

现在固定全部报告，记更新完的系数为 $h$，$d_i=\partial h_i/\partial Y_i=\sum_a t_{ai} b_{ai}$，$T_i=\sum_a t_{ai}$，
$L_i=\sum_a t_{ai}(Y_i-O_{ai})$。把[空间恒等式](space.md#恒等式)里的 $\ell,m$ 换成
$$
  \ell_i=h_i+D_i^0 c_i+\sum_j K_{ij}(c_i-c_j)Y_j-L_i c_i,
         \qquad m_*=r^\top\ell-\sum_i f_i Y_i c_i .
$$
有
$$
 \begin{aligned}
  \mathbb E[m_*\mid O]&=\mathbb E[r^\top h\mid O]=\bar m,\\
  \mathbb E[m_*^2\mid O]
   &=\mathbb E\left[
      h^\top Qh+\ell^\top C\ell+\mathcal E(c)
       +\sum_{ij}Q_{ij}(D_j^0c_i)^2
               +\sum_i I_i(T_i c_i^2-2d_i c_i)\,\middle|\,O\right].
 \end{aligned}                                                       \tag{4}
$$
逐项说明与[双旋转计算](space.md#两个独立的旋转参数)的差别。取点质量变量为 $y$，在两根扰动源里用 $A_i=h_i(Y)+D_i^0c_i(y)$。转动前分部积分时 $h_i(Y)$ 不对 $y$ 微分，给出 $h^\top Qh$。转动后原有报告的对数密度给一次项 $-L_i c_i(X_i u+Z_i v)$ 及混合系数 $-T_i c_i^2 X_i Z_i$。源里的 $h_i(Y)$ 转动后又给 $2d_i c_i X_i Z_i$。两根外腿仍是 $M,P$，所以 $\mathcal E$ 的接地端与 $m_*$ 的减项用 $f$。这样就得到 (4)。一次项给定报告后还可乘 $H(Y)$，有
$$
     \mathbb E[m_*H\mid O]
         =\mathbb E[H r^\top h-\sum_i r_i c_i D_i^0 H\mid O] .
                                                                    \tag{5}
$$
因此取梯度 $c$ 时，$m_*-r^\top h$ 是相对后验的散度型算子。由[球面上的同一稠密性](space.md#逼近常数)，可以令 $m_*$ 在二阶均方任意接近 $\bar m$。因为报告似然光滑正，给定报告的球面测度仅多了这一光滑因子，$r_i$ 没有改变。

把 (3) 逐批求期望相加并代入 (4)，对 $I_i$ 的系数恰为
$\sum_a t_{ai}b_{ai}^2+T_i c_i^2-2d_i c_i=\sum_a t_{ai}(c_i-b_{ai})^2$。故 (1) 左边再加 $\mathbb E\ell^\top C\ell$ 恰是 $\delta+\mathbb E(m_*-V_0)^2$。对 (5) 求平均，由 (3) 首式可逆向撤去所有报告，在 $r^\top h$ 处只余 $V$。由 Cauchy 得 (2)。精度确定且 $H$ 还读报告时，对各次更新项给定 $Y$ 直接在本批高斯噪声上分部积分，后批报告不依赖这一批的噪声，故只多出所列一阶项。

## 选择及可积性

可在每批上只选有限多个确定的光滑紧支势函数之一。先对当前观测集合取一份可数稠密表，按紧支上含二阶导数的一致逼近取稠密，在每种集合上都加入零。给定过去记录，取前 $k$ 项中使 $\mathbb E[(\bar m'-\bar m)^2\mid\text{以往}]$ 最小的首项，若本批最大精度超过 $k$ 就取零。这是可测选择，条件误差随 $k\to\infty$ 趋零，由选零的误差支配。后一误差的期望至多是当前 $\mathbb E(r^\top h)^2$，已经有限。实际上固定 $k$ 后每次更新只增加有界项，因 $Y$ 有界、已选的函数在本批报告上紧支、更新处精度有界。故从首批起可依次固定所用截断，令方差增量小于任给的正数，且 (3) 各项可积。

终端球面也在可数稠密势中取前 $k$ 项最优者，仍由选零时的条件误差支配。由 (4) 完成平方后正项均可积，且 $\mathbb E(m_*-V_0)^2$ 可做到至多 $\epsilon$。有限图上 $f>0$，故 $\mathbb E\sum r_i|c_i|$ 亦由接地项控制。无需无穷维随机方程的存在性。

## 与单一后验的关系

若只在给定一批报告的图上直接工作，固定任意 $h_i=h_i^0+d_i Y_i$，$d_i$ 只在 $T_i>0$ 时非零。(4) 在 $m_*\to\bar m$ 后给出[仿射不等式](../saturation/newton/affine.md#后验的约束)的等号分解，差项正好是条件两腿差、空间能量、真实横坐标的 Hessian 能量及
$$
         \mathbb E\!\left[\sum_{T_i>0}
                    I_i T_i(c_i-d_i/T_i)^2\,\middle|\,O\right]
$$
四者之和的极限。特别原图就有确定的单轴权
$\exp(\sum_i l_i Y_i-\tfrac12\sum_i T_i Y_i^2)$ 时，取 $h=f$，同一证明在该图的四点亏损内再控制 $\sum_i T_i I_i c_i^2$。这是按实际时间在路径内点对 $c$ 作平方控制。前述多批结论直接在原图零场的亏损内使用，但需同时保留各批的 $b$，不能把它们当成零。
