# 逐枚移动远端给真整数荷的反向倍率界

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，$z_x=e^{i\theta_x}$。沿用[真谐波](../../../ising-to-o-n/work/xy-cft/harmonic.md)的格点记号，
$$
          u_j(R)=\sqrt{\mathbb E z_0^j\bar z_{[R e_1]}^j},
       \qquad O_{j,R}(x)=z_{[Rx]}^j/u_j(R),\qquad Z_R=O_{1,R}.
$$
$u_0=1$，$[\,\cdot\,]$ 为最近格点。以下给出一个**不用单盒预测**的归纳步骤。先固定整数 $k\ge2$。输入如下。

* 非零全格距磁极限，分离核共形，$1/2<h=\Delta<1$，临界标准柱曲率有统一上界。$Z$ 用复二点 $|x-y|^{-2h}$。
* [有限自由环正场压强检验 (1)](../../../ising-to-o-n/work/xy-cft/winding/replace.md)。这给出[全正边界比较 (1)](../../../ising-to-o-n/work/xy-cft/winding/crown.md)。本页只用到 $k$ 阶，以及由此得到的[固定荷分离解析图](../../../ising-to-o-n/work/embedding/association/harmonic-array.md)。
* 磁径向空间的各荷谱底 $L_j$ 是单重标量初级，记为 $\Omega_j$，$j>0$ 时由同号磁腿正向制备，$\Omega_0=1,\ \Omega_1=Z$。相邻磁跃迁非零。用[球内制备与同时融合](../../../ising-to-o-n/work/xy-cft/surface/positive.md)，这里可用标准柱界给出的[有限能带秩](../../../ising-to-o-n/work/xy-cft/stress/volume.md)。
* 归纳假设为 $1\le j<k$ 的 $O_{j,R}$ 及其共轭已有所有分离混合核，沿全格距收敛到上述初级。$k=2$ 时只用普通磁场。

## 结论

有与 $T$ 无关的 $c_k>0$，使
$$
            \boxed{\quad
             \liminf_{R\to\infty} u_k(TR)/u_k(R)
                          \ge c_k T^{-L_k}\quad(T\ge1).
             \quad}                                                \tag{1}
$$
等价地，对每个 $0<s\le1$，有
$\limsup_R u_k(sR)/u_k(R)\le c_k^{-1}s^{-L_k}$。这是**先**固定尺度比再送格距的断言，允许慢变因子。核心是将若干负端点逐个转移到同一远点，整个过程只要求小于 $k$ 的各真荷已有共形律。

记 $p=L_{k-1}$，$m=L_k$，$Y=\Omega_{k-1}$。共同取极限时用 $O$ 表 $O_{k,R}$ 在混合核中的一个未识别插入。它与任何固定数目的其余互离磁点有解析核。下文不对它使用共形变换。

## 有背景时的四组端点

取 $y=T e_1$，$L_0=0$，置
$$
 F_j(\mathbf z)=
   \left\langle O(0)\bar\Omega_j(y)\prod_{i=1}^{k-j}\bar Z(z_i)\right\rangle
            \qquad(0\le j\le k-1).
$$
对 $0\le j\le k-2$，取 $\mathbf z$ 长 $k-j-1$，写 $\bar Z(\mathbf z)$ 为其各腿乘积。令
$$
 \begin{aligned}
    B_{j+1}(u)&=\langle Y(0)\bar\Omega_{j+1}(y)
                       \bar Z(\mathbf z)Z(u)\rangle,\\
    D_j(u,v)&=\langle Y(0)\bar\Omega_j(y)
                       \bar Z(\mathbf z)Z(u)\bar Z(v)\rangle .
 \end{aligned}
$$
取小球 $U$，有一张正距坐标面把它与全部已有点隔开。在 $U$ 上按体积概率平均。则
$$
 \boxed{\quad
    \left(\fint_U F_j(\mathbf z,u)B_{j+1}(u)\,du\right)^2
          \le 4 F_{j+1}(\mathbf z)
              \fint_{U^2} F_j(\mathbf z,u)D_j(u,v)B_{j+1}(v)\,du\,dv .
       \quad}                                                       \tag{2}
$$
事实上取原格背景 $(k-1)0-jy-\sum z_i$。在从 $0$ 至 $y$ 的[背景开迹](../../../ising-to-o-n/work/switch/background.md#定理)上，以 $U$ 内被访问点数占比作 Cauchy。按一访和双访公式，正好得到 (2) 的未定标版本。每个格点端 $0,y$ 的阶数分别为 $k-1,k$ 或 $j,j+1$。
在不等式两边每个阶数恰好出现同样次数，故不必先比较相邻荷的单位。固定 $T$ 送格距，只有 $D_j$ 中间两点可以相遇。按[双访的短对角处理](../../../ising-to-o-n/work/xy-cft/surface/descent.md#两访与四腿)，用分隔面反射，远侧只有互离的已知真荷，近侧的 Wick 上盖开方至多是定标二点加常数。短对角由磁二点无接触消去。这证明 (2)。

## 只让已经识别的端点走远

对 $0\le j\le k-1$，可选 $k-j$ 个固定互离小球，均在原点附近的有界范围而不含原点，使在其闭包的直积上一致有
$$
                       F_j(\mathbf z)\ge c T^{-2L_j}               \tag{3}
$$
对所有充分大 $T$ 成立，常数与共同极限的选择无关。起始时 $F_0$ 的分离紧集正下界由[硬端与固定分离磁腿](../../../ising-to-o-n/work/xy-cft/winding/crown.md)和[任意模板的比较](../../../ising-to-o-n/work/xy-cft/pole/signal.md#一般阶与单腿反射)给出。可将所有球取在第一坐标负侧并逐个按第一坐标严格隔开，每一步拿最远的球作 $U$。

在从 $j$ 到 $j+1$ 的一步中，适当缩小这些球，可以要求
$$
          B_{j+1}(u)\asymp T^{-2L_{j+1}},\qquad
              \sup_{u\in U}\fint_U D_j(u,v)\,dv\le C T^{-2L_j}.     \tag{4}
$$
两式都只含已经识别的量。用趋于恒等的特殊共形变换将 $T e_1$ 送至无穷远，保留 $T^{-2L_i}$ 的因子。$B_{j+1}$ 余下的极限非负且不恒为零。确实在分离构形上把 $Z(u)$ 移近 $Y(0)$，同号融合到 $\Omega_k$ 有非零系数，另一侧由[同号底层的正配对](../../../ising-to-o-n/work/xy-cft/surface/positive.md#非零的纯磁测试)知非零。提及的 $\Omega_k$ 是磁空间内的已知向量，不是 $O$。由互异构形的实解析性，可在规定的小球中缩出严格正的紧片。$D_j$ 同样换图，再把 $U$ 放在一只与其它点隔开的固定球中作反射 Cauchy，给出一致的 $C(1+|u-v|^{-2h})$ 上界，$j=0$ 时无远端项。

令 $A_U=\fint_U F_j(\mathbf z,u)\,du$。由 (2)、(4) 有
$$
             c T^{-4L_{j+1}} A_U^2
                    \le C F_{j+1}(\mathbf z)
                                   T^{-2L_j-2L_{j+1}} A_U .
$$
$A_U$ 正且下界由 (3) 给出，约去一份即得下一步。这里**不需要** $F_j$ 的远端上界，也不需要任何关于它的远端展开。

## 最后一枚普通腿

取 (3) 的 $j=k-1$ 所得球 $U$，$F(z)=F_{k-1}(z)$，写
$$
                    B(z,w)=\langle Y(0)\bar Y(y)Z(z)\bar Z(w)\rangle.
$$
在背景 $(k-1)0-(k-1)y$ 上从 $0$ 走到 $t=T e_1+T e_2$。
这次有
$$
       \left(\fint_U F(z)B(z,t)\,dz\right)^2
           \le 4F(t)\fint_{U^2} F(z) B(z,w) B(w,t)\,dz\,dw .
$$
而 $\sup_z\fint_U B(z,w)\,dw\le C T^{-2p}$。把 $B(z,t)$ 全体缩小 $T$ 倍，已知 $\Omega_{k-1}$ 和普通 $Z$ 在 $0,z/T$ 处由相邻跃迁给
$$
             B(z,t)\asymp T^{-2p-2h}\,T^{-(m-p-h)}
                              =T^{-m-p-h}.
$$
首项系数是两枚严格正标量三点系数的乘积，再乘固定位置因子。单重性和径向投影给收敛，$z$ 在远离零的闭球内取值，估计一致。再用 $\fint_U F\ge c T^{-2p}$，得
$$
                      F(t)\ge c T^{-m-p-h}.
$$

最后才对真插入 $O(0)$ 在第一坐标 $T/2$ 处作平面反射。另一侧的 $Y,Z$ 两腿有反射范数 $O(T^{-p-h})$，第一侧的反射范数就是 $u_k(TR)/u_k(R)$ 的相应聚点。取最近的整层反射，舍入不改极限，由分离核连续性。Cauchy 给 (1) 在充分大 $T$ 的情形。余下固定紧段由[倍率比较](../../../ising-to-o-n/work/xy-cft/winding/crown.md)即可。
