# 校准质量轴上可能匹配的区间

**研究推导，待复核。** 采用[唯一校准值](../diagonal/calibration.md#单位磁通和质量坐标)、[齐次点词](../current/unique.md#结论)及[点词扇区的质量](packet.md#结论)。这里 $\kappa,d$ 和配平处方固定，$t$ 是对标量作用中质量平方的物理增量。先在每个电荷下取热力学及连续极限。用 $m_J$ 表真实单位磁通的一次插入所见谱底，$m_b$ 表整数荷 $b\ne0$ 的定标单极所见谱底。

## 结论

固定充分小的 $e_\circ>0$，对 $0<e\le e_\circ$ 取
$$
   K=\lfloor\log_5(e_\circ^2/e^2)\rfloor,\qquad
   a=5^{-K},\qquad e'=e/\sqrt a,\qquad
   t_e^\diamond=4\kappa+\Delta_{(e,d),(e',d)} .
$$
取格距 $\epsilon=d5^{-N}$。存在 $c,C,A_-,A_+>0$，不依赖 $e,t,b$，使下列两条成立。

1. 若 $s=t_e^\diamond-t\ge A_-e^4$，则
   $$
       c\sqrt s\le m_J(t)\le C\sqrt s,\qquad
       c\,s\,|b|/e^2\le m_b(t)\le |b|m_1(t)<\infty,\qquad
       m_J(t)<2\inf_{b\ne0}m_b(t).                                  \tag{1}
   $$
2. 若 $t-t_e^\diamond\ge A_+ e^4$，则
   $$
          m_J(t)=0,\qquad m_b(t)=0\quad(b\ne0),\qquad
                   \lim_{r\to\infty} S_1(r)>0 .                   \tag{2}
   $$
   此处 $S_1$ 为一对定标单位磁荷的轴向二点。只用到**单位荷**的平台，无需为任意大荷同时挑一个有序性门槛。

两条均用于每层先取单侧真空的[点词共同极限](packet.md#结论)，包括共同压强的可微点和两端值，允许真实增量有趋零误差。特别，要同时匹配有 $m_J^{\rm XY}=2m_1^{\rm XY}>0$ 的[自旋流和可见磁场](../thermal/edge.md#缩放后的单流谱底恰为原格缩放磁质量的两倍)，按同一长度比识别 $J$ 和单位点单极，必须有
$$
             -A_-<\frac{t-t_e^\diamond}{e^4}< A_+ .                 \tag{3}
$$
这里即使把单位荷改成任意非零整数荷，必要条件仍相同。若要求的是一列质量比趋于二，取 $A_-$ 稍大可使左侧窗内的比至多一。没有断言 (3) 内确有满足二倍等式的质量，也没有将 $t_e^\diamond$ 当成相变点。若在同一轨道更换校准参考，则无量纲坐标作常数平移，两个边界相应平移。

## 定标点单极的高度变换

更一般地取[两份相容参数](../diagonal/calibration.md#结论) $A,B$，细格距为 $\epsilon$ 与 $\lambda\epsilon$，物理电荷为 $e$ 与 $e/\sqrt\lambda$。将 $A$ 一列参数 $t_N\to t$ 对应为
$$
        u_{N+k}=(t_N-a_{AB,N})/\lambda^2
             \ \longrightarrow\ u=(t-a_{AB})/\lambda^2 .
$$
其中 $a_{AB,N}$ 用[冻结中心的实际差](../diagonal/crossover.md#相邻的中心)，夹杂趋零的有限体积误差时也用相应的实际差。每层两份裸作用只差常数，闭性换成指定荷后同样。对给定互异的 $\mathbf y$ 和中性荷列表 $\mathbf b$，按对应的选温、偶环面及格距作共同抽取。则
$$
 \begin{aligned}
 \mathcal M^B_{\mathbf b,u}(\lambda\mathbf y;0,h)
    &=\lambda^{-\sum_j\Delta_{b_j}}
        \mathcal M^A_{\mathbf b,t}(\mathbf y;0,\lambda h(\lambda\,\cdot)),\\
              m_b^A(t)&=\lambda m_b^B(u),\qquad
              m_J^A(t)=\lambda m_J^B(u).                          \tag{4}
 \end{aligned}
$$
确实[每点乘法定标](../current/puncture.md#同一份原格族)中的 $c=e^2\epsilon/(4\pi^2)$ 不变，指数自能相同，幂次仅来自 $\epsilon^{-\Delta_{b_j}}$。每张实面穿过测试的对偶边线积分重标为 $\lambda h(\lambda\,\cdot)$，零荷时也是同一变换。故第一行在原格已有等式。用[轴向二点率](packet.md#结论)及[法向磁通的质量支撑](../gauge/spectrum.md#从法向读数取零横动量)即得第二行。未要求两端预先唯一，也不能在一般折点将任意选择的两份不相关极限代入同一式。

取 $B=(e',d)$，$\lambda=a$。此时 $u=4\kappa+(t-t_e^\diamond)/a^2$。若 $s\ge 4\kappa a^2$，则 $u\le0$，参考侧[弱电荷平方反比下界 (3)](rigid.md#结论)中的量为
$$
       \lambda(u)=\sqrt{s/(4\kappa)}/a .
$$
用 (4) 乘回 $a$，得 (1) 的两面估计。上界还用了[荷的加法](addition.md#结论)。因 $a=e^2/(e')^2\le 5 e^2/e_\circ^2$，可先取 $A_-\ge100\kappa/e_\circ^4$，再放大到使 $C e^2/\sqrt s\le1$，得到所需严格分离。参考侧的 $u$ 从任意趋零误差趋近时，可在其上方留固定余量应用同一估计。

## 正端只需统一门槛

在 $e'\in[e_\circ/\sqrt5,e_\circ]$ 时，[单位磁荷平台](../diagonal/platform.md#量词与归一化)可以取同一个有限物理增量门槛 $U>4\kappa$。这里只要求门槛可统一，允许平台的正下界、热力学误差和各层逼近速度依赖 $e'$。具体按其证明作如下选数。

* 固定[两核的几何与守卫](../diagonal/aperture.md#位置和壳)，再取 $B,K'$。在[共同停止高度](../diagonal/reserve.md#共同停止高度)的输入上，所用末层增量参数是 $B$，所有更细层不超过 $B$。标量真空值 $\sqrt{a_h}/e'$ 一致趋零，其中 $a_h=d5^{-h}$。$g_h=e'\sqrt{a_h}$ 与 $\sqrt{a_h}$ 在此闭段可比，$\ell_h=-\log g_h$ 与 $h$ 的比有正的上下界。因此固定的局部类、$g_j\ell_j^C$ 小量条件、锐窗尾和有限物理区域的 $O(a_j^{-3})$ 计数均能统一；[末层守卫的矩](../guard/half.md#结论)从同一紧真空参数及有界的 $1/e'$ 取得。所用参考试探的 $a_j^2/g_j$ 亦一致趋零。
* [大区的孔表和磁通变分](../current/patch.md#非负分解与另外两枚标记)中物理盒宽 $d$ 固定，$n_0=5^h$，$n_0g_h^2=d(e')^2$ 在正紧段。块宽取整、固定 $B$ 下的指数衰减和坏块求和均用该正下界及有限上界。特别在[远处两符号切口](../current/ordered.md#角乘子的可和代价)中，$n_0$ 至多按 $g_h^{-2}$ 增长，且 $g_h^{-1}n_0^{-2}\le C g_h^3$，[壳的拼接](../diagonal/bridge.md#条件和结论)也只要这些有限几何和小量。故使[双核交换](../diagonal/graft.md#结论)的源端概率下界成立的 $h$ 可共同选定。固定 $h$ 后，换元积分及两份作用差的最终常数 $C_h$ 不必再对 $e'$ 一致。
* 于是取 $U>\max\{4\kappa,2Be_\circ^2/a_h\}$。从 $2B(e')^2/a_h$ 到 $U$ 的传递只用[逐层质量序与任意偶周期](../diagonal/platform.md#其余距离和周期)，其中层可微点允许各自选择。故任一固定 $e'$，任意 $u>U$ 的点词极限均有单位荷正平台。可增大 $U$ 使结论也含等号。

取 $A_+\ge 25(U-4\kappa)/e_\circ^4$。若 $t-t_e^\diamond\ge A_+e^4$，则 $u\ge U$，由 (4) 得 $S_1$ 的正平台及 $m_1=0$。[谱加法](addition.md#结论)给 $m_b=0$，而[磁通上界](flux.md#结论)给 $m_J=0$，完成 (2)。正端未用 $m_b=0$ 推断所有高荷都有零能原子。
