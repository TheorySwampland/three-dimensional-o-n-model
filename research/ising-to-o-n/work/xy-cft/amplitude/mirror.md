# 横向镜像把场路筛选分成直连和全接场

**研究推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁极限](../normalization.md)。非负第一轴场 $h$ 只依赖第三坐标，在全格按平移不变层取值。$x$ 为某一层上的点，$m=\langle X_x\rangle_h$，$U=\langle z_x^2\rangle_h$，$z_x=X_x+\mathrm iY_x$。取 $m$ 充分小和 $S=s(m)$，于是
$$
      m\asymp a_S,\qquad U\asymp b_S,\qquad
      a_r^2=g_r,\qquad d_r=b_r/g_r
$$
由[原半径二荷](../arm/calibrate.md#一张平移不变层)。$g_r$ 为撤场全格复二点轴值，$b_r^2$ 为二荷轴值。先取有限对称耗尽，所用的一致估计可过层内硬场极限。

## 一枚普通根

从 $x$ 取一枚正复腿。它只能接场，路径律为实色横向 $\mu_{xh,h}$，总质量 $m$。对 $1\le l\le S/16$，读至首次达到距 $x$ 为 $l$ 的到达步，早遇场腿则不计。$F$ 为 $[0,1]$ 值前缀测试。取垂直第一坐标的整格镜面，将 $x$ 映至同层的 $y$，$D=|x-y|_\infty$，$8l\le D\le S$。记 $\bar F$ 为镜像端反读的同一测试。则
$$
 \boxed{\quad
      \mu_{xh,h}(F)^2
          \le \int F\bar F\,d\mu^0_{xy}
                          +C m^2 d_S/d_D .
 \quad}                                                             \tag{1}
$$
右端首项用撤场单份**复单位**普通桥，总质量为 $G_\infty(x,y)$。若仅取在触及边界以前的步列和时间，测试在带场与撤场时沿用同一规则。

如[双重根反射](twin.md#反射一次将平均终点变为指定重根)，用带场前缀传递权及余图额外配分比将 $F$ 写成支在 $x+Q_{l+1}$ 内的自旋函数 $\Psi_F$，保留出口一枚正复腿。场、边及标签都取实际余振幅，场作用的增量也只在这座小盒之内。故
$$
      \mu_{xh,h}(F)^2=|\langle\Psi_F\rangle_h|^2
                     \le \langle\Psi_F\,\overline{\vartheta\Psi_F}\rangle_h .
$$
用的是平行于外场分层轴的空间镜面，反射不改变场。右端的两枚普通标签若互配，还原后直接是一条从 $x$ 到 $y$ 的实际路，首段测试位于两个互不相邻的盒内。逐步列撤场只会增重。若两枚都去接场，将 $y$ 处负腿改正不改变这部分的质量，放开筛选后得到 $\langle z_x z_y\rangle_h\lesssim m^2 d_S/d_D$，见[额外净荷 (2)](../pressure/net.md#同一尺度的输入)。由此得 (1)。

例如，$|w-x|_\infty=r\le l/4$，$1\le b\le r/2$。取在本次出盒之前到过 $w+Q_b$ 的事件。用[任意端距比命中](../pressure/touch.md#保留系数一的二点接力)，有
$$
       \frac{\mu_{xh,h}(F)}m
           \lesssim (S/D)^{q/2}(b/r)^{\gamma/2}
                               +(D/S)^{\alpha/2},
$$
其中 $q>2\Delta$，$0<\alpha<D_2-2\Delta$，
$\gamma=2\alpha/(q-1+2\alpha)$。取 $D$ 接近 $S(b/r)^{\gamma/(q+\alpha)}$ 且不小于 $8l$，直至 $8l$ 与 $S$ 同阶时改用总质量，可得
$$
        \frac{\mu_{xh,h}(F)}m
           \lesssim (b/r)^{\alpha\gamma/(2q+2\alpha)}
                                      +(l/S)^{\alpha/2}.             \tag{2}
$$
这项估计只限首次出 $l$ 盒以前。

## 两枚同号根

从 $x$ 出发两枚正复腿，不预读它们的场端。用 $M(F)$ 表同一尺度 $l$ 下两臂首段带测试的质量，所以 $M(1)\le U$。若邻域内无外场，取无筛选时等号成立。仍取同一镜像 $y$，有
$$
 \boxed{\quad
       M(F)^2 \le M^0_{xx;yy}(F,\bar F)
                   +B_1(F,\bar F)+C U^2 d_S/d_D .
 \quad}                                                             \tag{3}
$$
首项为撤场真二荷表 $2x-2y$ 在两侧取同一首段测试的质量。中项为场图的 $2x-2y$ 配对中，**恰有一条** $x$ 到 $y$ 的直接路、另两腿各自配至场端的部分。

确实照 (1) 证明，反射平方中两条直接路可以一起撤场，余图配分比的比较只需同时扣除两条路径所用的振幅。没有直接路时将全部四腿换正，去掉测试，得到 $\langle z_x^2 z_y^2\rangle_h$。由[净荷 (1)](../pressure/net.md)，该量至多
$$
                C (m/a_D)^4 (d_S/d_D)^3 b_D^2
                         \lesssim U^2 d_S/d_D .
$$
余下恰为 $B_1$，不预设这项由其余两项的几何平均控制。若 $F$ 筛选两臂首段中至少一段时间至多 $t\Gamma_l$，则第一项由[固定双重根](twin.md)至多为
$C b_D^2 (D/l)^P t^c$。半径比的固定幂损失来自[反射移近](../../non-gaussianity/angular/test.md#把两处筛选一起移近)，在移近至 $8l$ 后只需使用半径 $8l/32$ 处的下尾上界。
