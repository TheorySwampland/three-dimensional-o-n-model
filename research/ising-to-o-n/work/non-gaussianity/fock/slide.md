# 略加大空带后一次控制整胞的上偏差

**研究推导，待复核。** 在[移动镜面的上偏差](../frame/rear.md#结论)中，将检测上偏差的真点也改为整胞中任意选取。先对插入后方的一层作反射，这时[只从一侧选点的带内界](../frame/grid.md#从固定插入到看过一侧再选平移)就够用。再把投影移回插入前方。为支付移动的损失，空带宽取胞径乘对数的固定次幂。

## 结论

三维最近邻零场单位球面，$N=3,4$，偶周期磁化率端点及原温度的周期热力学极限。不用 W。$R=2^n$，$s\le R$ 取二进半径，要求以固定常数 $C_0,3/2<\rho<3,0<\delta<1$ 满足
$$
       b_l\le C_0(s/l)^\rho b_s\quad(1\le l\le s),\qquad
       g_l\le C_0(s/l)^{1+\delta}g_s\quad(l\ge s).
$$
使用[沿轴普通背景](../larger/ordinary.md#背景与普通响应)的磁单位、[同一份旧桥读取](../arrival/monitor.md#同一张振幅表)的未归一测度 $\Pi$ 及已扣量的平方半径 $q_t$。各尺度在 $|x_1|\le C s$ 中预定一座边长 $s$ 的格胞 $D_s$。任给 $\theta,\epsilon>0$ 和 $m>0$，存在固定 $p>1$，令 $A_n=\lceil(n+1)^p\rceil$。在充分大的尺度下界以上，除 $\Pi$ 质量 $O_m(R^{-m})$ 的事件外，至多 $\theta n$ 个尺度失效。在每个有效尺度有
$$
       \boxed{\qquad
          V_q(x,\mathbf1_{D_s})\le(1+\epsilon)V(x,\mathbf1_{D_s})
                                   \lesssim_\epsilon s^3g_s
                                  \qquad (x\in D_s)
              \qquad}                                               \tag{1}
$$
同时对所有 $q=q_t$ 满足 $q=1$ 于 $x_1>-A_n s$ 成立。$V$ 无下标指原图，采用复色 $z=s^1+\mathrm i s^2$。允许读取后再选时刻和点。

特别地，若 $N=4$ 且 $\delta>(\sqrt5-1)/4$，可在相同代价下同时有
$$
         \boxed{\qquad
        \int T_x\,d\mu^q_{P,\mathbf1_{D_s}}
                         \gtrsim s^3 b_s\,V_q(P,x)
                \qquad(x\in D_s,\ P\ge0).
                \qquad}                                            \tag{2}
$$
$P$ 可以是任一非负磁窗或任一活动点，无需相对响应下界。确实，(1) 与[整胞下偏差 (1)](../frame/grid.md#结论)合用即得。也可逐点乘任意非负权求和。此处并未把 $A_n$ 降至固定常数。

## 普通带内算子的速度

先以标准化模板 $F=\Re(z_x\bar z_f)/V(x,f)$ 为测试，$f$ 是同胞均匀窗或同尺度的非负体积窗，按[带内的一次式](../frame/grid.md#从固定插入到看过一侧再选平移)取 $V(x,f)\asymp\sqrt{g_s}$。允许有限个模板的整体平移 $y$，$|y|_\infty\le C' s$。对充分大 $s$ 及充分大 $B$，两端离中心插入至少 $Bs$，距离常数可固定放大，若 $y$ 只由左端振幅确定，则
$$
      |\mathbb E[U_-\,\tau_y(F-1)U_+]|
           \le C B^{-1/2}
                \|\Pi_-|U_-|\|_2\,\|\Pi_+ U_+\|_2 .                \tag{3}
$$
两端 $U_\pm$ 是有界振幅函数，$\Pi_\pm$ 各投到对应支撑的内侧边界整层。这里使用主动 XY 块及其互补块的平方振幅。三分量时互补块只有一轴。

说明速度和一致性。[实根之积的界 (5)](../larger/spectral.md#根的平均值及几何平均)取空背景，中心化 $Z-1$，对角项恰为一，异胞行和仅用普通二点，为 $O(B^{-1-\delta})$。端项在固定 $s,B$ 先送重复次数时消失。故[回到带的两端](../larger/spectral.md#回到带的两端)的算子界至多 $C B^{-1/2}$，不要求 $s$ 的下界随 $B$ 增长。按[平移的级数分解 (3)–(4)](../frame/grid.md#从固定插入到看过一侧再选平移)在两边各留一半空层，所有乘子的范数和仍一致有界，得到 (3)。这里没有使用二荷背景中的重复真点。

只用这些平移就能得到 (1)。在 $D_s$ 选网距至多 $\eta s$ 的有限网，模板分别用网点和向外扩宽 $\lceil\eta s\rceil$ 的 $D_s$。将网点移到待测点，扩宽后的平移窗包含 $D_s$。原图多出的和至多 $C\eta^{1-\rho/3}s^3g_s$，由[普通增长](../twoplane/regular.md#结论)的近点上界 $C g_s(s/r)^\rho$ 在 $O(\eta s^3)$ 个最近点上求和即可。原图在 $D_s$ 上的和有 $c s^3g_s$ 下界。先取固定充分小的 $\eta$，用模板的 $\epsilon/3$ 上偏差，便可由余图二点非负得到 (1)。

## 先在插入的右方投影

写 $a$ 为被动块的平方振幅，$h=-A_ns$，$S_s$ 是 $x_1\le h$ 与固定大盒的交。令
$$
        H_y=\mathbb E[\tau_yF\mid a_{S_s}],\qquad
                D_s=(\max_y H_y-1)_+ .
$$
最大值包括模板选择。各量关于 $a$ 递减，$H_y\ge0$。沿[上偏差的振幅比较及去项 (2)](../frame/rear.md#用余图上的期望检测)，对任一子表 $J$，在已读部分仍在大盒内时，有
$$
  \Pi\{\text{每一 }s\in J\text{ 皆有允许的 }t,y
                 \text{ 使 }\langle\tau_y F\rangle_{q_t}>1+\epsilon/3\}
                \le C(3/\epsilon)^{|J|}\mathbb E\prod_{s\in J}D_s .
                                                                    \tag{4}
$$
被动块取一轴时，主动块仍是圆周，所用的[首次越界](../arrival/monitor.md#首次越过时去掉一项)及[外侧比较](../arrival/scout.md#只在外面保留被动块的振幅)都成立。特别不用对平移数作并界。

取支于 $S_s$ 的任意有界非负递减振幅函数 $u$。写 $\Pi_t$ 为投到第 $t$ 层真自旋，$M(t)=\|\Pi_t(uD_s)\|_2$，$K=\|\Pi_hu\|_2$。令 $B_n=\lceil A_n/(n+1)\rceil$，$b=B_n s>0$。以 $\Theta$ 表关于第 $b$ 层的反射。选 $y=y(a_{S_s})$ 实现最大值，$v=u\mathbf1_{\{D_s>0\}}$。则
$$
 \begin{aligned}
       M(b)^2
            &=\mathbb E[u D_s\,\Theta(uD_s)]\\
            &\le\mathbb E[v\,\tau_y(F-1)\,\Theta(uD_s)]\\
            &\le C B_n^{-1/2} K M(b) .
 \end{aligned}                                                       \tag{5}
$$
第一步用反射和 Markov 性。第二步给定 $a_{S_s}$ 后，$y$ 已固定，$\Theta(uD_s)$ 和该模板的条件角均值以相同方向单调，故用振幅的条件 FKG。最后一步用 (3)，左端投到 $h$，右端直接投到 $b$。右端距插入仍有至少 $B_n s/2$ 的间隙。这里只放出一份条件均值，没有要求选点后的表达式仍单调。

## 移回左边

由 $|\tau_y F|\lesssim g_s^{-1}$ 和 $g_s^{-1}\lesssim s^\rho$ 有 $M(h)\le Cs^\rho K$。整层转移为非负自伴压缩，故 $M(t)$ 在 $t\ge h$ 对数凸。用 (5) 得
$$
     M(-b)\le M(h)^\lambda M(b)^{1-\lambda}
          \le C' B_n^{-1/2} K,\qquad
                \lambda=\frac{2B_n}{A_n+B_n}\lesssim\frac1{n+1}.
                                                                    \tag{6}
$$
这里 $s\le 2^n$，$B_n$ 对 $n$ 为固定多项式，故 $(s^\rho\sqrt{B_n})^\lambda$ 一致有界。常数可依赖 $p$。

令 $j_n=\lceil\log_2(n+1)\rceil+1$。对由大至小、每次至少缩小 $2^{j_n}$ 倍的尺度子表，前一项的 $-b$ 不大于下一项的 $h$。因此用以前各项的 $D_s$ 乘积作 $u$，在两项之间用整层压缩，(6) 给
$$
                 \mathbb E\prod_{s\in J}D_s
                                \le(C' B_n^{-1/2})^{|J|}.
$$
若坏尺度超过 $\theta n$ 个，按二进指标模 $j_n$ 分类，必有这样的子表长度至少 $\theta n/j_n$。代回 (4)，并集至多 $2^{n+1}$ 项。因
$$
      \frac{\log B_n}{j_n}\longrightarrow(p-1)\log 2 ,
$$
先按 $m,\theta$ 取充分大的 $p$ 就得所需任意负幂。大盒和周期极限沿[移动镜面的极限次序](../arrival/mirror.md#余图及极限次序)，固定 $R$ 时模板、平移和各层都是有限表，保留阈值余量后再放开盒。最后在 (2) 中将上下两种估计的尺度例外比例各取 $\theta/2$ 即可。
