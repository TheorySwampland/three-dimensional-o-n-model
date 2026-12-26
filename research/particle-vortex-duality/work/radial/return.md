# 正频率复返列上的局域单流

**条件推导，待复核。** 在[尾部下密度判据](../current/density.md#同一列的磁场与守恒流)选出的带权复返列工作。设**所选的这一份磁极限**满足[共形磁矩 M](template.md)、$1/2<\Delta<1$，并有[磁应力四点量](../../../ising-to-o-n/work/xy-cft/stress/diagonal.md#模板和四磁腿量) $B>0$。按需要先把磁场乘正常数，使每个实分量的二点为 $|x-y|^{-2\Delta}$。则[弱三阶推导](weak.md)的全部单流结论仍成立，包括 $B_J>0$、原格单键的局域初级实现、三点精确公式与法向二点下界。不要求[正弦模 (S)](../insertion/torus.md#一个二阶输入)对全部尺度一致有界。

本页没有从尾部下密度单独得到 M、$B>0$。若这些只在某个另外的子列成立，两组前提还不能拼接。

## 只保留好的环带

令 $a=2^{-j}$。在[双向经验表](../bound/selection.md#复返时保留流的单位)保留下述标志：该指标属于共用的带权好步。记 $\mathcal G$ 为极限表中在 $-l$ 位置有标志的非负整数 $l$ 的集合，$0\in\mathcal G$，其渐近密度严格正。对每个固定 $l\in\mathcal G$，在同一原格列上 $j-l$ 最终是带权好步。因此对每个固定整数 $q_0$，
$$
        \limsup_{j\to\infty}\max_{|q|\le q_0}
              \mathcal T_{2^{j-l+q}}\le C(q_0)
                              \qquad(l\in\mathcal G).               \tag{1}
$$
这是以 $j-l$ 为中心用[回收固定端曲率 (3)](../insertion/selected.md#回收固定端曲率)。常数与 $l$ 无关，趋稳所需的起始格距允许依赖 $l$。

对每个大的 $n\in\mathcal G$，在 $[0,n]\cap\mathcal G$ 中取含端点的子表，任意两标号相差至少八，保留至少 $c n$ 个。可去掉端点的七邻域后按递增次序贪心。按从内到外在物理半径 $16\cdot2^{-l}$ 放一张完整原格环带，宽度等于该半径。相邻倍率至少 $256$。使用[原格外幂](../../../ising-to-o-n/work/xy-cft/smoothing/visible.md#在格点取外幂)的 $u_i,v_i$ 两份删边密度与带权转移。每步 Hilbert–Schmidt 范数有同一上界 $C$。原因是[两次拆边](../../../ising-to-o-n/work/xy-cft/smoothing/collar.md#两次拆边的同点相乘)只在**各自切口**的固定比例余隙用柱曲率。相距更远时仍只在每张切口的两侧放有余隙的分隔层，先比较这两层与切口间的密度比，再用分隔传给该步的全部外测。按[单侧切口分片](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一张切口的代价)，所用贴片半径可取相应切口的固定小二幂倍，故取一个充分大的固定 $q_0$ 后 (1) 足够。没有为相邻两张好环之间的被删尺度付费。先固定 $n$，所有这些环和贴片都在格距极限前最终满足同一界。

用单位球内的光滑磁多项式 $F_i$ 和其外反演词再放大固定倍率 $c_0>128\sqrt3$，如[反演后的行列式](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一个反演后的行列式)。设 $u_i=[F_i]$。固定 $k$，径向正矩阵的行列式满足
$$
    \det\big(\langle u_i,(c_0 2^n)^{-D}u_j\rangle\big)_{i,j\le k}
               \le C_{F,k}\big(C^k/\sqrt{k!}\big)^{m_n},
                  \qquad c'n\le m_n\le n .                        \tag{2}
$$
这里 $m_n$ 是转移数。端点常数与 $n$ 无关，因[原格端点估计 (5)](../../../ising-to-o-n/work/xy-cft/smoothing/visible.md#在格点取外幂)只用一次删边的磁矩 Wick 界，在固定 $n$ 送格距后用 M 的共形缩放。若 $E_D([0,L])u_i$ 线性独立，则左侧至少是 $(c_0 2^n)^{-kL}$ 乘一个正的固定 Gram 行列式。沿 $n\in\mathcal G$ 取 $n$ 次根，$k$ 充分大使 $C^k/\sqrt{k!}<1$ 时得
$$
                         2^{-kL}\le (C^k/\sqrt{k!})^{c'} .
$$
故 $\log\dim E_D([0,L])\le C'(1+L)$，这足够[每个有限带的精确制备](packet.md)。这里只用正比例的好环，没有断言所有正时间热迹有限。

## 弱三阶估计的余量

沿这条复返列有[带权共同重构和实时间磁压缩](../insertion/selected.md#从带源矩到旋转)。记 $0<\eta<1/2$ 为该文稀疏窗的小幂损失。对 $0<r\le1$，流板代价多出 $r^{-\eta}$。按[能带上的反演平均](../insertion/energy.md#在能带上反演平均)，把空间窗 $g$ 换成 $g_r=r^{-2}g(\cdot/r)$，能带取 $\Lambda/r$，$\Lambda\ge1$，时间留白取 $r/(8\Lambda)$，则
$$
    \|P_{\Lambda/r} k^0(0,g_r)P_{\Lambda/r}\|
                \le C_g r^{-2-\eta}\Lambda^{1+\eta}.
$$
压缩不增范数。用[单位能带求和](../insertion/strong.md#从板读出实时间算子)于缩回单位尺度的时空窗，得到 $r^{2+\eta} S_r^{-1}B_0 S_r$ 的图范数一致界，每次可付两阶能量。这里甚至不需要重新恢复精确的一阶界。于是[弱式中的 (4)](weak.md#三次对易只用有限宽度)改为
$$
      \|(1+H)^l B_m\Omega\|
          \le C_l h^{-l}r^{m-2-\eta}(r/h)^{l+5m+2}
                         \quad(0\le m\le3).
$$
仍取 $h=r^{1+1/64}$，$m=3,l=0$ 得 $O(r^{1-\eta-17/64})=o(1)$。其它误差仍是固定多项式损失，由[Gaussian 磁词](charge.md)的预定幂吸收。故[点源弱三阶式 (6)](weak.md#把三阶作用移到点源)照旧。

最后只要
$$
                          N(t)=t^{-4+o(1)}
                                         \qquad(t\downarrow0).
$$
由[法向二点复返 (3)](../bound/selection.md#判据)直接得到。于是负阶点源估计中 $\|e^{-tH}u\|\le C_\epsilon t^{-2-\epsilon}$，每个 $\epsilon>0$ 均可用，乘 $(1+H)^{-3}$ 后仍有有限范数。对[向量多项式](weak.md#一条向量多项式)的 $D\ge d>2$ 部分取 $\epsilon<d-2$，上界仍趋零，证明结论。此处使用的是原格法向二点的**上界**，并未将复返幂次当成正的连续流系数。
