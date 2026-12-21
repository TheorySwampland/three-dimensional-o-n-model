# 二荷极限质量谱中由两枚磁粒子强制的连续部分

**研究稿，待复核。** 取[荷比传递](transfer.md)中的三维临界自由 XY 及 W。格点量用下标 $\mathrm{lat}$，$g(r)=G_{\rm lat}(r e_1)$、$b(r)^2=K_{\rm lat}(r e_1)$。取二进半径 $R=2^j\to\infty$，对固定 $0<\lambda<1/2,\ D<\infty$ 使
$$
    w_i=2^{3i}b(2^i)^2,\qquad
    M_j=\max_{i\le j}2^{-\lambda(j-i)}\sqrt{w_i}\le D\sqrt{w_j}.
                                                                    \tag{1}
$$
把一荷 $z$ 和二荷 $z^2$ 分别除以 $\sqrt{g(R)},b(R)$，记分离极限场为 $Z,U$。用 $G(r),K(r)$ 表示归一化后的分离二点，$G(1)=K(1)=1$，距离改为欧氏长度。下文用的是**质量** $m$，不是质量平方，取核 $Y_m(r)=e^{-mr}/r$。

## 谱中必有的部分

在上述半径可再取子列使
$$
      G(r)=\int Y_m(r)d\mu(m),\qquad K(r)=\int Y_M(r)d\nu(M),
             \qquad \mu,\nu\ge0,\quad m,M\in[0,\infty).
$$
置 $J(|u|,|v|)=\langle U(0)\bar Z(u)\bar Z(v)\rangle$，使用[分别径向 (1)](../../embedding/association/harmonic-radial.md)的同号连续对角。存在非零实对称核 $B(m,n)$，有
$$
 \boxed{\begin{aligned}
   J(r,s)&=\iint B(m,n)Y_m(r)Y_n(s)\,d\mu(m)d\mu(n),\\
   d\nu(M)&\ \ge\
      \frac12\left[\iint_{m+n\le M}|B(m,n)|^2\,d\mu(m)d\mu(n)\right]dM .
 \end{aligned}}                                                     \tag{2}
$$
右边正是磁场的二粒子空间上投影的谱。$B$ 在每个指数阻尼后平方可积；对所有实有界紧支 $f$，
$$
          \int f\,d\mu=0
       \quad\Longrightarrow\quad
        \iint B(m,n)f(m)f(n)\,d\mu(m)d\mu(n)\le0 .                   \tag{3}
$$
没有假定二荷本身就是磁 Wick 平方，也无需其它整数荷的双侧幂正则性。

记 $m_*=\inf\operatorname{supp}\mu$。则 (2) 中的密度在每个 $M>2m_*$ 都严格正且不减。若磁谱只有一个质量 $m_*$，则 $J(r,s)=c G(r)G(s)$，$0<c\le\sqrt2$，且 $K-\tfrac12 c^2 G^2$ 仍有非负的质量谱。

若再假设普通磁二点没有纯接触子列，则在这些极限上 $m_*=0$，更有
$$
 \boxed{\qquad
     d\nu(M)\ge c\,\mu([0,M])^2 dM,\qquad
      \nu([0,M])\asymp M\,\mu([0,M])^2\quad (M>0).
       \qquad}                                                       \tag{4}
$$
所以单靠普通二点容许质量之间有空隙时，二荷谱却不能在任何正区间有空隙。下面最后一节还给出一组在 W 下总能取得的 (1) 半径。

## 只用一荷和二荷取得分离核

由[合格壳比较 (3)](../../embedding/association/residence-power.md)，在任意固定正倍率范围内两荷的轴值分别可比，$g(R)\asymp X_R/R^3$。用[分离解析图 (7)](../../embedding/association/harmonic-array.md#解析图)的 $M=2$，可同时取一荷、二荷的任意固定次数分离读数极限。磁端的四点为 Wick。事实上在分离紧集有连续收敛，逐项非负的 Wick 亏损积分由 W 趋零。这里不把二荷场在碰撞处作为随机分布处理。

对分离词的反射空间，只用这两类标签照[反射空间与谱 (2)–(3)](../../embedding/association/harmonic-limit.md#反射空间与谱)作出半群及横动量。其证明只需固定分离构形在实平移中的反射范数与分离极限，两个单点的能谱缓增来自
$$
      G(r)\le C r^{-3/2-\lambda},\qquad
      K(r)\le C r^{-3-2\lambda}\qquad(0<r\le1)
$$
及固定深度谱公式。第一项也由[磁化率窗口 (2)](../../embedding/association/linkage.md)给出。两幂均小于四，故[二点旋转](../../embedding/association/harmonic-angle.md#二点)的证明适用。两种二点都径向且在无穷远趋零，后者用[轴向下降 (6)](../../continuity/prediction.md#逐点的尺度比较)。

为明确谱规范，径向的正深度二点 $C(t,x)$ 有表示 $\int e^{-tE+{\rm i}p\cdot x}\,d\sigma(E,p)$，$x,p\in\mathbb R^2$。对 $t\partial_{x_i}-x_i\partial_t$ 求导，得到 $\sigma$ 对 $E\partial_{p_i}+p_i\partial_E$ 的分布不变性。确实后者作用于指数乘 $-{\rm i}$，恰为前者的结果。变换的唯一性由在 $t>0$ 作全纯延拓、固定一个正实部再用 Fourier 唯一性得到，带一次多项式和导数的测度也一样。沿实推进流积分得有限变换不变性。支撑在 $E\ge0$，故在 $E\ge |p|_2$，否则有限旋转及推进可使能量为负。原点原子由衰减排除。

于是按 $m=\sqrt{E^2-|p|_2^2}$ 分解时，每个轨道的测度取
$$
           d\sigma_m(p)=\frac{d^2p}{2\pi E_m(p)},\qquad
                 E_m(p)=\sqrt{m^2+|p|_2^2}.
$$
可直接在 $E>0$ 改用 $m^2,p$ 作局部变量，推进生成元为 $E\partial_{p_i}$。故 $E\,d\sigma$ 沿 $p$ 为常数倍 Lebesgue 测度，比例为 $m^2$ 上的正测度。具体对任意 $m^2$ 上光滑紧支测试积分，两方向分布导数均为零，再用乘积测试确定测度。先在 $p\ne0$ 作此论证，该区域连通。正质量时可延至 $p=0$，零质量轨道只剩已排除的原点。把比例吸收到 $d\mu(m)$ 或 $d\nu(m)$ 中。轴上极坐标积分 $\int e^{-tE_m}d\sigma_m=e^{-tm}/t$，空间转动则给 $Y_m$。这说明了正谱表示，也给出单粒子点向量
$$
                 j(t,x)(m,p)=e^{-t E_m(p)+{\rm i}p\cdot x}
                              \quad\text{于 }L^2(d\mu\,d\sigma_m).
$$

这里补充三点同时旋转的短证明，避免为选取 (1) 之外的正规指标而丢失子列。由[两磁腿的反射表示 (4)–(5)](../../embedding/association/harmonic-radial.md#同号磁端的反射向量与碰撞)，对 $\min(u_0,v_0)>\delta>0$，
$$
       H(u,v)=\langle U(0)\bar Z(u)\bar Z(v)\rangle
          =\sqrt2\langle V_\delta,\,
                   j(u-\delta e_0)\odot j(v-\delta e_0)\rangle ,
                   \qquad \|V_\delta\|^2\le K(2\delta).               \tag{5}
$$
这里 $\odot$ 用正交对称化，$V_\delta$ 是负二荷正时间点向量在同号二磁腿空间的投影。该空间为上述单粒子空间的对称平方，因同号四点只有跨面配对，点向量稠密性由变换唯一性得到。

先取 $u,v$ 都靠近转角平面中同一条射线且长度不同的开集。对共同旋转的任意实角可选该平面内一个有向坐标为时间，使附近角度的两根时间坐标均至少 $h>0$。复角 $\alpha+{\rm i}b$ 时，若实角的时间坐标为 $t\ge h$，则新的时间实部为 $t\cosh b$，横向虚移长度为 $t|\sinh b|$。取 $\delta=(h/4)e^{-|b|}$，两根 $j$ 都能全纯延拓至此，范数平方为
$$
       G\left(2\sqrt{(t\cosh b-\delta)^2-t^2\sinh^2 b}\right)\le C_h .
$$
这由质量壳上推进不变性或直接积分得到。对固定高度先取同一 $\delta$ 延拓整段，不同高度和时间轴由实角上的一致性粘合。因此共同旋转的读数是整函数，模至多 $C e^{(3/2+\lambda)|b|}$。立方对称给周期 $\pi/2$，移 Fourier 积分线消掉全部非常数模。用分离核的实解析性把结论从上述开集延至一切分离构形。三个坐标平面给出全部共同旋转。

由此[条件负定性、复夹角及不同半径](../../embedding/association/harmonic-radial.md)的原论证全部适用。条件负定性在同号连续对角上由球面近点复制得到。对夹角的作用只需 (5) 和 $3/2+\lambda<2$。得到 $H(u,v)=J(|u|,|v|)$ 和关于 $G$ 的条件负定性。每处 $J>0$ 用[有限桥三点 (1)](../../embedding/association/harmonic-bridge.md)。

## 投影在两个质量上的系数

对 (5) 用单粒子表示，取内积第二槽线性。记
$$
       B_\delta(m,p;n,q)=\sqrt2\,\overline{V_\delta(m,p;n,q)}
                       \, e^{\delta(E_m(p)+E_n(q))}.
$$
其乘两份单粒子测度后的 Fourier–Laplace 变换在两个深度都大于 $\delta$ 时就是 $H$。变换唯一性说明各 $\delta$ 给出同一个可测核，可先取可数列 $\delta\downarrow0$。此核在任意正深度指数阻尼下平方可积。

对 $H$ 的两根普通腿分别作上述转角求导。得到核乘积测度对每根腿都独立推进不变。这里直接在两个时间实部正时用全纯唯一性和指数阻尼即可，不需核同号。因基础测度本身不变，改到 $m^2,p,n^2,q$ 后，系数的 $p,q$ 分布导数各为零。可在 $p,q\ne0$ 的紧集上，用乘积测试和可数稠密性，对几乎每对质量同时取得这些恒等式。故核只依赖 $m,n$，写作 $B(m,n)$。由 $H$ 的对称性及实值性，$B$ 对称且实。积分两个横动量即得 (2) 的首式。

将 $V_\delta$ 与其向前平移及横移后的向量内积，得到投影的二点
$$
             K_{\rm mag}(r)=\frac12\iint |B(m,n)|^2
                                    Y_m(r)Y_n(r)\,d\mu(m)d\mu(n).
$$
确实 $2\delta=r$ 的轴值就是 (5) 中投影的平方范数，非零横移时是两个粒子的平移矩阵元，分别积分即可。因为同号二磁腿空间在时间半群和横向群下不变，且半群自伴，正交余项仍有正联合谱。其径向核是 $K-K_{\rm mag}$，于是也有非负质量谱。最后用恒等式
$$
                  Y_m(r)Y_n(r)=\int_{m+n}^{\infty}Y_M(r)\,dM
$$
得到 (2) 的密度下界。特别 $J(r,r)^2\le 2G(r)^2 K(r)$。

条件负定性先给出 (3) 对 $f(m)$ 为 $e^{-rm}$ 的有限线性组合成立。取 $\delta>0$，用有限测度 $e^{-2\delta m}d\mu$，在其二阶空间中以 $e^{-sm}$ 的有限线性组合逼近 $f(m)e^{2\delta m}$，$s\ge0$；稠密性也由 Laplace 唯一性得到。减去常数使积分为零，再乘 $e^{-2\delta m}$ 还原为对 $d\mu$ 积分为零的表。二次型收敛由阻尼后的 $B$ 平方可积保证，得到 (3)。

## 投影读到最低质量附近

这里需要[荷比传递](transfer.md)的窗口步骤在反射以前的版本。对任意固定 $r,s\ge1$ 有
$$
                        J(r,s)\ge c\,G(r)G(s),                       \tag{6}
$$
常数与两半径无关。说明理由。取格点 $y=\lfloor rR\rfloor e_1,\ v=-\lfloor sR\rfloor e_1$，及 $R/16\le |u|_\infty\le R/8$ 的小壳。记 $a=g(R), b=b(R)$。在此壳中任意两点 $u,w$ 相距至少 $R/16$ 时，$H_{\rm lat}(u,w)\gtrsim ab$，由有限桥三点。取两个相隔的小盒，使用[同号三角式 (3)](../../large-charge/collisionlimit.md)，可得壳内 $\gtrsim R^3$ 个好点有
$$
              D^y_{0u}=H_{\rm lat}(y,u)/g(|y|)\gtrsim b ,
$$
其中 $D^y$ 为该传递证明的背景核，$|y|=|y|_\infty$。确实两盒所组成的每对中至少一个点达到下界。

对任意固定 $r,s$，由分离四点在紧集上的 Wick 收敛，有 $D^y_{uv}\gtrsim g(|v|)$，常数与 $r,s$ 无关，格距门槛可依赖它们。这里保留配对 $G_{\rm lat}(y)G_{\rm lat}(v-u)$，再用[轴值固定长度位移 (3)](transfer.md#近处的两腿)及位置比较。对好点集的列和也有 $\sum_u D^y_{uw}\lesssim X_R$，因 $G_{\rm lat}(y-u)\lesssim g(|y|)$，可在 $R/2$ 以上用同一对数凸性。于是[背景窗口二访 (3)](../../switch/window.md)如[传递末段](transfer.md#外盒的宽度取内半径)给
$$
                  H_{\rm lat}(y,v)\ge c\,\frac ba\,g(|y|)g(|v|).
$$
除以 $ab$ 后取极限得到 (6)。

设 (2) 的密度在某个 $M>2m_*$ 为零，则 $B=0$ 在 $m+n\le M$ 几乎处处。由指数阻尼可积，$t^2 J(t,t)\le C e^{-M(t-1)}$（$t\ge1$）。但 $t G(t)\ge c_\eta e^{-(m_*+\eta)t}$，取 $2(m_*+\eta)<M$ 即与 (6) 矛盾。单质量情形由 (2) 直接计算，$c\le\sqrt2$ 用 $G(1)=K(1)=1$。

## 无纯接触时的全尺度比较

在此分支由[荷比传递 (7)–(8)](transfer.md)有 $K(t)\asymp G(t)^2$ 对全部 $t>0$ 一致成立。且 $G(t/2)\lesssim G(t)$，$m_*=0$，因为普通二点轴值在每个尺度与盒平均可比，固定倍率有双边比较。亦有 (6) 在 $r=s=t$ 对所有 $t>0$ 成立。事实上由该文的两条等价条件，存在 $0<\rho<3$ 使 $b(l)/b(L)\lesssim (L/l)^\rho$ 对全部 $l\le L$。取 $\max(0,\rho-3/2)<\lambda'<3/2$，每个二进半径都满足[有限桥三点 (1)](../../embedding/association/harmonic-bridge.md)的合格条件，允许使用 $\lambda'$。在 $tR$ 附近的二进尺度选三边均同阶的三点，得 $J(t,t)\gtrsim G(t)\sqrt{K(t)}$，常数不依赖 $t$。

记 $A(t)=tG(t)$，则 $A(t/2)\lesssim A(t)$。由 (2) 和 Cauchy–Schwarz，
$$
 \begin{aligned}
 \iint_{m+n>L/t} |B(m,n)| e^{-t(m+n)}\,d\mu(m)d\mu(n)
      &\le e^{-L/2}
        \big(2(t/2)^2K(t/2)\big)^{1/2} A(t/2)\\
      &\le C e^{-L/2} A(t)^2 .
 \end{aligned}
$$
全积分去掉绝对值至少是 $c A(t)^2$。固定充分大 $L$，在 $m+n\le L/t$ 上再用 Cauchy–Schwarz，得
$$
                   \iint_{m+n\le L/t}|B|^2\,d\mu d\mu
                                            \gtrsim A(t)^2 .
$$
取 $t=L/M$，有 $A(t)\ge e^{-L}\mu([0,M])$，故得到 (4) 的第一项。又 $A(1/M)\asymp\mu([0,M])$。确实可用 $A(L'/M)$ 的尾 $\le e^{-L'/2}A(L'/(2M))$，按倍增吸收，再用固定倍率比较。于是
$$
         \nu([0,M])\le (e/M)K(1/M)\lesssim M\,\mu([0,M])^2 .
$$
反向对密度在 $[M/2,M]$ 积分，使用同一倍增，即得 (4)。

## 总能选取的二荷半径

在 W 下，[荷二增长判据](../../large-charge/chargecriterion.md)及[单臂驻留 (1)](../../xy-threshold/dormant/residence.md)给 $\limsup_i i^{-1}\log_2 w_i=0$。任选 $\eta\downarrow0$，对每个 $\eta$ 取足够大的 $l$ 使 $w_l\ge2^{-\eta l/2}$，再在全部非负整数 $j$ 上最大化 $w_j2^{-\eta|j-l|}$。最大值可取到，且可使最大点趋于无穷，因任意固定有限集上的值均比所选 $l$ 处小。于是
$$
             w_i\le 2^{\eta |i-j|} w_j\qquad(i\ge0).
$$
故 $R=2^j$ 满足 (1)，且极限有
$$
          K(t)\lesssim t^{-3},\qquad G(t)\lesssim t^{-3/2}
                            \quad(0<t<\infty).                       \tag{7}
$$
前者在二进点直接得到，插值用轴向单调。后者在 $t\ge1$ 用 (6) 与 $J^2\le2G^2K$。在 $t\le1$，令 $D_i=2^{-3i/2}X_{2^i}$，$\alpha_j$ 取[一访比较 (1)](../../embedding/association/linkage.md)的记号。该比较给 $D_i\alpha_j\lesssim M_i D_j$，其中 $\alpha_j\asymp\sqrt{w_j}$，$M_i\le 2^{\eta(j-i)/2}\sqrt{w_j}$，故 $g(2^i)/g(R)\lesssim (R/2^i)^{3/2+\eta/2}$。固定二进倍率取极限再用轴向单调即证。

因此可在没有排除纯接触支以前，同时取得两种分离谱、(2) 的连续成分和 (7) 的双向上界。此处若 $m_*>0$，仍允许磁场是单一正质量，二荷谱从二倍质量起有上述连续密度。若 $m_*=0$，(7) 排除无质量原子。尚未排除这些必要条件同时成立。
