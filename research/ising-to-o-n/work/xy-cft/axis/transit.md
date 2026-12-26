# 中间正场下硬端贯穿的实际总时间

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$。假设[非零磁场全格距极限](../normalization.md)及[标准柱曲率](../../os/vector/twist.md)一致有界。记
$$
    a_s^2=g_s=\langle z_0\bar z_{s e_1}\rangle,\qquad
    b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle,\quad
    \Gamma_s=s^3 b_s,\quad d_s=b_s/g_s,\quad h_s=(s^3 a_s)^{-1},
$$
取全格零场复二点。用[厚环贯穿](../smoothing/tip.md)的有限大自由图和场端
$$
    u,v\ge0,\quad \operatorname{supp}u\subset Q_R,\quad
    \operatorname{supp}v\subset Q_{8R-1}^c,\qquad
    w=h_s\mathbf1_{Q_{6R}\setminus Q_{2R}},\quad H=u+v+w .
$$
$Q_r$ 是最大范数半径 $r$ 的格盒，$1\le s\le R$。场沿 $X$，横色 $Y$ 核记为 $K_H$。从 $u$ 到 $v$ 的实色路径测度 $\mu=\mu_{uv,H}$ 质量为 $u^{\mathsf T}K_Hv$。以 $D_A=\sum_{i\in A}T_i$ 表一条路径在 $A=Q_{5R}\setminus Q_{3R}$ 的绝对时间。中间加场环以外允许任意削弱普通边。则
$$
 \boxed{\qquad
      R\,u^{\mathsf T}K_Hv
       \ \lesssim\ \int D_A\,d\mu
       \ \lesssim\ \Gamma_s\,\frac{a_R}{a_s}.
       \qquad}                                                     \tag{1}
$$

由[一荷、二荷指数范围](../endpoint/coincidence.md)，$a_s,b_s$ 分别正规变化，指数为 $-\Delta,-D_2$。因此
$$
       0\le\theta<\frac{1+\Delta}{3-D_2+\Delta},
       \qquad 1\le s\le R^\theta
          \quad\Longrightarrow\quad u^{\mathsf T}K_Hv\le C R^{-\eta}
                                                                    \tag{2}
$$
对某 $\eta>0$ 成立。常数不依赖两端场强，因而可取硬钉扎。要得到[中间正场检验](../wall.md)还须在 $R/s$ 充分大但固定时压低贯穿量。

## 把两端放回自由角

增加两枚单位圆自旋 $x,y$，分别以耦合 $u_i,v_i$ 连到原各点，只留纵场 $w$。这张图的量加帽。对原顶点绝对时间向量的每个非负逐项递增函数 $F$ 有
$$
          \int F\,d\mu\ \lesssim\ \int F\,d\widehat\mu_{xy,w}.
                                                                    \tag{3}
$$
右边总质量为 $\widehat K_w(x,y)$。允许新端点在路中多次出现，也允许度数和接线强度任意大。

先在原图抽完标出的横色路，保留所有时间。余图只剩 $X$ 场路，它们的端点带 $u,v,w$ 三种标签。在此余图中以一致正概率，**每条场路的两端同标签**。事实上令 $T(a,b)=a^{\mathsf T}K_{a+b} b$，使 $w$ 与 $u+v$ 正交时配分只留下这两组间没有连接的项，占原配分至少 $4^{-T(w,u+v)}$，见[相对角压强](../../lee/phase/angle.md)及[实路展开](../smoothing/orthogonal.md)。
在正交图先抽完所有 $w$ 路，余图中再付 $4^{-T(u,v)}$ 即可。两个指数都用所在余图计算，由[相位单调性](../../lee/phase/rayleigh.md)及固定间隙的柱曲率界一致有界。这里 $T(w,u+v)$ 可先拆开第二端并各自撤去另一片场。

现在在加帽图先给定 $x,y$ 的角 $\alpha,\beta$，只在原图顶点配对。同一条场路的颜色求和给两端单位方向的内积，纯标签路便给一。若有 $n_{uv},n_{uw},n_{vw}$ 条相应的混合路，角因子为
$$
      \cos(\alpha-\beta)^{n_{uv}}\cos(\alpha)^{n_{uw}}
          \cos(\beta)^{n_{vw}} .
$$
真空配分故至多为原同向场配分。插入 $Y_xY_y$ 时再乘 $\sin\alpha\sin\beta$，按实色展开逐项积分均非负。只留 $n_{uv}=1,n_{uw}=n_{vw}=0$，角积分恰为 $1/4$。唯一的 $uv$ 段此时必为横色，标出它消去两端对应的场腿阶乘，与原横色路后只留纯标签路的权完全相同，另乘该 $1/4$。

最后在 $x,y$ 完成实色配对。从 $Y_x$ 到 $Y_y$ 的路必走过唯一的 $uv$ 段，其它接在 $x,y$ 上的路都是从同一端出去又回来的段。[每点的 Dirichlet 份额](../arm/attach.md)可在原顶点配对确定后就赋给各对，与新端点配对无关。因此新路在原顶点的全部绝对时间逐项不少于该段时间。连同上述真空配分方向即得 (3)。

## 完整小窗的一枚时间标记

在 $A$ 上用边长 $l=\lfloor c s\rfloor$ 的体格块 $B$ 作有界重叠覆盖。先取 $s$ 充分大，$c>0$ 是稍后固定的小常数。每座 $B$ 的 $Ll$ 扩大邻域 $B^+$ 仍在加场环内，$L$ 满足[任意弱端的相对步数矩](../arm/weak.md)所需条件。先抽完加帽图的全部 $w$ 路，余图平方振幅记为 $q$。用[未碰过的窗口 (1)–(3)](../pole/unmarked.md)，有
$$
  \int D_B\,d\widehat\mu_{xy,w}
       \le 2\mathbb E\left[
          \mathbf1_{\{w\text{ 路全避 } B^+\}}
                          \int D_B\,d\widehat\mu^q_{xy,0}\right].
                                                                    \tag{4}
$$
加帽后的两组额外边都远在局部盒外。为说明 (4) 仍成立，在任意进一步削弱下，距 $B$ 至多 $\rho s$ 的近场腿数期望至多 $C\rho^3$，因其局部磁化至多 $C a_s$，可把距 $B$ 为 $s/2$ 的边界全钉正向来上界。两端皆远的场路触及 $B^+$ 的期望至多 $C(Lc/\rho)^\sigma$，$\sigma>1$。确实撤近场后用[缩点触及及小目标](../smoothing/linking.md#小目标和回避)，把距 $B$ 为 $\rho s$ 处和更远处连同新增角全接成远端，再填满中间格边。先取 $\rho$ 小，再取 $c$ 小，总和不超过 $1/2$，这正是在抽取横色路之后也可用的界。

固定 (4) 内的一张余图，暂省帽和 $q$。以 $G$ 表实际零场复二点，$C$ 为实际复荷矩，$H_{xy}(i)=C(2i-x-y)$，各读数含当前振幅。对 $i,z\in B$，
$$
          G(i,z)\gtrsim g_s,\qquad
          G(i,x)+G(i,y)\lesssim a_R .
$$
第一项只留完整扩大盒，见[真实外端](../arm/transfer.md#真实外端)。第二项在以 $i$ 为心半径 $R/4$ 的边界上条件化，用[全正边界 (1)](../crown.md)及增边上界，盒内也允许削弱。用[同号三角 (3)](../endpoint/load.md#单条桥的定量代价)得
$$
           g_s H_{xy}(i)
               \lesssim a_R\{H_{xz}(i)+H_{yz}(i)\}.
$$
令 $f$ 为 $B$ 上均匀概率，对 $z$ 按 $f$ 平均。此时
$$
           \sum_{i\in B} H_{xf}(i)\lesssim\Gamma_s G(x,f).
                                                                    \tag{5}
$$
这是[弱端相对矩 (1)、(3)](../arm/weak.md)，也可把 $x$ 换成 $y$。在该证明中，含特殊端的实际二点或三点一直保留。对不含特殊端的局部上界，用各分离标签为心的互不相邻小盒条件化，每枚普通腿或二荷分别由[任意边界比较](../crown.md)付 $C a_r$ 或 $C b_r$，$r$ 是该步的分格边长。故自由角 $x,y$ 的外边即使很强也不影响上界。辅助短偶极的下界及割步移腿都只用完整邻域，余下交换和时间恒等式允许任意有限铁磁图。

于是由[同点切口](../arm/pairing.md)，
$$
 \int D_B\,d\mu_{xy,0}
       =\tfrac14\sum_{i\in B} H_{xy}(i)
       \lesssim d_s a_R\sum_{i\in B}\{G(i,x)+G(i,y)\}.              \tag{6}
$$

## 一次 Ward 求和

恢复帽和 $q$，将 (6) 代入 (4)，右边可丢掉回避要求。
按[抽路次序交换](../pole/unmarked.md)，
$\mathbb E\widehat G^q(i,x)=2\widehat K_w(i,x)$。逐块相加，用
$\widehat K_w w=\widehat m_w$ 及 $\widehat m_w(x),\widehat m_w(y)\le1$，得
$$
     \int D_A\,d\widehat\mu_{xy,w}
               \lesssim d_s a_R/h_s =\Gamma_s a_R/a_s .
$$
若 $s$ 有界，直接对 $i\in A$ 用未筛选的余图。写 $p_i=\sqrt{q_i}$，则 $G(i,x),G(i,y)\lesssim p_i a_R$ 仍成立，复 Wick 给 $H_{xy}(i)\lesssim G(i,x)G(i,y)$，可逐点用 (6)。这与 (3) 给出 (1) 右边。

在原图每条路均访问 $A$ 中至少 $R$ 个不同顶点。给定步列和其它点时间，在一个访问了 $k\ge1$ 次的中段点上，总时间的密度与 $k t^{k-1}\,dt$ 相差有界倍数。由[时间单纯形](../../os/vector/suffix.md#时间密度)，偏置只来自剩余配分；改变该点振幅，指数的变化至多 $6\beta_\chi+h_s$。因而该点条件平均时间至少为正常数，证得 (1) 左边。
