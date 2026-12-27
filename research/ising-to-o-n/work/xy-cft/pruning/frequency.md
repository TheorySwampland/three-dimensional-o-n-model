# 高度固定时归一迹配对的切向频率

**研究推导，待复核。** 接[面积热估计](area.md)，在全部磁聚点上一致。目的在于把除以 $d_\Phi$ 的极限传入零频。对 $d_\Phi>0$，取
$$
     U_z=u_z(0)/d_\Phi,\qquad B=fg-E[fg],\qquad
     c_z(x)=\langle U_z,\sigma_x B\rangle .
$$
仍取有正时间余量的光滑体窗多项式 $F,G$。对 $B$ 只保留内部同时反号的偶部；这不改变 $c_z$。以下在 $0<z_0\le z\le z_1<\infty$ 一致。

## 结论

$c_z$ 的切向 Fourier 变换有连续版本。存在 $\alpha>0$ 使
$$
 \boxed{\quad
     \sup_p|\widehat c_z(p)|+
       \sup_{p\ne q}\frac{|\widehat c_z(p)-\widehat c_z(q)|}
                           {|p-q|^\alpha}
                  \le C_{z_0,z_1,F,G}.
       \quad}                                                       \tag{1}
$$
不用 $\theta/d_\Phi$ 的真球面高阶矩估计。若 $\Phi_n\to\Phi$，且相应归一迹和任意固定分离磁点的配对都有极限，则
$$
     \lim_n\frac1{d_{\Phi_n}}\int_{z>0} z\,
                E[u_z(x) f_n g_n]\,d^2x\,dz                         \tag{2}
$$
存在，并只取决于极限磁律及这些配对。记号 $u_z(x)$ 在积分中取第 $n$ 份场。若所有归一配对极限均为零，(2) 为零。这个推论不要求 $d_{\Phi_n}$ 有正下界。

## 能量的等距表示

记 $\mathcal E=\operatorname{Dom}H^{1/2}$。由[能量密度](first.md#正性密度和连续性)和[总质量与一次矩](mass.md#结论)，有一个 Hilbert 空间 $\mathcal K$ 及线性映射 $j$，满足
$$
 \begin{aligned}
     e_{a,b}(y)&=\langle j(a)(y),j(b)(y)\rangle_{\mathcal K},\\
     j(\sigma_x a)(y)&=j(a)(y-x),\qquad
      \|j(a)\|_{L^2(\mathbb R^2;\mathcal K)}=\|H^{1/2}a\|_2 .
 \end{aligned}                                                       \tag{3}
$$
先对正时距光滑体窗词预测，在零点以 $e_{a,b}(0)$ 作半内积，取商完备化。$j(a)(y)$ 是 $\sigma_{-y}a$ 的等价类。平移的系数连续，得强可测版本。按能量范数延拓至 $\mathcal E$，因测试域在该图范数稠密。的确可先用一段热时间磨平，再用测试在普通二阶空间逼近磨平前的输入。卷积与映射 $j$ 可交换。

对非负光滑紧支 $h$，沿用 $D_{h,t}=\{z<-t h(x)\}$。在 $\mathcal E$ 上有
$$
       Q_h(a,a)=\int h(y)\|j(a)(y)\|^2d^2y
             =\lim_{t\downarrow0}
                    \frac{\|a\|^2-\|E[a\mid\mathcal M(D_{h,t})]\|^2}{2t}.
                                                                    \tag{4}
$$
在光滑测试域由[真图变分 (1)](first.md#真图的预测)及整面分隔，其余用 $D_{h,t}$ 包含平移 $t\|h\|_\infty$ 后的平下域，故各商由 $\|h\|_\infty\|H^{1/2}a\|_2^2$ 上盖。对有界 $a,b\in\mathcal E$，以条件独立重抽的一份差平方表示条件方差，得到
$$
      Q_h(ab,ab)^{1/2}
        \le \|a\|_\infty Q_h(b,b)^{1/2}
                          +\|b\|_\infty Q_h(a,a)^{1/2}.
$$
取平移平面时同一论证先给 $ab\in\mathcal E$。对常数的 $j$ 取零。

## 两个预测的乘积

有某个 $\kappa>0$ 使
$$
                \int (1+|y|)^{2+\kappa}\|j(B)(y)\|^2d^2y
                         \le C_{F,G}.                              \tag{5}
$$
先用[面积热估计的高频证明](area.md#移动中面)，将切向积分去掉，在单个 $Y=F\vartheta G$ 上使用，得 $B\in\mathcal E$；代价只需 $Y$ 和竖直平移导数的二阶范数。内部反号投影与热半群及各条件投影可交换，按 (4) 不增加相应能量。

为处理无界词，令 $M\ge1$。在每枚窗 $X$ 上用 $M b_N(X/M)$ 代替 $X$，其中 $b_N$ 为有限正弦和，$b_N(u)=u+O(u^{2N+1})$。可在频率 $1,\ldots,N$ 上解奇次 Taylor 系数的 Vandermonde 方程。所得 $F_M,G_M$ 一致有任意固定高矩，竖直平移导数亦然，误差为 $O_N(M^{-2N})$；上确界至多 $C_N M^m$，$m$ 为次数上界。以 $B_M$ 记相应投影乘积的中心化偶部。对差 $Y-Y_M$ 用上段单点估计，
$$
                  \|j(B-B_M)\|_2\le C_N M^{-2N}.
$$
各自 $f_M,g_M$ 满足[二次矩的幂尾 (3)](edge.md#结论)，常数独立于 $M$。说明这一点。先对固定 $M$ 用正弦 Taylor 多项式，线性磁窗次高斯，故在所有固定高矩中收敛。正时间余量给投影在能量范数中收敛。远环上的 (3) 只用[紧支速度的应力式](edge.md#结论)和[远环积分 (2)](distance.md#近面和远环)，其常数由支撑及 $F_M,G_M$ 的固定高矩决定。该积分证明将 $F-\vartheta F$ 作为固定近端，所用估计对任意高矩测试成立，完全不依赖多项式阶数。故先对 Taylor 多项式作远环上界，取极限即可。由 (4) 的乘积估计，以非负光滑权逼近外部指标，
$$
          \int_{|y|>L}\|j(B)(y)\|^2d^2y
             \le C_N\big(M^{2m}L^{-2-\beta'}+M^{-4N}\big),
$$
$\beta'>0$ 为固定的远环幂。取 $M=L^\epsilon$，先使 $2m\epsilon<\beta'/2$ 再取 $N$ 充分大，按二倍环求和得 (5)。

## 只在迹的一侧作旋转

令 $A_z=\int_z^\infty U_t\,dt$，$H A_z=U_z$。由[迹真空范数](../pairsector/dissipation.md#精确到有界误差的正量)，$\|U_t\|_2\le C t^{-3}d(t)/d_\Phi$；$\|H^{1/2} U_t\|_2$ 只多 $C t^{-1/2}$。这些积分在固定 $z$ 后均收敛。按热谱锥 $\|\partial_i a\|\le\|Ha\|$，其中 $\partial_i$ 表切向主动平移的导数。因此还有
$$
            D_{i,z}=\int_z^\infty t\,\partial_i U_t\,dt .
$$
对任意 $x$，
$$
 \boxed{\begin{aligned}
      x_i c_z(x)
           &=\langle D_{i,z},\sigma_x B\rangle\\
           &\quad-\int_{\mathbb R^2}
                    \langle j(A_z)(y),(y-x)_i j(B)(y-x)\rangle\,d^2y .
 \end{aligned}}                                                     \tag{6}
$$
证明要点在于只对 $U_t$ 使用标量的旋转速度。对于固定 $t$，取支在高度 $t$ 点附近半径 $t/4$ 球中的[标量迹代表](../pairsector/primitive.md#结论)。以同球内磁窗多项式按二阶逼近，并对球心处的全部刚性旋转取平均。标量真代表本身不变，因为是该球外真记录上的唯一代表。平均后的投影 $a_n$ 在 $\mathcal E$ 中逼近 $U_t$，且 $H a_n\to HU_t$，$\partial_i a_n\to\partial_i U_t$，因为有共同热间隙。这里对每份磁律可先除以自己的正 $d_\Phi$。

对每一平均测试，由[一次矩 (1)](mass.md#结论)有
$$
       \int y_i\langle j(a_n)(y),j(b)(y)\rangle\,d^2y
                                 =\langle t\,\partial_i a_n,b\rangle .
$$
绕原点旋转的速度在球心仅多切向平移 $t e_i$，其余绕球心的旋转被平均消掉。先对光滑体窗词预测 $b$ 用此式，再由 $y_i j(a_n)$ 的二阶可积性延拓至任意 $b\in\mathcal E$。固定 $n$ 时旋转平均可由有限和逼近，各被积测试在能量范数和二次加权范数一致有界，后者由[应力的远环界](edge.md#边界与尾部)给出。故可先在有界 $y$ 区间积分再去截断。取 $b=\sigma_x B$。由 (5)，此时 $y_i j(b)$ 平方可积，可令 $n\to\infty$，无须给 $y_i j(U_t)$ 一致估计。再从 $z$ 积到无穷，写 $y_i=x_i+(y-x)_i$，即为 (6)。

## 频率上的一次导数

对二阶归一切向测试 $a$，沿用 $a$ 作下标表示主动平移平均。由[面积的 (5)](area.md#高度权的迹配对)及谱锥，
$$
 \begin{aligned}
       \|j((A_z)_a)\|_2
              &=\|H^{-1/2}(U_z)_a\|_2\le C_{z_0,z_1},\\
       \|(D_{i,z})_a\|_2
              &\le C\int_z^\infty t^{-2}d(t)/d_\Phi\,dt
                \le C_{z_0,z_1}.
 \end{aligned}
$$
第二行用 $\|\partial_i(U_t)_a\|\le C t^{-1}\|(U_{t/2})_a\|$。由 (3) 及 Plancherel，第一行即 $\|\widehat{j(A_z)}\|_\infty\le C_{z_0,z_1}$。第二行和 $\|B_a\|_2\le C$ 给 $\langle D_{i,z},\sigma_x B\rangle$ 的 Fourier 变换为有界密度，按切向平移谱测度的 Cauchy 不等式即可。$c_z$ 同样有有界频谱密度。

由 (5) 及 Hölder，$y_i j(B)$ 属于 $L^q(\mathbb R^2;\mathcal K)$ 对某个 $1<q<2$。确实在无穷远只需 $\kappa q/(2-q)>2$。故 (6) 的第二项的 Fourier 变换为两个向量 Fourier 变换的逐点配对，在 $L^{q/(q-1)}$ 有界，使用 Hilbert 值 Hausdorff–Young。于是 $\widehat c_z$ 的一阶分布导数在任意单位盘有一致的 $L^{q/(q-1)}$ 界。二维 Morrey 不等式给 (1)。

## 相对极限

沿 $\Phi_n\to\Phi$，$f_n,g_n$ 在磁场收敛耦合中二阶强收敛。事实上以正侧紧支磁柱逼近极限的中面预测，在逼近误差平方中两项涉及预测的配对都可由反射改为原磁词配对。再用一致高矩插值得乘积的二阶强收敛。固定 $x,z$，把 $\sigma_x B$ 在极限律下用正侧光滑体窗多项式 $C$ 作二阶逼近，在 $\Phi_n$ 上使用同一 $C$ 即可。因 $\|U_z\|_2$ 有一致界，故只需 $\langle U_z,C\rangle$ 收敛。这是分离的 $\theta/d_\Phi$ 与反射到负侧的磁窗配对。由[相对估计 (3)、(5)–(7)](../pulse/response.md)可从点表传到重叠磁窗；此处高度已有固定正距，磁点各以[有界代表](../pairsector/germ.md#一枚奇读数投到磁腿)在各自最近距离的小固定倍数处分离，乘积由[最近邻图的可积核](../pulse/contact.md#磁点之间的全部碰撞)支配即可。

所以 $c_z$ 逐点收敛且一致有界，故 $\widehat c_z$ 在分布中收敛。由 (1) 亦在每个紧集上一致收敛。特别 $\widehat c_z(0)$ 收敛。以[面积热估计 (6)](area.md#高度权的迹配对)除以 $d_\Phi$，对 $z$ 有统一可积上盖，故高度一次权积分收敛。按[有限方片取零频](area.md#高度权的迹配对)即得 (2)。本论证传递的是先对切向平面积分的结果，并未对归一迹的空间绝对积分给一致尾界。
