# 无限定向轨迹的有序两点与沿途占用

固定 $N\ge3$ 的三维最近邻铁磁任一有序点，取 $\nu=\nu_{\mathbf e_1}$，记 $m=m_*(\beta)>0$、$\rho$ 为零场刚度，$A=m^2/\rho$，$\lambda=A/m$。用[投影图](trajectory.md)和[每支箭分得的时间](return.md)。以下为研究推导，待复核。

## 结论

在每条无限定向轨迹 $\gamma$ 上，按顺序在每支箭的到达点 $i$ 停留 $r_i d_{i,a}$，记路径为 $X^\gamma_s$。给任意连续紧支实函数 $f,g$ 及连续紧支 $v\ge0$，记 $f_x=f(x/R)$，其余同理。则**在原来的零场图律**下，
$$
 \boxed{\begin{aligned}
    &\frac1{R^5}\sum_{\gamma\text{ 无限}}\int_{s<t}
     f_{X^\gamma_s}g_{X^\gamma_t}
       \exp\left(-\frac2{R^2}\int_s^t v_{X^\gamma_u}\,du\right)ds\,dt\\
    &\hspace{30mm}\longrightarrow\frac A2
             \langle f,(-\Delta+\lambda v)^{-1}g\rangle
                              \qquad\text{于 }L^1 .
 \end{aligned}}                                                      \tag{1}
$$
右边是全空间上的 Green 核。特别，(1) 读出的是一份图中所有无限轨迹的实测有向两点，不只是在所有图上取期望。核相当于单位体积时间密度 $m$、生成元 $D\Delta$ 的布朗路径，加沿途杀死率 $2v$，其中
$$
                         D=2m/A=2\rho/m .
$$
这里只陈述有序两点及其间的占用律，不由此断言整条典型轨迹已有过程极限。

时间在两个方向均延伸到无穷大。确实用每点无限入箭的计数作为根权，条件于选中后继连续走一步的移位保测度，由平移不变的质量输运或对各相邻根作有限求和可知。每步时间严格正，遍历定理在这个有限测度下给正的条件均值，两个方向的时间都发散。再对点取可数并。每个有限集被每条轨迹访问有限次，因为每点入度有限。

## 小正场下的长波

给 $H_i=R^{-2}v_i$，按[用实际轴场切开定向轨迹](cut.md)记改权态为 $\nu_H$。记
$$
   B_R(q)=R^{-2}\sum_i q_i(T_i-m),\qquad
   Y_R(q)=R^{-5/2}\sum_i q_iY_i
$$
及相应的 $Z_R$。固定非负连续紧支 $q$，则
$$
       \sup_R \nu e^{u B_R(q)}<\infty\qquad(u\ge0).                 \tag{2}
$$
具体地，在大偶周期图加小齐次正场 $a$，对各点的指数用单点棋盘估计，相当于每个点的因子各反射铺满全图、取期望的体积次根再连乘。可沿二次幂周期图取体极限后 $a\downarrow0$，得
$$
       \log\nu e^{uB_R(q)}
        \le\sum_i\big[p(u q_i/R^2)-p(0)-m u q_i/R^2\big].
$$
这里 $p$ 为单位体积压强。由[纵向磁化率](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md)积分，方括号至多 $C(u q_i/R^2)^{3/2}$，故得 (2)。

由[一次和二次长波](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md#结论)，在原态下
$$
    (Y_R,Z_R,B_R)\Longrightarrow
         \left(\Phi_1,\Phi_2,-\frac1{2m}
                    \sum_{a=1}^{N-1}:\!\Phi_a^2\!:\right),
$$
对任意有限多测试联合成立，且有全部固定阶矩收敛。各 $\Phi_a$ 为独立场，协方差 $A(-\Delta)^{-1}$。由 (2)，把联合律乘 $e^{B_R(v)}$ 再归一仍可传分布及全部矩。特别在 $\nu_H$ 下，$Y_R,Z_R$ 联合趋于两个独立中心高斯场，协方差均为
$$
                      G_v=A(-\Delta+\lambda v)^{-1}.                \tag{3}
$$
可把 $v^{1/2}A(-\Delta)^{-1}v^{1/2}$ 在支撑上对角化，其核平方可积。有限秩的负 Wick 平方倾斜用普通高斯积分得到
$$
              G-Gv^{1/2}(mI+v^{1/2}Gv^{1/2})^{-1}v^{1/2}G,
            \qquad G=A(-\Delta)^{-1}.
$$
负平方倾斜的每个正阶矩由特征值平方和控制，令秩趋于无穷即得 (3)。同时 $B_R(q)$ 在 $\nu_H$ 下每个固定阶矩有界。原律和改权律对整份图及随附随机量互相连续到如下程度。沿任一序列，若一侧某事件概率趋零，另一侧也趋零。因密度 $e^{B_R(v)}/\nu e^{B_R(v)}$ 一致可积且在原律下分布极限严格正。额外的切点可在两侧按同一条件律抽取。

## 只看改场后的开迹

下面先用 $q\ge0$，对切开后的图，记
$$
       U_\gamma(q)=R^{-5/2}\int_\gamma q_{X_s}\,ds,\qquad
       J(q)=\sum_{\gamma\text{ 开迹}} U_\gamma(q),\qquad
       C(q)=\sum_{\gamma\text{ 开迹}}U_\gamma(q)^2 ,
       \qquad c_R(q)=mR^{-5/2}\sum_i q_i .
$$
闭圈也有同一定义的 $U$。记 $a_q=\langle q,G_v q\rangle$。由[横纵表示 (3)](return.md#结论)及其[改场版](cut.md#加场与切点)，$J(q)$ 是 $R^{-5/2}\sum q_i T_i$ 给定未染色图及各入箭时间、两个空位的时间和后的条件均值。故
$$
        \mathbb E_H(J(q)-c_R(q))^2=O(R^{-1}),
       \qquad
       \mathbb E_H\sum_{\gamma\text{ 闭圈}}U_\gamma(q)^2=O(R^{-1}).
                                                                    \tag{4}
$$
这里用了纵向变量中心化后为 $R^{-1/2}B_R(q)$，以及全方差公式。空位的横向二点项至多 $R^{-5}\sum q_i^2=O(R^{-2})$。由 (3)、(4) 得 $\mathbb E_H C(q)\to a_q$。

下一步要证明
$$
               C(q)\to a_q\text{ 于 }L^1,\qquad
          \max_{\gamma\text{ 开迹}}U_\gamma(q)\to0\text{ 于概率}.   \tag{5}
$$
给 $u>0$，用[幂零插入 (1)](return.md#结论)，
$$
  \mathbb E_H e^{-u c_R(q)}
                 \prod_{\gamma\text{ 开迹}}(1+uU_\gamma(q))
   =\nu_H e^{u R^{-1/2}B_R(q)+\mathrm i u Y_R(q)}
       \longrightarrow e^{-u^2 a_q/2}.
$$
正指数的可积性由 (2) 得到。左边可将 $c_R$ 换成 $J$，因为换后乘积至多一，$e^{u(J-c_R)}\to1$ 于 $L^1$ 由 (4)、条件 Jensen 和同一指数矩界。又
$$
    e^{-uJ}\prod(1+uU_\gamma)
       =\exp\left(-\tfrac12u^2 C+
                  \sum b(uU_\gamma)\right),\qquad
         b(x)=\log(1+x)-x+x^2/2 .
$$
在 $x\ge0$ 上 $b$ 从零严格递增。去掉 $b$ 项再取 Jensen，下界为 $e^{-u^2\mathbb E_H C/2}$，与已知极限相同。所以 $C$ 的 Laplace 变换趋于常数 $a_q$ 的变换，结合均值收敛即得 $L^1$ 收敛。两步不等式的误差都趋零，又 $C$ 紧，故 $\sum b(uU_\gamma)\to0$ 于概率。这证明 (5)。

## 时间有序的差

开迹上记
$$
      P(f,g)=R^{-5}\sum_\gamma\int_{s<t} f_{X_s}g_{X_t}\,ds\,dt .
$$
对符号任意的 $f,g$，先用非负分解和 (5) 的极化得到
$$
                   P(f,g)+P(g,f)\to\langle f,G_vg\rangle
                                                   \text{ 于 }L^1 .
$$
为确定差 $B=P(f,g)-P(g,f)$，用[两根横轴的有序乘积 (2)](cut.md#两根不同横轴的有序乘积)，其中两份测试均乘 $R^{-5/2}$。沿每条开迹的矩阵的 $++$ 元为
$$
       1-\tfrac12(U_\gamma(f)^2+U_\gamma(g)^2)
                \ \pm\ \mathrm i B_\gamma
                        + O(U_\gamma(|f|+|g|)^3),
$$
$B_\gamma$ 为该迹给 $B$ 的贡献。符号取决于矩阵读序，在所有迹上一致。公式由 $\sigma_Y\sigma_Z=\mathrm i\sigma_T$ 展开至二阶得到，在各 $U_\gamma(|f|+|g|)\le1$ 时余项常数一致。由 (5)，所有三阶余项之和依概率趋零，二次项各自平方和亦然。闭圈的乘积与一之差由常数倍的闭圈平方和控制，因其迹的一次项为零，空位总误差 $O(R^{-2})$。于是该页 (2) 右边的随机乘积与
$$
                 \exp\left(-\tfrac12(a_f+a_g)\pm\mathrm iB\right)
$$
之差依概率趋零，其中 $a_f=\langle f,G_v f\rangle$。二者均有界，左边由 (3) 趋于 $e^{-(a_f+a_g)/2}$，故 $\mathbb E_H e^{\pm\mathrm iB}\to1$。将 $g$ 乘任意实常数即知 $B\to0$ 于概率。再由 $|B|\le C(|f|+|g|)$ 及 (5) 得 $L^1$ 收敛。这证明 $P(f,g)\to\tfrac12\langle f,G_vg\rangle$。

## 回到原图

现在在原律下照[切点规则](cut.md#加场与切点)抽独立切点，不施加指数改权。由第二节的事件转移，$P(f,g)$ 仍依概率趋于同一常数。令 $q=|f|+|g|$。来自原无限轨迹的开段的绝对贡献至多原无限轨迹的 $\sum U_\gamma(q)^2$，因为切分只会减小平方和。它由 (5) 的 $v=0$ 情形一致可积。来自原闭圈的开段贡献至多原闭圈的平方和，按 (4) 期望为 $O(R^{-1})$。空位产生的开迹贡献至多 $R^{-5}\sum q_i^2$。因此仍有 $L^1$ 收敛，且只保留来自原无限轨迹的开段即可。最后给定原图和点时间，仅平均独立切点，由[切点概率 (1)](cut.md#加场与切点)恰得 (1)。
