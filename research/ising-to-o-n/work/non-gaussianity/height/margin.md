# 完整区外任意改动后的内窗四点亏损是二次小量

**研究推导，待复核。** 三维临界自由 XY。$G$ 为全格点积核，$X_s=\sum_{Q_s}G$，$g_s=G(se_1)$，$b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle$，$m_s=s^3 b_s$。假设 W，即方差定标的普通磁场全部极限四点均满足 Wick 分解。用非负光滑紧支非零磁窗 $f$，置
$$
                M_f=\sum_x f_x z_x,\qquad
       f_x=c_s f((x-o)/s),\qquad \langle |M_f|^2\rangle_\infty=1.
$$
于是 $c_s\asymp(s^3 X_s)^{-1/2}$，固定的平移中心 $o$ 可随图改变。点可另有半径，边上乘两端半径，每根外腿也另乘所在点半径，删链时用[绝对时间](../interior/damping.md)。记 $F_{xy}$ 为相应二点，$F_{ff}=\langle |M_f|^2\rangle$。图 $\mathcal J$ 在 $o+Q_{Ls}$ 内不动，外部任意减弱，允许直接只取有限图。下式先固定充分大的 $L$ 再使 $s\to\infty$，上极限一致于这些图。

$$
 \boxed{\quad
      \limsup_s(1-F_{ff})\ \lesssim_f L^{-1},
       \qquad
       \limsup_s d_f(\mathcal J)
          :=\limsup_s\left(1-\frac{\langle |M_f|^4\rangle}
                                      {2F_{ff}^2}\right)
                \lesssim_f L^{-2} .
 \quad}                                                               \tag{1}
$$
无需假设 $X$ 的全尺度正幂下增长。重点是第二个幂比只比较两条近链得到的幂大一倍。

## 用许多条同窗链

以全格值为单位，固定 $k$ 对相同的正、负磁标签，指定配对。全格普通链组的质量为 $\langle |M_f|^{2k}\rangle_\infty/k!\to1$。可由[零点交错与无重复抽样](../../large-charge/uniformtilt.md#保留两侧的交错)取无固定标签得到，因为 $d_f(\infty)\to0$。这一点只使用 W 及固定窗。用[六个远面的二点上界](../mirror/window.md#穿过窗口与绕开窗口)，一条近链离开完整区的质量至多
$$
              C g_{\lfloor Ls/2\rfloor}\Big(\sum f_x\Big)^2
                   \le C_f/L .
$$
最后用 $g_d\lesssim X_d/d^3$ 和[滑动红外](../../infrared/scale.md)的 $X_d/X_s\lesssim(d/s)^2$。对组内任意一条可先读该链，其余链质量至多一，故 $k$ 条的总出界代价至多 $C_f k/L$。留在完整区内的任一组给定路径及其实际时间在改图的权不减，因步权不动而配分比不减，见[多链比较](../interior/polynomial.md#未带外端的系数与点态控制)。可全程在有限图比较，辅助全格图先送自由穷竭。$k=1$ 得首式，且
$$
           \liminf_s\frac{\langle|M_f|^{2k}\rangle_{\mathcal J}}
                              {k! (F_{ff})^k}
                                    \ge 1-C_f k/L .                 \tag{2}
$$
分母用了改图方差不超过一。

## 碰撞的二次矩

对于归一化到方差一的任意改图磁窗，按所引零点乘积近似，取有限个非负数 $\lambda_i$，总和归一为一。$d_f$ 是 $\sum_i\lambda_i^2$ 的极限，(2) 中的归一化矩是用此概率抽 $k$ 次互不重复的概率的极限。令 $Y$ 为相同结果的无序抽样对数，$d=\sum\lambda_i^2$。则
$$
       \mathbb EY=\tbinom k2 d,\qquad
       \mathbb E Y^2\le C(k^2d+k^3 d^{3/2}+k^4 d^2).
$$
两对共一位置用 $\sum\lambda_i^3\le d^{3/2}$，其余直接计数。故 $k\ge2$ 且 $k^2 d\ge1$ 时，$\Pr(Y>0)\ge c_0>0$。取 $k=\lfloor c_1 L\rfloor$ 使 $C_f k/L<c_0/2$，先固定这个 $k$ 再取 (2)，即得 (1)。此处不使用随格距变化的高阶 Wick 一致性。

## 删掉任意弱外腿以后的局部探针

下文再假设无纯接触子列，以使用[两荷区间界](../clock/dipole.md#格点输入)。取 $w$ 在完整区外，端点仍是 $f$。在 $\mathcal J$ 上用 $w\to f$ 的实际桥，读完后记半径为 $p$，也可取任一更早的停止。$U^p_x(f,f)$ 为带端点半径的 $\langle z_x^2\bar M_f^2\rangle$，$U_x$ 指读桥以前。记 $D$ 为中心 $o$ 附近边长 $O(s)$ 的盒。若 $F_{wf}>0$，用 $F_{wf}$ 归一为概率 $\mathbb P_{wf}$。对任意固定 $0<\gamma<1$，
$$
 \boxed{\quad
 \limsup_s\mathbb E_{wf}\!\left[
       F_{ff}-F^p_{ff}+
       \frac1{m_s}\sum_{x\in D}
                   \big(U_x(f,f)-U_x^p(f,f)\big)\right]
                                   \lesssim_{f,D,\gamma} L^{-\gamma}.
 \quad}                                                               \tag{3}
$$
$F_{wf}$ 可任意小。第一项可直接取 $\gamma=1$。

用[固定一荷 (1)](../../large-charge/uniformtilt.md#有限图估计)将同一图中 $w\to f$ 与 $f\to f$ 两条指定链的总质量从下界到
$(1-\sqrt{d_f(\mathcal J)}) F_{wf} F_{ff}$。这给第一项。第二项如[停后探针恢复](../interior/renewal.md#任意停止以后的一枚标记)，先读 $f\to f$，把剩余的 $w\to f$ 质量除以初值，得 $[0,1]$ 中的相对权。其平均损失至多 $F_{ff}\sqrt{d_f(\mathcal J)}$，按未再归一的近链测度。乘近链的 $T_D/m_s$ 后用 Hölder，其任意固定阶矩有界，见[两枚内端的分格矩](../branch/cumulant.md#去掉符号结论的几何限制)。在改图上也可先用两枚同号近端的奇次时间切口，按 Ginibre 把正的分离项放大到全格，再作同一分格递推。由[区间比较](../clock/dipole.md#格点输入)，全格 $b_l/b_s\lesssim(s/l)^\rho$ 于某个 $\rho<3$，故所需的尺度条件成立。这给 $O(L^{-\gamma})$。先读 $w\to f$ 再在近链上标记一次即得 (3)，因近链使用的实际时间是读完外链以后按剩余半径换回的绝对时间。损失逐点非负且在延长前缀时不减。

若从 $\mathcal J$ 的未读状态与全格比较，上述第一项的确定性损失至多 $C_f/L$；第二项只要求计数和时也至多 $C_\gamma L^{-\gamma}$。确实保留全格近链未离开完整区的部分，用出界质量和近链的任意阶时间矩即可。时间矩也可先在全格的大自由盒上使用上述分格界再送穷竭，分格用的几何不随 $L$ 改变。
