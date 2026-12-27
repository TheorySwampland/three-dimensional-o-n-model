# 稀有球面上的内外两份删边权同阶

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的全部伸缩不动磁场。沿用[真实球面的内外权](../oddgain/sphere.md)及[临界尺度选择](../oddgain/packing.md)。记单位球面共同芽的真律为 $\mu$，$u,v$ 分别是外删、内删权，$D$ 是**磁**径向能量，$E_L=\mathbf1_{[0,L]}(D)$。本页不假设临界逃逸存在。

## 两个方向的不等式

对于 $L<\infty$，任意 $\epsilon>0$，有各场统一的
$$
 \boxed{\begin{aligned}
        \int u |w|\,d\mu
                 &\le C_L\|w\|_2
                                   &&(w\in E_L\mathcal H),\\
        \|E_L f\|_2
                 &\le\epsilon\|f\|_2+C_{L,\epsilon}
                                   \int u |f|\,d\mu
                                   &&(f\in L^2(\mu)).
 \end{aligned}}                                                      \tag{1}
$$
第二式的 $\epsilon$ 项允许在球心附近的固定位置使用一个微小的偏心。第一式也适用于[薄球壳外删权](../oddgain/packing.md#可交叉使用的删边权) $u_c$。这里用外部测试与内部点的真实反射配对，未将 $\|u\|_2$ 作为输入。

## 在小球准备有界能带态

先取能量 $d\le L$ 的单位本征态 $w$。在球心放半径 $a$ 的小球，按标准化后的球面记录 $X_{a,0}$ 取变量
$$
                         Z_a=a^{-d}w(X_{a,0}) .
$$
给定单位球面及外部磁记录，其预测为 $w$，因[真实球面径向等距](../oddgain/fixed.md#有限带在真球上的矩)及共同芽分隔。取坐标轴上的镜面距离 $h\ge4a$，则
$$
                   t_h(Z_a)\le(h/2)^{-d} .                           \tag{2}
$$
确实在反射配对的两侧分别给出以两中心为心的半径 $h/2$ 球面，各自的预测为 $(h/2)^{-d}$ 乘单位态，两球互离，平方配对可用普通二阶 Cauchy。此步也可用于后裔。

用物理半径 $b=1/32$ 固定一只原格方盒的壁。对任意充分小 $a$，可先在**给定场**中把 $Z_a$ 截幅到 $a^{-L-1}$，再以支在 $Q_{2a}$ 的有界连续磁柱逼近，记为 $Z'_a$，使
$$
              \|Z_a-Z'_a\|_2=o(1),\qquad |Z'_a|\le a^{-L-1}.
$$
由[单场有限带的全部固定矩 (2)](../oddgain/fixed.md#有限带在真球上的矩)，可取足够高的阶数。这份误差在送 $a$ 到零时可以依赖场。取原格读数 $Z'_{a,N}$，令 $N$ 为每单位长度的格数。在固定 $a$ 时用[一根坐标法向的任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)，$r=\lceil 2aN\rceil$，外壁 $\lfloor bN\rfloor$，$\alpha=L+2$，即有
$$
       \limsup_{a\downarrow0}\limsup_{N\to\infty}
                         m_{\lfloor bN\rfloor}(Z'_{a,N})
                                       \le C_L .                    \tag{3}
$$
具体地，首项由 $(r/\lfloor bN\rfloor)^\alpha a^{-L-1}$ 上盖。另一项在每个固定 $a$ 用 (2) 和普通二阶逼近。允许取使其达到最大值的原格镜距，再取物理镜距的极限。因为固定磁柱的窗随该镜距收敛且有共同界，原格配对在磁耦合上相应收敛。取格距极限后再令 $a\downarrow0$，留下的常数只用 $L$。

## 外删权只在壁外测试

先不作尺度平均。用[选权中的外侧量](../oddgain/sphere.md#选权时保留单侧可测性) $\widetilde u_N$、$U$、$\ell_s$，各次把当次的球半径读作一。可取厚方环的外删，也可取薄球壳的外删。原格的 $\widetilde u_N$ 只依赖观察环的最外一层，是删去更外一圈后观察环的密度比。因观察环隔开该切口和全部内部，任一只读观察环及更里面角的变量，以 $\widetilde u_N$ 加权即得到相应删边律。特别以 $p_b(Z'_{a,N})$ 记给定 $\partial Q_{\lfloor bN\rfloor}$ 的内核预测，则
$$
   E\big[\widetilde u_N |p_b(Z'_{a,N})|\big]
                   \le C m_{\lfloor bN\rfloor}(Z'_{a,N}).
                                                                    \tag{4}
$$
只需在已经外删的图上再切出四倍 $b$ 方盒。壁离新切口有固定比例余量，故由[正向删边比较](../../ising-ii/annulus/twist.md#任意记录与删边集合)及[全尺度柱曲率](../cofinal/bound.md)得 (4)。这一常数不需要外删切口到观察环的间隙有统一下界。

取 $|F|\le1$，先用严格在单位球外的有界连续磁柱。把 $\widetilde u_N$ 截到 $M$，$F$ 的原格代表与截断权均在 $b$ 壁外，故
$$
  |E[(\widetilde u_N\wedge M) F Z'_{a,N}]|
                      \le C m_{\lfloor bN\rfloor}(Z'_{a,N}).
$$
先沿选权的格距子列取极限，再送 $a\downarrow0$，得到
$$
          \left|E\big[(e^U\wedge M)F Z_a\big]\right|
                  \le C_L+o(1) .
$$
在格距极限中，给定整份磁场后 $(e^U\wedge M)$ 的条件均值 $b_M$ 只读外侧磁场。确实[开邻域投影](../oddgain/sphere.md#选权时保留单侧可测性)对有界连续截断函数与对数本身相同，观察沿及其任意小开邻域在单位球外。于是此式左边恰为 $|E[b_M F w]|$。也可先在原格极限后以 $\|Z_a-Z'_a\|_2$ 乘 $M$ 控制替换误差。按有界柱稠密可取 $F=\overline{\operatorname{sgn}(w)}$，由球面共同芽的外侧可读性判断支撑。故
$$
              E[b_M|w|]\le C_L .
$$
放开 $M$，用 $\ell_s=E[U\mid\Phi]$ 的单侧表示及 Jensen，即得 $E[e^{\ell_s}|w|]\le C_L$。在[共同尺度对数平均](../oddgain/packing.md#球壳的联合密度)中，该不等式是对对数权的闭凸条件，闭性可按强二阶收敛子列及 Fatou 再取弱闭性。投回单位球面得第一式。对一般有限带按正交能级分解，项数由[统一径向秩界](../copy/purity.md)控制。

## 把一个移位的小球送到外部

对 $\|w\|=1$、$w\in E_L\mathcal H$，取 $x=\delta e_1/(1-\delta^2),\ s=\delta^2/(1-\delta^2)$，$\delta$ 为充分小的二幂数。在单位母球内的偏心嵌入 $J_{x,s}=e^{x\cdot P}s^D$ 满足
$$
                  \|J_{x,s}s^{-D}w-w\|\le C_L\delta .
$$
由[有限带的升算子 (2)](../stress/radial.md#截能生成元)逐阶展开，$\delta$ 小时余项可和。将 $B_s(x)$ 关于单位球反演，得到球 $B_{s'}(x')$，其中 $x'=x/(|x|^2-s^2)=e_1/\delta$，$s'=s/(|x|^2-s^2)=1$。它与单位球同宽且相隔远大于直径。将两球同时按 $\delta/64$ 缩小，作为[三球上盖 (2)](../oddgain/sphere.md)的两个子球，半径为二幂数，中心距为 $1/64$。积掉母球并用真场伸缩不变，得两份单位球面记录的联合密度至多 $C u\otimes u$。

对 $f\in L^2(\mu)$，配对 $\langle f,J_{x,s}s^{-D}w\rangle$ 是单位球的 $\bar f$ 与外球一份读数 $w'$ 的普通配对。由[球镜面的等距](../../ising-iii/germ.md#正交投影与径向-hilbert-空间)，$w'$ 是 $s^{-D}w$ 经一份固定球自同构或再复合镜像后的标准化球面读数。其二阶范数至多 $s^{-L}$，且 $\|Dw'\|\le C_{L,\delta}$。后项用球图中 $D$ 的共轭是固定的共形生成元线性组合及上述有限带升降界。坐标反射在磁球面上也保能量。故先取 $\delta$ 小，再取固定 $L'$ 足够大，可使原移位误差及 $\|(1-E_{L'})w'\|$ 的和小于 $\epsilon$，一致于所有场和 $w$。第二份误差只在**真联合律**下用 Cauchy，保留真实的两个边缘。于是
$$
           |\langle f,w\rangle|
                \le\epsilon\|f\|_2+
                       C\int u|f|\,d\mu\int u|E_{L'}w'|\,d\mu .
$$
由第一式及 $\|w'\|\le s^{-L}$ 得第二式。

## 临界分档的两权必须平衡

在[临界尺度的选择](../oddgain/packing.md#选择临界尺度)中，所得 $E_j$ 满足 $\mu_j(E_j)\asymp p_j$，$u_j\asymp\lambda_j$，$v_j\asymp\nu_j$，$p_j\lambda_j\nu_j=1$，且 $g_j=\mathbf1_{E_j}/\sqrt{\mu_j(E_j)}$ 在某一固定 $E_L$ 的投影范数至少为 $c>0$。则
$$
          \boxed{\qquad
             \lambda_j\asymp\nu_j\asymp p_j^{-1/2}.
          \qquad}                                                   \tag{5}
$$
确实取 $w_j=E_L g_j$，则 $\int_{E_j}|w_j|\,d\mu_j\ge c^2\sqrt{\mu_j(E_j)}$。由 (1) 首式，$\lambda_j\sqrt{p_j}$ 有上界。次式对 $g_j$ 取 $\epsilon=c/2$ 则同一量有正下界。乘积恒等式给出 $\nu_j$ 的比较。该论证不依赖带端恰为三，适用于任何有上述分档和低带质量的清单。
