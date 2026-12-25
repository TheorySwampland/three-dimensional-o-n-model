# 任意铁磁外图下的内胞与一根外腿

**研究推导，待复核。** 三维临界最近邻铁磁球面，$N=3,4$，用[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态 $\pi$。在[两块坐标夹逼](../../center-plane/twoblock.md)中用横向涨落估计正边界，得到带幂次速率的内盒比较。与[共同外层比较](../../os/vector/shell.md)相比，这里不付对数，控制内部任意格点的固定阶读数。再用[一根弱腿](../twoplane/weak.md)的有限图交换，将比较传给可以极弱的外腿。不用 W。

## 六面均空出的内盒

写 $Q_L=Q_L(o)$ 为最大范数格盒，$z=s^1+\mathrm i s^2$，$G(x)=\pi(z_0\bar z_x)$，$X_L=\sum_{Q_L(0)}G$。$\mathcal G$ 是任一有限零场铁磁图，包含 $Q_L$，其中的顶点及其相接边均是原格。外面的自旋半径可吸收进耦合。对任一荷表 $P$，记 $C_{\mathcal G}(P)$ 为正腿读 $z$、负腿读 $\bar z$ 的乘积均值，外点腿计实际半径。若 $d$ 枚腿都在 $Q_{L/2}$ 内，允许任意重合，则
$$
  \boxed{\qquad
   |C_{\mathcal G}(P)-C_\pi(P)|\le C d\sqrt{X_L/L^2}
                                  \le C' d L^{-\epsilon/2} .
  \qquad}                                                        \tag{1}
$$
最后一步使用[严格幂增益 (1)](../summable/strict.md)，$\epsilon>0$ 固定。第一步本身也适用于同一温度下任一零场平移不变偶周期极限，用其自身的 $X_L$。特别地，扣完真实桥的余图中，只要盒及相接边未动，就对该图本身成立，无需按历史概率付费。若只知旧桥不入 $Q_L$，改用 $Q_{L-1}$ 即可。

记 $X=s^1$，$Y=s^3$。令 $+$ 为格盒外邻固定第一轴单位向量的边界，$m_i^+(Q_a)$ 为此时 $X_i$ 均值，$m_a=m_o^+(Q_a)$。由[两块的有序测试](../../center-plane/twoblock.md#两个有序测试)，把第一、二轴作为第一块，其余轴作第二块。以第一轴的非负场将所有外点锁定至第一轴，使第二块的 $Y_iY_j$ 均值不增。从原周期图开始锁定，故
$$
          0\le \langle Y_iY_j\rangle_{Q_a,+}
                         \le \pi(Y_iY_j)=G(i-j)/2\qquad(i,j\in Q_a).
$$
取角速度 $u_i\in[0,1]$，在 $Q_{a/2}$ 等于一，内边界为零，邻点差至多 $C/a$。对 $X,Y$ 平面作逐点旋转 $X_i'=-u_iY_i,\ Y_i'=u_iX_i$，以 $S$ 记配分指数的一阶导数。由球面不变性，两次微分配分和一次微分 $\sum_{i\in Q_{a/2}}Y_i$ 的积分分别给出
$$
 \begin{aligned}
   \langle S^2\rangle_{Q_a,+}
      &=\beta_*\sum_{\{i,j\}\subset Q_a,\ i\sim j}
                (u_i-u_j)^2\langle X_iX_j+Y_iY_j\rangle_{Q_a,+}
          \le C a,\\
   \sum_{i\in Q_{a/2}} m_i^+(Q_a)
      &=-\left\langle S\sum_{i\in Q_{a/2}}Y_i\right\rangle_{Q_a,+}
          \le C a^2\sqrt{X_a}.
 \end{aligned}
$$
这里第二行用 Cauchy 及横向上界。第一轴磁化随正边界盒扩大不增，且 $Q_a(o)\subset Q_{2a}(i)$ 对这些 $i$ 均成立，故 $m_{2a}\le C\sqrt{X_a}/a$。取 $a=\lfloor L/4\rfloor$，则 $Q_{2a}(i)\subset Q_L(o)$ 对 $i\in Q_{L/2}(o)$ 成立，因而
$$
            \max_{i\in Q_{L/2}} m_i^+(Q_L)\le C\sqrt{X_L}/L .
$$

任一内荷表取实部，其余虚部在零场均值为零。将外点沿第一轴或第三轴加场至无穷，分别给出该表的上界和下界。这两个边界对 $\mathcal G$ 和对原周期图完全相同。两者差值由[单反射耦合 (1)](../../continuity/mirror.md#单次翻转)至多为 $\sqrt2\sum_{i\in P}m_i^+(Q_L)$，因为每个乘因子的 Lipschitz 常数至多一，重复位置按腿数计。即得 (1)。

## 一根任意外腿的相对量

取 $3/2<\rho<3$，用[二荷纪录](../twoplane/regular.md)的记号
$$
 g_s=G(se_1),\qquad b_s^2=\pi(z_0^2\bar z_{se_1}^2),\qquad
 B(s)=\max_{1\le l\le s}(l/s)^\rho b_l,\qquad m_s=s^3b_s .
$$
固定 $C_0$ 和 $p\ge2$。存在 $\delta>0$，使以下结论在所有充分大的 $s\le L^\delta$ 且 $B(s)\le C_0 b_s$ 时成立。令 $D$ 为边长 $s$ 的胞，$D'\subset Q_{L/2}$ 是包含 $D$、直径至多 $C_2s$ 的胞，$C_2$ 任意固定。**允许 $D'=D$。**令 $f=\mathbf1_{D'}$。在 $\mathcal G$ 上，设 $w$ 为任意非负权，可以依图选择，无需远离 $D'$。用[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)，写 $F_{wt}$ 为质量，$h_i=F_{wi}$，$h(D)=\sum_{i\in D}h_i$，$T_D$ 为在 $D$ 花费的实际时间。则
$$
 \boxed{\begin{aligned}
     \int T_x\,d\mu^{\mathcal G}_{w f}
          &\ge c\, h_x m_s                              &&(x\in D),\\
     \int T_D^j\,d\mu^{\mathcal G}_{w f}
          &\le C\,h(D)m_s^j                             &&(1\le j\le p),\\
     \mu^{\mathcal G}_{w f}\{T_D\ge c m_s\}
          &\ge c\,h(D)                                  &&\text{若 }h(D')\le C_3 h(D).
 \end{aligned}}                                                   \tag{2}
$$
特别地，取 $D'=D$ 保证最后一行的条件自动成立。该行常数允许依赖 $C_3$。前两行也给出不带此条件的
$$
          \int(1-e^{-T_D/m_s})\,d\mu^{\mathcal G}_{w f}
                                     \ \ge\ c h(D) .              \tag{3}
$$
对 $f$ 换成任一在 $D'$ 上介于两个固定正常数之间、外面为零的终窗，结论不变。若大盒由这样的胞平铺，所有放大胞均满足位置条件且重叠有界，则在放大胞总覆盖区的 $h$ 质量不超过原区的固定倍数时，可选一批满足最后一行条件的胞保留至少一半总 $h$ 质量。确实丢失量至多为全部 $h(D')$ 之和除以 $C_3$。

### 局部表的精度

取奇数 $m\ge p$ 使 $m(3-\rho)>3$，例如可取
$$
                   0<\delta<\frac{\epsilon}{100(m+1)} .
$$
由 (1)，凡在 $D'$ 中、次数至多 $4m+8$ 的表，均值绝对误差至多 $O_m(s^{-50(m+1)})$。由 $b_1>0$、纪录和 $b_s\lesssim g_s$，有 $g_s,b_s\gtrsim s^{-3}$。记 $H_{ut}(x)=C_{\mathcal G}(2x-u-t)$。由[同一八分体的一访 (1)](octant.md)及[一访的盒上界 (2)](../twoplane/average.md#结论)，对每个 $x\in D$，
$$
       F_{xf}\asymp X_s,\qquad
          H_{ff}(x)\asymp s^6g_sb_s\asymp X_s m_s .
$$
两式分别至多付 $O(s^3)$、$O(s^6)$ 倍单表误差，故仍有相同常数量级。由[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)，$H$ 在 $\ker F_{x,\cdot}$ 上半负，故 $2H_{wf}(x)F_{xf}\ge h_x H_{ff}(x)$，对 $h_x=0$ 直接用非负性。这给出 (2) 首行，因为 $\int T_x\,d\mu^{\mathcal G}_{wf}=H_{wf}(x)/2$。

### 高矩时不近似外腿

用[一根弱腿的相对矩 (1)、(4)](../twoplane/weak.md)，须核对其中所有原图输入的替换。当前 $\mathcal G$ 不需要有任何反射对称性。含 $w$ 的表始终在 $\mathcal G$ 上交换，不换图。可先取 $w$ 为单点，最后线性相加。

具体地，在[分离标记 (2)](../twoplane/weak.md#从外端交换时保留小比例)中，取胞内 $m$ 个互距及到两端距离至少 $l$ 的标记。辅助距离 $r$、辅助位置 $y_j$、数值
$$
           A=g_r,\quad V=b_{r/64},\quad D_0=\sqrt{g_{\lfloor l/4\rfloor}},
                            \quad U=V D_0/\sqrt A
$$
全用 $\pi$ 决定，$r,l\le s$。只在 $l$ 足够大时用此步，舍入规则同原文。$A,V,D_0^2\gtrsim s^{-3}$，$U\gtrsim s^{-9/2}$。故下列原图数值比较全部可以由 (1) 传给 $\mathcal G$。

* $k=(m+1)/2$ 个辅助偶极的共同分母 $\gtrsim A^k$。
* 从 $-w$ 交换后，未带外端的一表上界为 $C_m A U^m$ 或 $C_m D_0^2 U^{m-1}$。
* 带外端一表逐根移去普通腿，只在局部普通二点用 $C A$，在剩下一枚局部二荷和两枚局部普通腿时用 $C A V$。

这些右端都至少为 $c_m s^{-10(m+1)}$。最后一种若 $w$ 仍未移去，原封不动留下 $\mathcal G$ 的 $H_{w y_a}(x_j)$；移去 $w$ 时留下的普通二点正是该图的 $h_{x_a}$。因此同一[分离估计 (2)](../twoplane/weak.md#从外端交换时保留小比例)对 $\mathcal G$ 和它自己的 $h,H$ 成立，$B$ 则仍为 $\pi$ 的包络。

接下来的[分格自洽](../twoplane/weak.md#分格自洽)只需该分离估计、实际时间切口和 $T_E\le |E|$，给出终窗为 $\mathbf1_D$ 时的上界。扩到 $D'$ 时[大胞论证](../twoplane/weak.md#第二端放到固定倍数的大胞)另需 $x\in D$ 处 $\sum_{y\in D} F_{xy}\gtrsim X_s$，仍由 (1) 和原图一个朝胞内的八分体得到；另两项 $F_{xf}$ 及 $H_{ff}(x)$ 已在上面控制。这样得到 (2) 第二行，所有常数均与 $h(D)$ 的绝对大小无关。

最后令 $T=T_D/m_s$。已经有 $\int T\gtrsim h(D)$、$\int T^2\lesssim h(D)$，截去 $T>C$ 的一次矩损失至多 $O(h(D)/C)$，故 (3) 成立。当 $h(D')\le C_3 h(D)$ 时还可截去 $T<c$ 的一次矩，损失至多 $cC_3 h(D)$，即得 (2) 末行。

## 尺度的选择

对每个固定 $2<\rho<3$，可在 $L^\gamma\le s\le L^\delta$ 中同时得到 $\gtrsim\log L$ 个合格二进半径，$\gamma>0$ 充分小。事实上令 $n=\lfloor\delta\log_2 L\rfloor$，$a_j=\rho j+\log_2 b_{2^j}$。由[逐点二荷下界 (1)](../twoplane/current.md#结论)，$a_n\ge(\rho-2-o(1))n$。前 $\lfloor(\rho-2)n/(4\rho)\rfloor$ 项的历史最大值至多 $(\rho-2)n/4$，而轴值不增给每步增量至多 $\rho$。故此后有 $\gtrsim n$ 项刷新纪录，换到全部整数半径时可取 $C_0=2^\rho$。这些位置对所有 $\mathcal G$ 和 $w$ 共用；给定 $p,\rho$ 后，(2) 可对所有合格半径同时使用。对于 $3/2<\rho\le2$，(2) 仍适用于给定的合格半径，这里不声称它们有正下密度。

以上仅要求旧桥不进入这一完整盒，外图可以绕到任意多面。若已给定的是余图上再抽取的条件角图，内点半径也会改变，(1) 及 (2) 不能直接用于该角图。这里也没有把 $s$ 提高到 $L$ 的固定比例。
