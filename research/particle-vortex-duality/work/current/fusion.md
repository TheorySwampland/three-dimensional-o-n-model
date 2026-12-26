# 从一个流投影到全部真整数荷

**条件定理，研究推导待复核。** 在[全格距真谐波](../../../ising-to-o-n/work/xy-cft/harmonic.md)已有的路线之外，给出不要求单盒预测 (P) 的充分条件。取三维临界自由 XY，假设

* 有非零全格距磁极限且分离核共形，$1/2<h<1$，复二点为 $|x-y|^{-2h}$。
* 临界标准柱曲率一致有界。
* 满足[有限自由环的正场压强检验](../../../ising-to-o-n/work/xy-cft/winding/replace.md)，磁径向空间各荷最低层为单重标量初级、相邻磁跃迁非零，且 $L_{j+1}+L_{j-1}>2L_j$ 对 $j\ge2$ 成立。

这些输入可进一步合并。全格距共形磁极限下只加正场压强检验就够了。由[一次压强门槛](../../../ising-to-o-n/work/xy-cft/surface/warm.md)得柱界，继而由[有限能带的严格凸性](../../../ising-to-o-n/work/xy-cft/surface/strict.md)取得全部谱底条件。相邻研究的[同号团定量识别](../../../ising-to-o-n/work/xy-cft/surface/tree.md)已经给出这一范围的结论。本页保留逐荷归纳与流的衔接。

末项的一组**可替代输入**是磁应力四点 $B>0$，并且[实际角流的磁投影余量](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#两种二点余量)为零。这里取全格距的余量，允许磁初级不是双磁模板。具体对任一共同聚点，单角流的可见投影由[维二极向量初级](../../../ising-to-o-n/work/xy-cft/screen/visible.md)实现，且 $B_J>0$。$B,B_J>0$ 给[荷底严格凸性及实现](../../../ising-to-o-n/work/xy-cft/surface/curvature.md)。余量为零由[正场贯穿估计](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#结论)及[转为自由环](../../../ising-to-o-n/work/xy-cft/stress/press.md)给正场检验。此处只在归纳**开始之前**使用应力与流输入。

## 结论

对每个固定 $k\ge1$ 以 $u_k(R)^2=E z_0^k\bar z_{[R e_1]}^k$ 定标，$O_{k,R}(x)=z_{[Rx]}^k/u_k(R)$，负荷取共轭。则
$$
 \boxed{\qquad \frac{u_k(t R)}{u_k(R)}\longrightarrow t^{-L_k}
         \quad (t>0),\qquad
      O_{k,R}\longrightarrow \Omega_k .\qquad}                     \tag{1}
$$
前一项在正紧段上一致。后一项指所有固定整数荷的联合分离核与任意固定阶差商，收敛到单位二点定标、相邻磁跃迁正的底层初级，沿全格距。未去掉慢变因子。没有要求高荷格点角色的体积涂抹有极限。

若只要求 $|k|\le K$，严格荷曲率只需到 $K$，同号最低层的通常点词制备只用固定荷。用到普通磁空间中 $K+1$ 荷的能量**下界**，但不用 $O_{K+1,R}$ 的定标结论。

## 一枚真点的局部替换

按 $k$ 归纳，$k=1$ 已知。给定较低荷的命题，[负腿逐枚移动](relay.md#结论)和[同号真荷压缩](crown.md#两向量的面积)给倍率极限与任意固定距离的单镜替换。取该文的
$$
           D_{s,R}=O_{k,R}(0)-c^{-1}s^{-\alpha}
                             O_{k-1,R}(0)Z_R(sv),\qquad
                         \alpha=L_k-L_{k-1}-h.
$$
对任意 $b>0$，有
$$
    \lim_{s\downarrow0}\limsup_{R\to\infty}
                   E\left|E[D_{s,R}\mid\partial Q_{\lfloor bR\rfloor}]\right|=0 .
                                                                    \tag{2}
$$
确实置 $r=\lceil 3sR\rceil$，在距原点至少 $2r$ 的各镜面上，其反射范数的上极限至多为 $C s^{-D}$，$D$ 固定。给定 $\partial Q_r$ 的预测模也有同一上界，包括在自由 $Q_{4r}$ 内。两项都可先在各自互离的小格盒中预测，按[壳上的全正比较](../../../ising-to-o-n/work/xy-cft/winding/crown.md)及固定倍率的幂次界即可，$D$ 不必精确。

使用[一张镜面传到整盒 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)，取 $L=\lfloor bR\rfloor$，其中估计用的幂次 $A>2D+2$。$r$ 端项与镜距 $\le\sqrt sR$ 的全部项在先送格距后至多为 $C_b s^{A/2-D}$。在 $\sqrt s R\le l\le bR$ 一段，逐个固定 $s$ 用 (1) 中的倍率极限和较低荷的全列分离收敛。此时
$$
        \limsup_R\sup_{\sqrt s R\le l\le bR}
                   (l/R)^{L_k}t_{l/R}(D_{s,R})\le C .
$$
第一项由倍率式，第二项由磁空间中 $\Omega_{k-1}Z$ 的反射配对同时伸缩 $R/l$ 后用同号融合，点间新距离为 $sR/l\le\sqrt s$。
再增大 $A$ 使之超过 $L_k$。以 $\epsilon R$ 另切一次，镜距不超过 $\epsilon R$ 的这部分贡献为 $O_b(\epsilon^{A-L_k})$。其余由[单镜取等 (1)](crown.md)趋零。故先得 (2) 在自由 $Q_{4L}$ 的版本。外层全格边缘在 $\partial Q_L$ 上受自由图边缘的固定倍控制，内核完全相同，见[一侧删边比较](../../../ising-to-o-n/work/xy-cft/smoothing/box.md#定理)，得 (2)。

## 任意多个互离高荷

固定整张表并在每个中心取半径 $b$ 的小立方，闭包互离。格点读数可同时换成相应的内核预测，因给定外部后独立。原有每枚真荷的单盒预测模在 $R$ 充分大时有固定上界。将所有 $|k|$ 阶点依次换成上述两腿表或其共轭。第 $i$ 处用宽度 $s_i$，只依赖已固定的几何，原格点取相对于该中心的位移。记原期望与全部换好后的期望为 $M_R,M_R(\mathbf s)$，则
$$
          \limsup_R |M_R-M_R(\mathbf s)|
             \le C_b\sum_i e_b(s_i)\prod_{j<i} C_b s_j^{-D},
           \qquad e_b(s)\longrightarrow0 ,
$$
其中 $e_b$ 取 (2) 的上极限。对固定 $\mathbf s$，$M_R(\mathbf s)$ 只含已识别的较低荷，极限确定。依次从最后一枚开始向前撤去宽度，由[多处带缓冲的磁点融合](../../../ising-to-o-n/work/xy-cft/stress/multiple.md#同时收敛与外测)或每一步留其余各点在固定外侧的径向配对，就得到 $\Omega_k$ 取代全部所选真荷后的同一张表。
按此相同的反序，误差上界也趋零。说明多点收敛无需把所有原格可测函数统一恢复成磁函数。由[分离核的差商预紧性](../../../ising-to-o-n/work/embedding/association/harmonic-array.md)，得到紧片一致和固定阶差商的收敛，归纳完成。

## 与带接触流的衔接

若原流的分离核另已由同一磁空间的维二初级实现且反射平方取等，则[全列流窗论证](harmonic.md#互离点的识别)可用本页 (1) 取代原来的真谐波定理。这里要在所用列上固定**同一份**单流实现。确实真荷已识别为同一磁空间内的径向点，含与普通磁词的配对及自身反射平方。每个单流可用[固定阶数磁词制备](../radial/purity.md#固定磁腿数的任意精度制备)，在任意严格正时间有范数收敛。将替换先用在一张切口分开的开放构形，再作解析延拓，给所有互离核。原来的[逐点指数界](exponential.md)只要求全正边界和倍率上盖，因而重叠流窗的接触识别及[球面共形性](sphere.md)照用。

若每份全格距聚点的磁投影余量都为零，但初级尚未独立识别为同一向量，则逐聚点使用上段即可。宽板费用固定磁压强系数，故[径向大荷首项](projection.md)及[大荷流集中](flux.md)在各该连续律上都有同一数值。最后一项中仍先对每个固定整数荷取连续律，再让整数增大。
