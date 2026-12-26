# 键能对磁腿在二荷单位下没有首项

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$，采用[中性偶严格谱隙](gap.md)的 W、C、H 和 $B_J>0$，另设磁应力系数 $B>0$。写
$$
       G(i,j)=E z_i\bar z_j,\qquad a_R^2=G(0,R e_1),\qquad
       b_R^2=E z_0^2\bar z_{R e_1}^2,\qquad
       y=D_2,\quad h=\Delta.
$$
令 $F$ 为只读固定有限盒内原角、绝对值至多一、在共同内部 $O(2)$ 下不变的实 Borel 读数，可随 $R$ 改变。对任何固定数目的普通磁腿 $z_{i_j}^{\pm1}$，各点和原点在 $1/R$ 单位下处于分离紧集，则
$$
    \boxed{\qquad
       \operatorname{Cov}\!\left(F,\prod_{j=1}^k z_{i_j}^{\pm1}\right)
                         =o(b_R a_R^k).
         \qquad}                                                    \tag{1}
$$
小量在该类读数上统一，也适于任意固定阶的物理位置差商。若 $F=s_0\cdot s_e$ 为最近邻键能，则正是该键的一阶热响应。对 $O(R^3)$ 条键各给 $O(1/(R^3 b_R))$ 的温度变化速率，在与这些键有固定宏观间隙的磁点词上，一阶总响应在普通磁单位下趋零。这里仅估计一阶导数。

## 一张镜面与整盒

用[单镜传递](../screen/crossbox.md)的记号。$m_L(X)$ 是半径 $L$ 壳预测在自由 $Q_{4L}$ 中的一阶绝对矩，$t_L(X)$ 是全格自由态上一张距原点 $L$ 的格轴镜面的反射范数。置 $X=F-EF$。则对充分大的 $L$，
$$
                  t_L(X)\lesssim b_L,\qquad m_L(X)\lesssim b_L.
                                                                    \tag{2}
$$
确实用[固定局部表的二荷支配 (1)](../channel/quadrupole.md#固定局部表的同时反号偶部由真二荷控制)于该盒及其镜像，得第一式。用[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)，取指数大于 $y$，$b$ 的正规变化即给第二式。

在任一子列，$X/b_R$ 满足[局部预测次数](../stress/visitor.md) $y$，即每一固定小半径比例 $u>0$ 的 $m_{\lfloor uR\rfloor}$ 上极限至多 $C u^{-y}$。按[可见有限能带](../stress/energy.md#谱截断)，任一共同聚点中，此插入对全部分离磁词的配对由磁场径向空间能量不超过 $y$ 的向量给出。该向量是内部单态，由中心化与真空正交。因此[严格谱隙 (1)](gap.md#双副本的实投影排除中性偶标量与二荷同能)迫使它为零。由于[全部分离核的解析紧性](../stress/visitor.md#混合分离核)，这就得到 (1) 及所述一致性。这里没有把 $t_R(X)/b_R$ 的极限认成该向量的范数。

## 任意中间宽度的偶极

令 $F=\Re(z_0\bar z_u)$，$s=1\vee |u|_\infty=o(R)$，$d_s=b_s/a_s^2$。则
$$
    \boxed{\qquad
       \operatorname{Cov}\!\left(F,\prod_{j=1}^k z_{i_j}^{\pm1}\right)
                         =o((b_R/d_s) a_R^k).
         \qquad}                                                    \tag{3}
$$

确实，先有 $m_{32s}(X)\lesssim a_s^2$。若 $u=0$ 平凡；否则在两点各取半径为 $s$ 小固定倍数的互离小盒，给定其外全部角后用[一荷边界估计](../crown.md)，对两点条件均值之积及原均值均得该界。又当 $L\ge64s$ 时，
$$
      t_L(X)^2
        \le \tfrac12 C(0+u-\vartheta 0-\vartheta u)
        \lesssim b_L^2/d_s^2 .
$$
第一式为[能量与同号四点 (1)](../../embedding/energy.md#精确比较)，$\vartheta$ 为相应镜像；第二式在[双窄团上界 (3)](history.md#结论)取两端均宽 $s$。单镜传递给 $m_L(X)\lesssim b_L/d_s$。现在对 $d_s X/b_R$ 重复 (2) 以后的证明即得 (3)。这里 $s$ 从一到任意相对于 $R$ 趋零的宽度都允许，不要求先送宽度到无穷。

相应的四点公式有显式常数。令 $E_{ij}=s_i\cdot s_j$。对两枚普通腿 $i,j$ 保持分离，且 $u\ne0$，
$$
 (E X_0 X_u)(E Y_i Y_j)-E[X_0X_uY_iY_j]
              =\left(\tfrac18+o(1)\right) C(0+u-i-j),
$$
其中 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，$E$ 表期望。由所引能量公式，左边恰是右侧首项减 $\operatorname{Cov}(E_{0u},E_{ij})/4$。同号四点为 $\asymp b_R a_R^2/d_s$，由[固定词振幅](fixed.md)、[中间宽度 (5)](mesoscopic.md#外端条件)及共形三点得到，故误差由 (3) 吸收。

## 齐次场和任意同向弱场

取格点 $x=0$ 及其一枚近邻 $e$，$K_H(x,e)=E_H\sin\theta_x\sin\theta_e$，$M_H(x,e)=E_H z_x z_e$。对任意固定 $T<\infty$，令
$$
             0\le H_i\le T h_R,\qquad h_R=(R^3a_R)^{-1}.
$$
允许齐次场或任意不齐次表，用非负有限场向上穷竭。则
$$
    \boxed{\quad
       0\le E_H E_{xe}-E E_{xe}=o_T(b_R),\qquad
       2(K_0-K_H)(x,e)=M_H(x,e)+o_T(b_R).
    \quad}                                                         \tag{4}
$$
当 $H\asymp h_R$ 齐次时，第二式右端主项是 $\asymp b_R$，见[正场同号点裂](../amplitude/split.md#结论)。在这个意义下，横向下降的首项被同号荷精确补回。

先限于 $H$ 支在 $\delta R\le |i|\le L R$，$0<\delta<1/100$，$L>4$ 固定。将 $\exp(\sum H_i\cos\theta_i)$ 展开，分母至少一。对任一中性磁词 $P$ 的协方差，用[整组反向](../stress/ring.md#保留真实配对)，只须控制 $x,e$ 两枚腿都连接到 $P$ 的实际配对。反转其中一条，先抽出这一组，得到上界
$$
 C\sum_{i,j\in P} C(x+e-i-j)
             \sum_{\pi\ {\rm 配对}\ P\setminus\{i,j\}}
                                    \prod_{kl\in\pi} G(k,l) .
$$
第一项至多 $C_{\delta,L} b_R a_R^2$，允许两标号同点。确实经[一步换位](../../embedding/energy.md#有界电荷的局部换位)可将 $e$ 换到 $x$，再用[一枚远端 (2)](../../large-charge/onefar.md#结论)。其余乘积在各格腿按 $R^{-3}$ 平均、每腿除 $a_R$ 后，对全部小对角带一致可积。因配对互不重叠，每边只须用 $G(k,l)/a_R^2\le C_L(R/(1+|k-l|))^b$，$q<b<3$。逐阶删去对角带后用 (1)，该阶除以 $b_R$ 趋零。总次为 $2m$ 时配对和标号数至多 $(2m)^2(2m-3)!!$，乘 $C_{\delta,L,T}^{2m}/(2m)!$ 可和，故 (4) 在环内场成立。

任意增加一组同向场时，点积增量在零和 $M_H(x,e)$ 的相应增量之间，因为
$$
           E_H E_{xe}=2K_H(x,e)+M_H(x,e),
$$
点积由 Ginibre 单调，而横向核随场不增。故从临时环恢复全部场只需控制 $M_H$ 的截断误差。

先删去 $|j|<\delta R$ 的全部场，误差至多
$$
  C_T h_R
  \sum_{|j|<\delta R}
       \left[ C_{H_{\rm out}}(x+e-j)
                + h_R \sum_{|k|\le R} C(x+e-j-k)\right] ,          \tag{5}
$$
其中 $H_{\rm out}=H\mathbf1_{Q_R^c}$，$C_H(P)=E_H z^P$。按[两枚明腿实际配偶](../crown.md#正场中的实际配对)，若它们都未接至删去的场端，撤去这些场只放大该部分。否则指定接到 $j$ 的一枚。另一端若在 $Q_R$ 外，将 $j$ 改为普通标签后移去 $Q_R$ 内其余场，放开余下指定配对即给第一项；另一端若在 $Q_R$ 内，指定它为 $k$ 后可把场全撤去。

令 $r=1\vee |j|$。第一项经一步换位和[外场的近二荷 (1)](../amplitude/face.md#任意外场的六个半空间与二荷上界)，至多 $C a_R b_r$。其中可取该页的 $s$ 为 $R$ 的充分小固定倍，因 H 给 $w\lesssim a_R$；要求 $\delta$ 更小。第二项同样至多 $C a_R b_r$，因一步换位与远端估计给
$$
        \sum_{|k|\le R} C(x+e-j-k)
                \lesssim \sum_{t\le r} t^3 g_r b_t+
                         \sum_{r\le t\le 2R} t^3 g_t b_r
                \lesssim R^3 g_R b_r ,
$$
$t$ 取二进半径。由 $y<3$，(5) 为 $O_T(\delta^\eta b_R)$，某个 $\eta>0$。

在已开孔的图上，给定 $Q_{\lfloor\delta R/2\rfloor}$ 的壳，$z_x z_e$ 的条件均值模至多 $C b_{\lfloor\delta R\rfloor}$。事实上用全正比较、一步换位和二荷边界界即可。去掉 $Q_{LR}$ 外的场只改变该壳的边缘，按[带场尾的总变差](cover.md#去掉暂时的限制)，代价至多 $C L^{-\theta}$，某个 $\theta>0$。因此对固定 $\delta$，这一项除以 $b_R$ 后的上极限随 $L\to\infty$ 消失。最后令 $\delta\downarrow0$ 得 (4)。
