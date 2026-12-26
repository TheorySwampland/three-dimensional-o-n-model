# 横向光面密度在远端的扭率上盖

**条件推导，待复核。** 用[两磁点间的真实迹](bridge.md)的条件，特别是四磁腿共形且 $B_{\rm mag}=0$。不限制真实应力与磁对间的活跃自旋数。取
$$
        \tau_*=\inf\{\lambda-j:\ j\ge2,\ w_{\lambda j}\ne0\}
$$
为真实螺旋度二配对的扭率下确界，记号如[有限自旋](finite.md)。由[两权的统一余量](period.md#两个统一余量)，$\tau_*>1$；非零的 $W_2$ 见[轴值 (2)](bridge.md#结论)。用[磁光面密度](profile.md)的 $\rho_0$，$q=2\Delta$。有
$$
 \boxed{\quad
    c |y|^{-3-q}\le \rho_0(y)\le C |y|^{-3-\tau_*}
                       \qquad(|y|\ge2).
 \quad}                                                            \tag{1}
$$
若 $\tau_*$ 未取到，上界是相应幂的小量。故必有一份活跃家族满足 $\lambda-j\le q$，并且
$$
                      \int (1+|y|)^\gamma\rho_0(y)\,dy<\infty
                                      \qquad(0<\gamma<2+\tau_*).
                                                                    \tag{2}
$$
特别有严格超过三阶的横向矩。这里的低扭率结论要求与真实应力的螺旋度二有非零物理配对，比只要求该家族在四磁腿中出现多一项要求。上盖和下盖还相差 $q-\tau_*$ 个幂。

## 正核的低频和矩

取[磁一次压缩 (2)](profile.md#正剖面及恢复)的 $M$，令 $\omega(ds)=\langle g_1,M(ds)g_1\rangle/\|g_1\|^2$，$g_1(r)=e^{-r^2}$。由伸缩，正实 $p$ 时 $g_p$ 的相应概率是 $\omega$ 乘 $p^{-1/2}$ 的推出，$\|g_p\|^2=p^{-d}\|g_1\|^2$，$d=\Delta-1/2$。故有正常数 $C_\Delta$ 使
$$
          \rho_0(y)=C_\Delta\int_0^\infty p^{1+d}e^{-2p}
                     \int e^{-2(\sqrt p y-s)^2}\,d\omega(s)\,dp .
                                                                    \tag{3}
$$
限于 $|y|^{-2}\le p\le 2|y|^{-2}$ 及一份正质量有界 $s$ 段即得下界。又因正性，$\gamma<2+q$ 时 (2) 等价于 $\int(1+|s|)^\gamma d\omega(s)<\infty$，只须令 $z=\sqrt p y$，$p$ 的零端指数为 $1/2+d-\gamma/2$。

## 复曲线上的全自旋公式

仅取 $y\ge2$。在[光线积分](abel.md#两条复曲线)中固定 $u=z=0$，此时 $\Gamma$ 就是 $v$ 的虚轴。置
$$
       A=\sqrt{1+y^2},\qquad
         a=A\cosh s,\quad c=iA\sinh s,\quad v=-i A^2\sinh(2s),
                              \qquad s\ge0.
$$
记 $D_y=y\partial_y$。仍有[有限自旋公式 (1)](finite.md#有界性排除高次多项式)在 $z=0$ 的版本，
$$
  \rho_0(y)=-\tfrac1{16}(D_y+1)(D_y+3)\!
       \int_0^\infty
           \sum_{\lambda,j}w_{\lambda j}L_\lambda''(a)
                                              P_j''(c)\,ds .        \tag{4}
$$
以下先给出求和界，再说明在无穷弧移到磁点时的统一性。

用
$$
       l=\operatorname{arcosh}a,\qquad
        m=\operatorname{arsinh}|c|,\qquad
                       l-m\gtrsim e^{-2s}.
$$
最后一步由 $a^2-(1+|c|^2)=A^2-1$，$\cosh l=a,\ \cosh m=\sqrt{1+|c|^2}$ 即得。另有 $e^l\asymp A e^s$。对 $m\ge1/2$，
$$
                 |P_j''(c)|\lesssim j^{3/2}e^{(j-2)m}.
$$
由[二阶角导数的生成函数](../pairsector/slope.md#三角形式)分成
$3(1-i e^m t)^{-5/2}(1+i e^{-m} t)^{-5/2}$，两系数卷积中取出主指数后另一端有几何衰减即可。对 $m<1/2$，同一式用 $j^4$ 代替 $j^{3/2}$，额外幂可由 $l-m$ 的固定正下界吸收。对[径向积分 (2)](axis.md#固定自旋)，因 $a\ge2$，
$$
                |L_\lambda''(a)|\lesssim
                        2^\lambda \lambda^2 e^{-(\lambda+1)l}.
$$

取 $E\le\lambda<E+1$ 的单位带，$D=1+E-j$，记 $r_{E j}$ 为[物理螺旋度 (3)](polar.md#结论)中该带的平方和开根。由该式和 $|N_{\lambda j}|\asymp E^3D$，对 $k=0,1,2$ 有
$$
 \begin{aligned}
 &\sum_{E\le\lambda<E+1}
    |w_{\lambda j} D_y^k(L_\lambda''(a)P_j''(c))|\\
 &\qquad\lesssim
   E^{\Delta-1}D^{\Delta-1} r_{Ej}
   (A e^s)^{-3-\tau_*}
       e^{-c_0(D+j e^{-2s})}.                                      \tag{5}
 \end{aligned}
$$
确实指数合成为 $e^{-(\lambda-j+3)l-(j-2)(l-m)}$。对数微分时，$s\le1$ 可由固定指数吸收 $j$ 及 $\lambda$ 的幂。在 $s\ge1$ 上，$A\partial_A l$ 和 $A\partial_A m$ 均为 $1+O(e^{-2s})$，二次导数均为 $O(e^{-2s})$。因此对主指数只多 $C(1+D+j e^{-2s})^2$。其余因子在角卷积中用次项频率的几何尾，在径向积分中对 $(1-e^{-2l}t)^{-1/2}$ 直接微分即可，$c_0>0$ 可统一减小。

对 (5) 用 Cauchy，因
$$
          \sum_{j\ge2} j^{2\Delta-2}e^{-2c_0 j e^{-2s}}
                                      \lesssim e^{2(q-1)s},
$$
得到全和至多 $C(A e^s)^{-3-\tau_*}e^{(q-1)s}$，故可按 $s$ 积分。这证明 (4) 右侧的上盖。若无权重恰在 $\tau_*$，每一项在乘 $A^{3+\tau_*}$ 后趋零，仍有同样的可和支配。

## 把移动后的积分限制到点

补充 (4) 中将[光面旋度积分 (6)](abel.md#两条复曲线)用于全和的理由。对每个固定 $y\ge2$，在 $u$ 及两个外点的小邻域中工作。真空两种次序在实间隙内相同，先对外点涂抹，仍按该页用 $p^2\sqrt{p\ell}$ 的真空上盖把积分移到虚轴。光线可保持固定。对微扰后的外点，先以保持该光面方向的相似变换及零向旋转将点对归一，于是用到的是实 $u=z$ 在零附近、实 $y$ 在原值附近以及 $v$ 在实部有界的竖直线上。实部可取在零附近。下列估计只需在这样的固定参数紧片上成立，常数可以依赖于原来的 $y$。

在复线上，$a,c$ 由
$$
           (a-c)^2=(1-z)(1+v)+y^2,\qquad
           (a+c)^2=(1+z)(1-v)+y^2
$$
取连续平方根。各有限子弧上
$\Re\operatorname{arcosh}a>|\Re\operatorname{arcosh}c|$，
在未扰动时由 $l>m$ 已知，微扰后仍成立。故径向和角多项式有绝对局部一致的解析延拓，与[七维方程](../pairsector/slope.md#满足的方程)使用的级数相同。对两尾，有 $|a|,|c|\asymp |v|^{1/2}$，$|a^2-c^2|\asymp |v|$，且
$$
             \Re\operatorname{arcosh}a-|\Re\operatorname{arcosh}c|
                                \gtrsim |v|^{-1}.
$$
可对上面两个平方根及逆双曲余弦在无穷远展开核对。两主系数的模相等，因为 $z$ 为实数，故零阶差为零。一阶差乘 $|v|$ 在中心表有严格正的极限，由 $l-m$ 的计算即知。展开余项在各参数上局部一致，一阶差连续，故两尾上共同成立，再和固定有限子弧合并。

写
$$
              W=\frac{\sum w_{\lambda j}L_\lambda''(a)P_j''(c)}
                                {a^2-c^2} .
$$
和 (5) 同样求和，此次将 $Ae^s$ 换为 $|v|^{1/2}$、$e^{-2s}$ 换为 $1/|v|$。故 $W$ 在两尾为 $O(|v|^{-b})$，其中 $b=(6+\tau_*-q)/2>5/2$。任意固定次 $y,v$ 偏导仍有此上盖，因为 $\partial_y\log a,\partial_y\log c,\partial_v\log a,\partial_v\log c$ 在两尾为 $O(|v|^{-1})$，高阶导数也至少有此衰减，所付 $j/|v|$ 由角指数吸收。一次 $u$ 偏导多付 $O(|v|)$，其余如前。因此 $P/R^4=-\frac14(-4\partial_u\partial_v+\partial_y^2+4y^{-1}\partial_y)W$ 及其固定次 $y$ 偏导可积，$tP/R^4$ 亦趋零，$t$ 是实时间的复化。应用[光线旋度 (4)](abel.md#沿零向量取旋度)时，先在有限弧上积分掉全 $v$ 导数，端项一致趋零，无须逐点绝对积分该导数。

由此可在外点缩窗时保留同一条曲线和上述解析式。再去掉 $W$ 的 $\partial_v$ 项和取两次 $y$ 微分，所余计算即[有限自旋的消角式](finite.md#有界性排除高次多项式)。这证明 (4)，结合前节得到 (1)–(2)。
