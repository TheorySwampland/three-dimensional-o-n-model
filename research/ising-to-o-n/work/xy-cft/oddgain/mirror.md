# 原格任意小盒的镜奇增益

**研究推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$，零场自由穷竭。本页给[可见磁场的镜奇混合](../smoothing/visible.md)中的单端增益一个原格版本，用在[双热隙插入](../stress/sandwich.md)。不要求全格距收敛 W、伸缩协变或精确临界指数。输入取小自由盒的六阶矩，输出取大自由盒的预测一阶矩。与 [Ising 的镜奇相对界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Mirror/Prediction.lean#L19)相比，这里没有要求任意外端都只付一阶矩。

## 结论

以格步为单位，记 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$\nu_r$ 为 $Q_{8r}$ 上的自由态，$E$ 为全格期望，$g_r=E[z_0\bar z_{r e_1}]$，$b_r^2=E[z_0^2\bar z_{r e_1}^2]$。用[两阶核 (1)](../aperture/kernel.md)的常数 $\alpha>0$，可减小到 $\alpha<1/8$。于是 $1\le r\le h$ 时
$$
  (h/r)^{1+\alpha}\lesssim g_r/g_h,\qquad
  (h/r)^\alpha g_r/g_h\lesssim b_r/b_h
                                 \lesssim(h/r)^{3/2-\alpha}.         \tag{1}
$$
沿用该文的原格输入，包括标准柱曲率 H。取两条内部正交轴。记 $\mathscr C_r$ 为 $Q_r$ 上对两条内部坐标反射分别偶、对空间 $M:x_1\mapsto -x_1$ 奇的实 Borel 函数。令 $\theta_h$ 反射 $x_2=h$，取
$$
 \begin{aligned}
 t_h(F)&=E[F\,\theta_h F]^{1/2},\\
 p_R(F)&=E[F\mid s_{\partial Q_R}],&
 m_R(F)&=E^{\rm free}_{Q_{4R}}|p_R(F)|.
 \end{aligned}
$$
$p_R$ 取同一内部 Gibbs 核。则 $R\ge 2r$ 时
$$
  \boxed{\qquad
     t_R(F)+m_R(F)
       \le C\,\frac rR\frac{b_R}{b_r}\|F\|_{L^6(\nu_r)}
                       \qquad(F\in\mathscr C_r).
    \qquad}                                                         \tag{2}
$$
此外对任意固定 $p>3$ 和
$$
                    2<\tau<\min\{2+2\alpha,\,3-3/p\},
$$
右端可换成 $C_{p,\tau}(r/R)^\tau\|F\|_{L^p(\nu_r)}$。以下先在有界函数上证明，不要求上确界一致。固定格盒后用截断即可延拓到所列空间。$m_R$ 的结论可交换坐标，亦适用于两次内部反射均偶、对空间中心反演奇的函数。事实上 $1-M_1M_2M_3$ 是 $(1-M_1)+M_1(1-M_2)+M_1M_2(1-M_3)$，其中 $M_i$ 是各坐标反射。特别包括内部 $O(2)$ 不变的中心反演奇读数。

## 用单镜取纪录

精确版取 $p=6$、$w(r,h)=(h/r)b_r/b_h$，另一版取上述 $p,\tau$ 及 $w(r,h)=(h/r)^\tau$。两者都有
$$
 \begin{gathered}
 w(r,h)w(h,k)=w(r,k),\qquad
 w(r,h)\lesssim (h/r)\,b_r/b_h,\\
 w(r,h)\lesssim(h/r)^\zeta,\qquad
                  \zeta<3-3/p .                                    \tag{3}
 \end{gathered}
$$
固定倍率变化只改常数，精确版可取 $\zeta=5/2-\alpha$。

反设单镜界失败。对 $T\ge 16$ 取
$$
  A(T)=\sup\{w(r,h)t_h(F):\ 2r\le h\le Tr,\quad
                     F\in\mathscr C_r,\quad\|F\|_{L^p(\nu_r)}\le1\}.
$$
上确界限有界函数。由[正向删边](../smoothing/box.md#定理)和反射 Cauchy，$t_h(F)\le\|F\|_{L^2}\le C$，故 $A(T)<\infty$。取 $A(T)\to\infty$ 的一列和半最优的 $(r,h,F)$。记 $a=t_h(F)$，则 $h/r\to\infty$，$w(r,h)a\to\infty$。也有 $r\to\infty$。若 $r$ 有界，由[固定格块的切向差](../mirror/fixed.md#法向和半空间)有 $a\lesssim_r h^{-1} b_h$，与 (1)、(3) 矛盾。

取任意 $s\ge r$、$h/3\le l\le h$ 且 $2s\le l$。由 $l/s\le T$，
$$
         t_l(Z)\le C w(r,s)\,a\,\|Z\|_{L^p(\nu_s)}
                         \qquad (Z\in\mathscr C_s).                  \tag{4}
$$
下文放大 $s$ 时，(4) 的常数与 $s/r$ 无关。

## 大值先作稀疏平移平均

令 $F_>=F\mathbf1_{\{|F|>B\}}$，$F_\le=F-F_>$，其中 $B\ge1$ 待选。对任意支在 $Q_r$ 的 $Z$ 和 $|u|_\infty\le h/8$ 有
$$
        t_h(Z-\tau_u Z)
          \lesssim (|u|_\infty/h)\,t_{\lfloor h/2\rfloor}(Z) .        \tag{5}
$$
这里 $h\ge 8r$，$\tau_u$ 为刚性平移。确实从半距平面起，反射向量的两份传递只差平移和转移步数。用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，外留至少 $h/4$ 的热隙后，切向乘子 $1-e^{i u_\parallel\cdot P}$ 及法向乘子 $1-e^{-|u_2|H_0}$ 各至多付 $C|u|_\infty/h$，$H_0$ 是一步正转移的负对数。两种法向都先留较短的热隙。亦见[真盒差分 (5)](../channel/spacing.md#位置差分与反射范数)。

固定大整数 $d$，在 $Q_{dr/2}$ 中取间距 $32r$、关于 $M$ 对称的格阵 $\mathcal I$，$N=\#\mathcal I\asymp d^3$。令
$$
                   Z=N^{-1}\sum_{u\in\mathcal I}\tau_u F_> .
$$
于是 $Z\in\mathscr C_{dr}$。由 (4)、(5)，$t_h(F_>-Z)\lesssim(dr/h)a$。另一方面
$$
                   \|Z\|_{L^p(\nu_{dr})}
                          \le C_p(N^{-1+1/p}+N^{1/p}/B).             \tag{6}
$$
每份平移变量的 $p$ 阶矩有常数上界。两份不同平移的联合律由[同时删盒 (2)](../smoothing/sum.md#两个比较)上盖为两份各自 $\nu_r$ 的乘积乘常数，因此
$$
     E_{\nu_{dr}}\big[|\tau_u F_>|^p\mathbf1_{\{\tau_v F_>\ne0\}}\big]
                           \le C B^{-p}\qquad(u\ne v).
$$
在至多一份非零时，和的 $p$ 次幂只付各项 $p$ 次幂之和。在至少两份非零时先付 $N^{p-1}$ 乘这个和，再对每一项指定另一非零项并求和。除以 $N^p$ 再开根即得 (6)。

所以
$$
     \limsup \frac{t_h(F_>)}a
                \lesssim d^\zeta\big(d^{-3+3/p}+d^{3/p}/B\big).
$$
先取 $d$ 充分大，再固定 $B$ 充分大，得到 $t_h(F_\le)\ge a/2$ 于充分晚的纪录上。这里用的是三维平移阵。若只沿镜面切向平移，(3) 所需的严格余量便不足。

## 有界部分只留固定阶磁窗

在 $\partial Q_{2r}$ 作条件期望 $V=p_{2r}(F_\le)$，它仍具所需对称性、模至多 $B$，并有 $t_h(V)=t_h(F_\le)$。这是对反射配对的两个互离内盒分别取内部预测。再取子列使以 $r$ 为格距倒数、场单位 $g_r^{-1/2}$ 的磁场收敛，取列可用[普通盒紧性](../aperture/cube.md)。对任意 $\eta>0$，沿再一子列可取固定有限个 $Q_{3r}$ 内归一磁窗的固定多项式 $P_r$，作所需对称投影后有
$$
                \limsup\|V-P_r\|_{L^p(\nu_{3r})}\le\eta .          \tag{7}
$$
每条磁腿的格系数以 $C_P r^{-3}g_r^{-1/2}$ 为界，次数和常数可依赖 $\eta,B$。

具体地，在[单盒强核 (2)](../aperture/cube.md#结论)取外部为 $Q_{2r}$ 以外并含边界，取本侧薄层直至 $Q_{3r}$。给定整个外部对 $F_\le$ 的预测仍是 $V$。因此在全格二阶下可任意精确地用一个固定磁分箱上的有界函数逼近 $V$，函数可随格距改变，模至多 $B$。由[自由盒反向一致可积性](../smoothing/box.md#定理)，两者的有界差在 $\nu_{3r}$ 下也可达到所需的任意小 $p$ 阶范数。分箱的各个系数可沿子列收敛，阈值避开全格极限原子，故可先把有限分箱函数换成连续有界函数，仍先在全格控制再换参考。最后对 $\nu_{3r}$ 下这几个窗取联合弱极限。由删边单调、同色 Wick 界和 (1)，每个归一窗有统一的平方指数矩。固定多项式的各阶矩随之收敛，多项式在极限的 $L^p$ 稠密，因指数测试可用 Taylor 展开逼近，指数的线性包由 Fourier 唯一性稠密。以此选多项式后拉回即可。最后的对称投影是有限群平均，保留误差和窗系数界。

取 $\eta$ 充分小，(4)、(7) 给出 $t_h(P_r)\ge a/4$。余下只需对上述任意固定阶及固定系数界证明 $t_h(P_r)=o(a)$。

## 两枚推开的小窗分别取中心化预测

写 $s=3r$。用[折叠支配 (3)](../mirror/window.md#折叠支配)，只须处理该处的
$$
        W_{ij}(l)=X_{-l}^{2i}Y_l^{2j},\qquad
        S_{ij}(l)=(1-M)(W_{ij}(l)+W_{ji}(l)).
$$
$X_l,Y_l$ 是以 $l e_1$ 为心、半径 $s$ 的两种实色均匀磁窗，用各自盒点积均值的平方根定标。$i,j$ 固定。此处 $S_{ij}(s)$ 在 $\mathscr C_{2s}$，由 (4) 和 Wick 界有 $t_h(S_{ij}(s))\lesssim_{i,j}a$。

取充分大固定二幂 $d$，$H_*=\theta_h S_{ij}(s)$。用[推开 (4)–(6)](../mirror/window.md#位移与代价)，将 $E[W_{ij}(s)H_*]$ 上盖为 $E[W_{ij}(ds)H_*]$ 加误差，再把终点的两个单色偶次幂分别中心化，仍只多出总误差
$$
       C_{i,j,d}\,(s/h)(b_h/b_s)\,t_h(S_{ij}(s))=o_d(a^2).          \tag{8}
$$
说明这里的二荷改进。每一步刚性平移按 (5) 付 $O(ds/h)$，而 $H_*$ 在共同内部转动 $\pi/2$ 下属于负一特征，故只需保留未中心化的窗乘积在此特征的投影。展开成有限个定荷词 $Z_k$，总荷 $k\equiv2\pmod 4$。这些词都支在 $Q_{8ds}$，全格二阶范数一致有界。给定半径 $l=\lfloor h/4\rfloor$ 的壳后，由[共同转角 (2)](../wire.md#两张角表的共同转角)的原格比较、[接线两阶](../aperture/kernel.md#两阶接线)及[谐波对数凹性](../report/wire.md#正交固定只计二荷)，
$$
   |p_l(Z_k)|\le \tau_{|k|}(8ds,l)\,p_l(|Z_k|)
           \lesssim_d (b_h/b_s)\,p_l(|Z_k|).
$$
由两只镜像盒先各自作内核预测及普通 Cauchy，$t_{\lfloor h/2\rfloor}(Z_k)\le\|p_l(Z_k)\|_2\lesssim_{i,j,d} b_h/b_s$，复词取反射共轭。因而[推开](../mirror/window.md#位移与代价)中的每份位移都可用这项上界。只剩一枚窗的项以 $M H_*=-H_*$ 改为刚性位移差。最后用 $w(r,h)a\to\infty$ 和 (3)。单色情形在这里即结束。

令 $X^\circ,Y^\circ$ 为两个中心化变量，均以全格均值中心化。各向以自身中心、半径 $l_0=ds/4$ 的壳作内部预测，记为 $X',Y'$。支撑仍在 $Q_{2ds}$ 内。对任意固定充分小的 $\delta>0$，
$$
       \|X'\|_{L^{2p}(\nu_{2ds})}+\|Y'\|_{L^{2p}(\nu_{2ds})}
                       \lesssim_{i,j,p,\delta} (b_{ds}/b_s)^{1-\delta}.
                                                                      \tag{9}
$$
在各自 $Q_{4l_0}$ 的自由参考中，对单色偶次幂截幅到 $M_0=(b_s/b_{ds})^\delta$ 再扣全格均值，按[反号偶的后验矩 (3)](../aperture/kernel.md#完整外部预测)得 $C_p M_0 b_{l_0}/b_s$。截幅余项用条件 Jensen、全格及自由参考的任意高固定矩即可。最后在 $\nu_{2ds}$ 内切出相应的 $Q_{4l_0}$，只读 $\partial Q_{l_0}$，密度上盖为固定倍且内核不变。这证明 (9)，其常数与 $d$ 无关。

两个小盒互离，故 $E[X^\circ Y^\circ H_*]=E[X'Y'H_*]$。对 $X'Y'$ 取 $M$ 奇投影，仍对两条内部坐标反射都偶。由反射 Cauchy、(4)、(9)，
$$
 \begin{aligned}
   |E[X'Y'H_*]|
      &\le t_h\big((1-M)(X'Y')/2\big)t_h(S_{ij}(s))\\
      &\lesssim_{i,j,p,\delta}
             a^2\,w(r,2ds)(b_{ds}/b_s)^{2-2\delta}
       \lesssim a^2\,d^{-2\alpha+(2+4\alpha)\delta}.
 \end{aligned}                                                       \tag{10}
$$
最后一步用 (1)、(3)。取 $\delta$ 使指数严格负。颜色交换后的项也有同一上界。由
$t_h(S_{ij}(s))^2=2E[(W_{ij}(s)+W_{ji}(s))H_*]$，先沿纪录取极限，再送 $d\to\infty$，得 $t_h(S_{ij}(s))=o(a)$。这与 (7) 后的下界和折叠支配矛盾。单镜界证毕。

## 从切向单镜回到闭壳

按[六条短方臂 (11)](../screen/crossbox.md#任意幂的传递)，只用已证的 $x_2$ 方向单镜。取传递次数 $b>\zeta$，在 $2r$ 起步，对 $R\ge4r$ 得到
$$
  m_R(F)\lesssim_b
     (2r/R)^b m_{2r}(F)
            +\max_{4r\le h\le R}(h/R)^b t_h(F).
$$
这时首项的自由参考恰为 $\nu_r$，故 $m_{2r}(F)\le\|F\|_{L^p(\nu_r)}$。由 (3) 的乘法和幂上界，右端至多为 $C w(r,R)^{-1}\|F\|_{L^p(\nu_r)}$。其余 $2r\le R<4r$ 时直接从 $Q_{4R}$ 切出 $Q_{8r}$，用条件 Jensen 和正向删边即可。
