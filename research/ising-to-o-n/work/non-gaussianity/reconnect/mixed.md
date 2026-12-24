# 一枚真根与一枚远尺度平滑根的四阶混合项

**研究推导，待复核。** 取三维最近邻零场球面铁磁，固定有限 $N\ge2$，采用[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先取热力学极限。沿用[局部双根](../arrival/triple.md)的 $z,V,L=-\Delta_{\rm lat}$ 及 $d_t,e_t,\eta_t^2=d_t+e_t^2$，允许扩大固定几何常数。采用复色规范记
$$
     S(p,q;f,g)=
       \frac{V(p,f)V(q,g)+V(p,g)V(q,f)
                             -\langle z_p z_q\bar z_f\bar z_g\rangle}2 ,
                        \qquad S_p(f,g)=S(p,p;f,g).
$$
由[带号四腿的正性](../summable/average.md#两对变量的正性)，$p,q\ge0$ 时这是实窗 $f,g$ 上的半正定型。与该文实色规范只差固定常数。

## 结论

令 $t\le R$ 为充分大的二进半径，$p$ 为支于 $Q_{t/100}$ 的任意格点概率。令
$$
       \delta_t=L[\phi(\cdot/t)],\qquad
       \operatorname{supp}\phi\subset\{1\le |x|\le C\},
$$
$\phi$ 实光滑，有固定的支撑及导数界。$q_R$ 为支在 $Q_{CR}$、高度至多 $C R^{-3}$ 的非负窗，允许与 $p,\delta_t$ 重叠。则
$$
     \boxed{\quad
       0\le S(p,q_R;\delta_t,\delta_t)
             \le C'\frac tR
                  \left(d_t+\eta_t\sum_{s\ge t}
                              \min(1,R/s)\,e_s\right).
           \quad}                                                   \tag{1}
$$
本页尺度和均只取二进半径。特别取 $w_t=L[\chi(\cdot/t)]$，其中 $\chi$ 为固定光滑径向函数，在单位球内为 $1/2$，在半径二外为零。对 $u\le b\le R$ 二进、$p$ 支于 $Q_{u/100}$，置 $\delta=w_b-w_u$，则
$$
     \boxed{\quad
       S(p,q_R;\delta,\delta)
          \le C'\left(\frac bR\right)^{1/4}
               \sum_s 2^{-|\log_2(s/b)|/4}\eta_s^2 .
                   \quad}                                          \tag{2}
$$

## 近区的一次平均

把 $q_R$ 换成真点 $y$，写所得 $S(p,y;\delta_t,\delta_t)$ 为 $M(y)$。它非负，且对任一固定 $C_1$ 有
$$
                  \sum_{Q_{C_1t}}M(y)\le C_2 t^3 d_t .              \tag{3}
$$
取高 $O(t^{-3})$ 的非负光滑窗 $h$ 在 $Q_{C_1t}$ 至少为 $t^{-3}$，只须估计 $S(p,h;\delta_t,\delta_t)$。将两根都乘 $\sqrt t$，两反端都除以 $\sqrt t$，总量不变。这是四阶累积量的固定倍数。在任一边长 $t$ 的格盒上把四个位置同时作均匀平移，平移不变性使数值不变。$h$ 与两枚 $\delta_t$ 的定标母窗有一致光滑界，按[整词平移的 Fourier 展开](../plateau/spread.md#两枚标签的平移平均)，每个展开的绝对系数和一致有界。对 $p$ 中任一点，连同三枚频率相位一起平均后高度至多 $C t^{-5/2}$。故四枚都是普通体积磁窗，用[四阶估计 (1)](../summable/average.md#两对变量的正性)得 (3)。

## 远区只在单反端上作格点 Laplace

令
$$
        J=z_p\bar z_{\delta_t}^{\,2}
                          -2 V(p,\delta_t)\bar z_{\delta_t},
                    \qquad M(y)=-\tfrac12\langle J z_y\rangle .
$$
在距原点为充分大固定倍数 $t$ 的六张整面上有
$$
                           \|J\|_\Theta\le C\sqrt t\,\eta_t .        \tag{4}
$$
确实第一项除以 $\sqrt t$ 后是 $\sqrt t\,z_p$ 及两枚 $\bar z_{\delta_t}/\sqrt t$ 的乘积。按[单点三腿的整词平滑](../plateau/maximum.md#固定点与整词平滑)，先在每份反射词中作整体平移，再展开两枚平滑窗。于是反射平方里所有六阶累积量及四阶累积量乘二点的分拆总共至多 $C d_t$。纯二点分拆回到平移前计算，每枚 $\delta_t/\sqrt t$ 与同侧 $p$ 有正比例间隙，跨侧亦然，每一配对若含一枚这种腿就付 $O(e_t)$，含两枚则付 $O(e_t^2)$，由[分离 Laplace 二点](../summable/laplacian.md#离开原点的界)。最后 $|V(p,\delta_t)|\lesssim e_t$，且 $\bar z_{\delta_t}/\sqrt t$ 的反射范数有界。这证明 (4)。

由[六面传播](../../continuity/prediction.md#结论)，距原点 $s$ 的远面上 $\|J\|_\Theta\lesssim t\eta_t/\sqrt s$。对 $|y|_\infty\asymp s\ge C_3t$，取间隙为正比例 $s$ 的中间面，$L z_y$ 在该面上反射范数至多 $C e_s s^{-5/2}$。因此
$$
                 |LM(y)|\lesssim t\,\eta_t e_s\,s^{-3}.              \tag{5}
$$
普通二点及其格步差的转移上界同样给出
$|M(y)|\lesssim t\,\eta_t/s$ 与 $|\nabla M(y)|\lesssim t\,\eta_t/s^2$。

## 位势分部

取格点 Green 核 $K=L^{-1}\delta_0$ 和 $\Phi=K*q_R$。由[格点核与一阶差分界](../plateau/border.md#外点写成体积窗和小反射向量)，
$$
       |\Phi(y)|\lesssim(R+|y|)^{-1},\qquad
           |\nabla\Phi(y)|\lesssim(R+|y|)^{-2}.
$$
取光滑截断 $\xi$，在 $Q_{C_3t}$ 为一，在 $Q_{2C_3t}$ 外为零，前两阶格步差为 $O(t^{-1}),O(t^{-2})$。于是
$$
     \sum_y q_R(y)M(y)
           =\sum_y L(\xi\Phi)(y)\,M(y)
                     +\sum_y(1-\xi(y))\Phi(y)\,LM(y).
$$
在大盒上分部后再去掉大盒即可，两函数和一次差分的远区界使边界和为 $O(t\eta_t/\text{盒长})$。第一项用 $|L(\xi\Phi)|\lesssim 1/(Rt^2)$ 及 (3)，第二项逐壳用 (5)，得到 (1)。

最后记 $a=t/R,\ c_s=\min(1,R/s)$。用 $2xy\le x^2+y^2$ 及几何和也可写成
$$
     S(p,q_R;\delta_t,\delta_t)
        \lesssim \sum_{s\ge t}
                       (t/R)^{1/2}(t/s)^{1/4}\eta_s^2 .            \tag{6}
$$
例如 $a c_s\le a^{1/2}(t/s)^{1/4}$，对应的 $\eta_t^2$ 费用按 $s$ 可和。对 $\delta=\sum_{u\le t<b}(w_{2t}-w_t)$ 用半范数三角及按 $(t/b)^{1/8}$ 加权的 Cauchy，平方后只需对 (6) 付 $(b/t)^{1/8}$ 再相加。对固定 $s$ 在 $t\le\min(s,b)$ 上按几何比求和，得 (2)。

## 一次正源变化不需要平滑根自身的平方

现在位置尺度任意，$p,q$ 只需非负，不作质量归一。对实窗 $f$，写
$$
      \mathcal L_p(f)=\log\langle\exp(z_p+\bar z_f)\rangle,\qquad
                       T_p=D^3\mathcal L_p(0).
$$
负源变量 $f$ 的负 Hessian 是 $S_p$。以下 $\partial_q$ 表示把**正源**从 $p$ 沿 $q$ 求导。若 $h\ge0$ 及 $V(p,h),V(q,h)\le1$，则
$$
       \boxed{\quad
       |\partial_q T_p(f,f,h)|
                 \lesssim S_p(f,f)+S(p,q;f,f).
             \quad}                                                 \tag{7}
$$
这里没有 $S_q(f,f)$。实际上对任意实 $v$，
$$
       |\partial_q T_p(v,v,v)|
                    \le 6 S(p,q;v,v)\sqrt{S_p(v,v)} .                \tag{8}
$$

证明 (8) 可先用[齐次稳定逼近与实极点](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)。在有限图上把正源换为倒数 $y$ 并乘足够的单项式 $\prod y_i^{m_i}$ 齐次化。记所得稳定多项式为 $P$。从正背景 $x$ 出发，$v$ 只改负源变量，$w_i=q_i y_i^2$ 只改正源倒数变量。于是
$$
        D_w\log P(x+t v)=\sum_j\frac{c_j}{1-s_j t},
                     \qquad c_j\ge0,\quad s_j\in\mathbb R .
$$
非零 $s_j$ 是 $P(x+t v)$ 的部分根的倒数，故
$$
              |s_j|\le\sqrt{-D_v^2\log P(x)} .
$$
这里 $\partial_q$ 在原变量相当于 $-D_w$ 再加对负源无关的常数项。对分式的三次导数取模，至多为二次导数的三倍乘 $\max |s_j|$。于是取稳定逼近的极限、再把背景退到 $(p,0)$，用 $\partial_q S_p(v,v)=2 S(p,q;v,v)$ 即为 (8)。在该点 $Z(p,0)=1$，负源微分的每个固定阶都只涉及相同阶的正源，所以热力学极限只涉及有限阶矩。

在 $A(f)^2=S_p(f,f)+S(p,q;f,f)$ 半范数中，(8) 的右端至多 $6A(v)^3$，因此极化给出 $|\partial_q T_p(f,f,h)|\lesssim A(f)^2 A(h)$。由平面荷非负性，
$S_p(h,h)\le V(p,h)^2$ 及 $S(p,q;h,h)\le V(p,h)V(q,h)$，即得 (7)。同一结论允许两个普通二点上界为任意固定常数。

尤其[净一荷记录扣掉普通配对后的 (7)](../arrival/triple.md#风险项中的普通二点可以先扣掉)给出的积分等于
$$
 \begin{aligned}
    &4[s t^2 u]\,e^{-tV(p+s q,f)}
                     \langle e^{z_{p+s q}+t\bar z_f+u\bar z_h}\rangle\\
    &\qquad=2\left(\partial_q T_p(f,f,h)
                -2 S(p,q;f,f)V(p,h)-S_p(f,f)V(q,h)\right).
 \end{aligned}
$$
因此该积分的绝对值同样由 (7) 的右端控制。即使 $q$ 与 $f$ 重叠，$V(q,f)$ 也不出现在此上界中。
