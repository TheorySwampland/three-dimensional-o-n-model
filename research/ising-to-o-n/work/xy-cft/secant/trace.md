# 相对迹热向量的盘模导数

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。把[完整物理空间中的相对迹 (1)、(2)](../pairball/physical.md#结论)代入[跨场的强径向导数](family.md)。所得密度只读维三初级态的全物理范数，因此允许真磁压缩中不可见的部分。结果是在完整物理盘模对数的二次型上给出的，未把迹项直接等同于内在势的导数。

## 结论

按相对迹的记号，对于磁聚点列 $\Phi_i\to P$，设 $P$ 伸缩不动。按单位距离的磁二点归一，取 $c_i>0$，充分小的固定 $\nu>0$，
$$
   Z_i=\theta_{\Phi_i}/c_i,\qquad
      \sqrt{A(S_t\Phi_i)}\le C c_i e^{\nu|t|}
                                \qquad(t\in\mathbb R).
$$
使用[物理嵌入](../cofinal/family.md#一个共同的嵌入)的外层超滤 $\mathscr V$。记
$$
  m_*=\lim_{\mathscr V} A(\Phi_i)/c_i^2=\|\zeta\|^2,\qquad
   \eta_i(u,x)=U_i(x)e^{-uH_i}Z_i(0)\Omega_i,\qquad u>0,\quad x\in\mathbb R^2,
$$
其中 $\zeta$ 是物理径向能量三的旋转标量初级态，允许为零。盘模对数含 $2\pi$，径向密度按 $dr\,d\theta/(2\pi)$ 归一。取
$$
     A_0=r^2+u^2+|x|^2,\qquad
     D_0=(A_0^2-4r^2|x|^2)^{1/2}.
$$
则在任意紧正半径段上，有
$$
 \boxed{\qquad
       p_{\eta_i(u,x)}^{(i)}(r,\theta)
           \longrightarrow_{\mathscr V}
    \frac{3\pi m_*}{(2u)^6}
       \frac{D_0^3}{r^2 u\,(A_0-2r x\cdot n_\theta)^2}
                      \quad\text{于 }L^1(dr\,d\theta).
       \qquad}                                                      \tag{1}
$$
同时对同轴不同热长度的两槽有
$$
 \boxed{\qquad
     p^{(i)}_{\eta_i(u,0),\eta_i(v,0)}(r,\theta)
           \longrightarrow_{\mathscr V}
             \frac{6\pi m_*}{(u+v)^7}
                         \left(1+\frac{uv}{r^2}\right)
                         \quad\text{于 }L^1(dr\,d\theta).
      \qquad}                                                       \tag{2}
$$
这里 $p_{\xi,\eta}$ 是联合密度的极化。在任意 $0\ne h_i\to0$、$f_i\to f$ 一致收敛的连续径向形变中，盘模差商依[跨场式 (2)](family.md#结论和向量)同步趋于右边对 $f(\theta)\,d\theta/(2\pi)$ 的积分，收敛在 $L^1(dr)$ 中。参数 $x,u,v$ 可在紧集内取趋于规定值的列。

## 小盒图及热向量的谱尾

[完整物理相对迹 (2)](../pairball/physical.md#结论)给
$$
         [\eta_i(u,x)]_{\mathscr V}
                =J\eta(u,x),\qquad
          \eta(u,x)=(2u)^{-3}U(x)L_u\zeta ,
$$
$L_u$ 为长度乘 $u$ 的酉。对移动参数的版本用[平移强收敛 (3)、(6)](../cofinal/family.md)和固定较小热隙上的能量截断即可。

给定真实时空中一只积分一的实光滑紧支试验 $f$，写 $f_\epsilon(X)=\epsilon^{-3}f(X/\epsilon)$，先在 $x=0$ 处理。由[相对板界 (3)](../pulse/response.md#从一张镜面到自由预测)及[从局部真空向量到共同空间](../pairball/physical.md#从局部真空向量到共同物理空间)，
$$
       \xi_{i,\epsilon}=Z_i(f_\epsilon)\Omega_i
$$
与其伴随真空像在半径 $C\epsilon$ 的物理双锥的 Tomita 图中。具体用该处局部代数从属截断、提升及两槽的范数极限，即使只在真磁空间有板界也够。两槽范数至多 $C_f\epsilon^{-3-\nu}$，按尺度律或在时间能带求和均可。另一方面
$$
      \|\eta_i(u,0)-e^{-uH_i}\xi_{i,\epsilon}\|
                        \le C_{f,u}\epsilon .
$$
这是将 $f_\epsilon$ 在带热隙的点向量上作平移平均，每次平移的导数由谱锥及半份热隙上统一的向量范数界控制。空间平移至 $x$ 时两项界不变。所有固定 $\epsilon$ 的极限向量也有相同性质，由相对迹的物理图及相同热逼近。

取 $0<a<b$ 使所用紧段在 $(a,b)$ 内，$\epsilon$ 小到 $C\epsilon<a/8$。对 $R=a/2,2b$ 取模谱 $|K_{R,i}|>M$ 的投影。由[两张实开片 (1)](../armmotion/heat.md#两张实开片)，在该投影下 $e^{-uH_i}\xi_{i,\epsilon}$ 的范数至多
$C\epsilon^{-3-\nu} e^{-\gamma M}$，对位置在固定紧集、热长度在正紧集上一致。故 $\eta_i$ 的尾范数不超过
$$
                  C(\epsilon+\epsilon^{-3-\nu} e^{-\gamma M}).
$$
取 $\epsilon=e^{-\gamma M/(5+\nu)}$ 给共同指数尾。极限向量也一样。对固定小 $\epsilon$，平滑热向量在[端点闭包](family.md#以极限网的向量取逼近)内。它们在 $\epsilon\to0$ 时于该范数下收敛到 $\eta_i$，只要在模谱的 $M=C'\log(1/\epsilon)$ 处分开，低段用向量范数差，高段用上面两项指数尾，$C'$ 充分大即可。极限向量同理。于是[强径向导数 (1)、(2)](family.md#结论和向量)的全部条件成立，剩下只需计算极限物理网内的密度。

## 同轴的两槽

在 $P$ 的[完整共形表示 (1)](../fixed/group.md#结论)上，
$$
           K_r=\pi(rH-C/r),\qquad C=I_{\rm p} H I_{\rm p}.
$$
记 $\eta_v=\eta(v,0)$。由时间平移半群及[真迹反射平方](../pulse/response.md#结论)，
$$
    \langle\eta_u,\eta_v\rangle=(u+v)^{-6}m_*,\qquad
      \langle\eta_u,H\eta_v\rangle=6(u+v)^{-7}m_* .
$$
后一式由求导得到。令 $L_{e^s}=e^{isB_0}$。在标量初级态上有 $C\zeta=(3+iB_0)\zeta$，见[热与模的换元](../pairball/physical.md#与热磁槽比较恢复全部范数)。因 $CL_v=vL_v C$，
$$
        C\eta_v=v(6+v\partial_v)\eta_v,\qquad
        \langle\eta_u,C\eta_v\rangle=6uv(u+v)^{-7}m_* .
$$
两槽均旋转不变，联合密度按角度恒定，故求 $\partial_r\langle\eta_u,K_r\eta_v\rangle$ 即得 (2)。

## 移回盘心

只用保时间零平面的共形子群。用[五维矩阵表示 (2)](../fixed/group.md#十个实参数)的水平平移 $n(y)$、伸缩 $l_\lambda$、旋转及水平特殊共形元 $k(w)$。在上半空间坐标 $(u,x)$ 中，它们分别作通常的平移、共同伸缩、旋转以及
$$
       (u,x)\longmapsto
          \frac{(u,x+(u^2+|x|^2)w)}
                  {1+2 w\cdot x+|w|^2(u^2+|x|^2)} .
$$
对归一至同一范数的向量 $\psi(u,x)=U(x)L_u\zeta$，若 $g(u,x)=(u',x')$，则
$$
                U(g)\psi(u,x)=\psi(u',x').                         \tag{3}
$$
确实前三种运动不需另证。一般地 $l_{1/u'} n(-x')g n(x) l_u$ 固定上半空间点 $(1,0)$。在五维表示中，此点对应 $a=c=1$、空间坐标零、时间坐标零的单位负向量，群还固定时间轴。因而稳定子是其余三个正方向的旋转，生成元为平面旋转及 $n'_v-k'_v$。后者按五维矩阵将 $(a,X,c)$ 送至 $(-2v\cdot X,(a-c)v,2v\cdot X)$，只在这三个正方向转动。$\zeta$ 在该旋转群下不动，见[完整物理标量](../pairball/physical.md#用盘模的四分之一幂读一点)。沿参数连续取提升，稳定子仍在其旋转覆盖中，得 (3)。

给定 $r,u,x$，取
$$
   \beta=\frac{2r x}{A_0+D_0},\qquad
   g=n(-r\beta)\,l_{1-|\beta|^2}\,k(-\beta/r).
$$
有 $|\beta|<1$。这是保半径 $r$ 盘的变换，极点在闭盘外，$\beta=0$ 时取恒等。将 $\beta$ 改为 $t\beta$，$0\le t\le1$，全过程均如此。因此可用[物理网的局部共形群律](../fixed/group.md#结论)逐段移动该盘及充分小的边界扰动。直接代入得
$$
 \begin{gathered}
       g(u,x)=(u',0),\qquad
          \frac1{u'}+\frac{u'}{r^2}=\frac{D_0}{r^2 u},\\
    \lambda(\theta)=
       \frac{1-|\beta|^2}{1-2\beta\cdot n_\theta+|\beta|^2}
                 =\frac{D_0}{A_0-2r x\cdot n_\theta}.
 \end{gathered}
$$
这里 $\lambda$ 是圆周上的局部长度倍率。第一行也可由
$(r^2-u'^2)/u'=(r^2-u^2-|x|^2)/u$ 验证。

对光滑径向增量 $hf(\theta)$，像圆周的径向一阶增量为 $h\lambda(\theta)f(\theta)$，在对应新极角 $\theta'$ 读取，且 $d\theta'=\lambda(\theta)d\theta$。这是保角性及内外侧不变的结果，误差为一致 $O(h^2)$。由 (3)，$U(g)\eta(u,x)=(2u)^{-3}\psi(u',0)$。对后者用同轴式，换回原角度还须乘 $\lambda^2$，一次来自法向位移、一次来自角测度，恰得 (1)。

说明向量随半径改变时的零测集问题。先在所有正有理 $u'$ 上对 $\psi(u',0)$ 同时使用[几乎处处全步长导数](point.md#结论)。如向量只由端点范数闭包得到，同文末节取逼近误差平方可和即可，盘读数已知绝对连续。固定这样的半径时，差商在 $\|f\|_\infty\le L$ 下一致被 $(K_{r+L|h|}-K_{r-L|h|})/|h|$ 约束，其正形式由 $C_{r,L}(H+C)$ 控制。$\psi(u',0)$ 在此形式范数中连续，由同轴两槽的公式可见。因此同一半径上对全部实 $u'>0$ 均可用同轴读数。光滑形变的像在 $o(|h|)$ 径向误差下由两侧夹逼；对一般连续剖面再用光滑上下逼近。这证明了依赖 $r$ 选取 $g$ 后的公式。

特别在[微小整轨每一刻的归一](../pairball/peak.md#完整物理单位方向和非静止的必要条件)下取 $c_i=\sqrt{A(\Phi_i)}$，则 $m_*=1$。虽然完整物理密度在此归一下完全确定，它不区分同一范数的不同物理标量荷，也未给出跨场熵差的线性表示。
