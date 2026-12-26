# 宽纪录上给定任意整批桥的时间切口

**研究推导，待复核。** 把[符号轴下给其他桥](../overlap/guest.md)和[共用带场圆周](../duplicate/angle.md)合用。在取角图平均以前固定全部辅助桥。只将非负的纯横标记费用放回原图，因而不必在已经扣过的随机图上另作纪录假设。

## 结论

用三维零场最近邻单位球面，任意固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取[该温度的周期热力学极限](../../continuity/sphere.md)，再送格距。假设 W，取[磁链共同子列](../tensor/apply.md#结论)，$3/2<\rho<2$ 为宽纪录指数。取 $k$ 条普通指定桥，所有端窗固定、非负、光滑紧支。保留整批桥的格步和实际时间 $\Gamma$，其未归一测度记为 $\Pi_k$，已扣过的余平方半径为 $q$。在此图上读一条主桥。沿用[同一带场角图的单位](../duplicate/angle.md#结论)。则对固定光滑紧支体窗 $w,h,\phi,\psi$，$w\ge0$，
$$
 \boxed{\begin{aligned}
  &\int d\Pi_k\int d\mu^q_{w,h}\int_{0<s<u<T}
                      J_s\phi(I_s)\psi(I_u)\,ds\,du\\
  &\qquad=\alpha\int d\Pi_k\int d\mu^q_{w,\psi p_h}
                       \int_0^T J_s\phi(I_s)\,ds+o(1).
 \end{aligned}}                                                       \tag{1}
$$
误差对 $|J_s|\le1$ 一致，允许读取 $\Gamma$、主桥到 $s$ 的微观前缀及独立随机数，不先读主桥终点或剩余停留。$p_h=G*h$。

因此[任意真停时的可见续路 (1)、(5)](../duplicate/visible.md#结论)仍成立，允许停法和报告读入 $\Gamma$。给定整批桥，主桥可见坐标的弱极限在一次均值中为无条件参考测度。此处的测试在起终点、时长及时空占用的拓扑上有界连续。可保留一枚真起点，见末节。

## 在余图作两次平均

固定光滑非负窗 $F$ 盖住全部辅助桥端窗。先令所有这些端窗等于 $F$，实际权比并入 $J_s$。由线性可取 $h\ge F+w$，$\phi,\psi\ge0$。纵场取 $\lambda Y(h)$，以 $P_q$ 为相对零场磁配分。写
$$
               d\Pi_k^\lambda=d\Pi_k\,P_q/P_{\mathbf1},\qquad
               \overline A=\int A_q\,d\Pi_k^\lambda.
$$
余图上加同一纵场。对每份图 $q$，照[同一角图 (2) 至 (5)](../duplicate/angle.md#两处用同一平面)定义 $U_J,P_\psi,W_\psi$ 和 $D_{ij},B_{ij},C_{ij}$。$P_\psi$ 是横向读数，与磁配分用下标区分。这里 $X,Y,Z$ 是三根乘 $\sqrt2$ 的轴，$B_{ij}=\langle X_i Z_i X_j Z_j\rangle_{q,\lambda}$。逐表有
$$
      0\le \overline C_{ij}-\overline D_{ij}
            \le \lambda^{-1}\sqrt{2\overline D_{ij}\,\overline B_{ij}} ,
                                                                     \tag{2}
$$
先用图上的双角比较再对 $\Pi_k^\lambda$ 用 Cauchy。逐表取角平均及乘 $J_s$ 的换窗误差由同一非负差上控。

说明 (2) 的求和。把横向乘积 $X_i Z_i$ 在同一图内旋转为 $D_i^0=(X_i^2-Z_i^2)/2$，得
$$
    0\le\overline B_{ij}
      \le\frac{1}{(2k-1)!!}
            \langle X(F)^{2k}D_i^0D_j^0\rangle_{\mathbf1,\lambda}.
                                                                     \tag{3}
$$
右侧只留 $2k$ 枚磁腿内部成对且不携带标记，就给出左侧。其它配对中携带标记的开线只能在正号轴 $X$ 上。标记闭圈在奇次时消失、偶次时非负。配分比逐桥消去，故允许 $q$ 极不均匀。$k=0$ 时双阶乘取一。

在任一紧盒内按 $1\vee |i-j|_\infty\asymp r R$ 取一档，$R^{-1}\le r\le1$。对每个充分大的固定整数 $n$ 有
$$
 \begin{aligned}
       m_R^{-2}\sum \overline B_{ij}&\lesssim_{\lambda,k} r^{3-2\rho},\\
       m_R^{-2}\sum \overline D_{ij}&\lesssim_{\lambda,k,n} r^{3-\rho-3/n}.
 \end{aligned}                                                       \tag{4}
$$
第一行用[分离上界 (2)](../offdiagonal/window.md#结论)，同点用自旋有界和固定阶磁矩。第二行将 $\overline D_{ij}$ 还原为同一 $h\to h$ 主桥上有序两次时间的密度，另有 $k$ 条 $F\to F$ 桥。端窗全放大到 $h$，用[紧盒与小胞时间 (2)、(5)](../offdiagonal/separate.md#真实时间的高阶界)控制总时间乘最大胞时间。

每一档固定后取格距上极限，两行的常数都可与 $\lambda$ 无关。第一行用[带场分离公式](../offdiagonal/window.md#实场与格距极限)，纵向普通腿只能两两配对，归一后与零场相同。第二行用[末图实场集中](../saturation/center.md#结论)还原到零场的联合桥，时间高矩允许撤场。按档作 Cauchy，取 $3-\tfrac32\rho-3/(2n)>0$，先以固定 $\lambda$ 的 (4) 舍去底部小档，再对格距上极限求和。故在 (2) 中两位置经 $m_R^{-2}$ 和任意两枚固定窗求和，右侧上极限为 $O_k(\lambda^{-1})$。

## 撤场和续路

写 $M=G(F,F)^k$。在[同一角图的撤场计算](../duplicate/angle.md#撤场)中，$D(\psi,\psi)$、$\langle P_\psi X(\psi p_h)\rangle$、$\langle X(\psi p_h)^2\rangle$ 依次为主桥的两次、一次、零次时间。对 $\Pi_k^\lambda$ 平均后各项的极限都比无辅助桥时多同一个因子 $M$。确实先以末图实场集中撤去全部场，再用[零场全程占用 (1)](../saturation/zero.md#宽纪录)和辅助桥总质量极限。故 $\lambda\ge1$ 时
$$
    \limsup_R\overline{\langle |W_\psi|^2\rangle}
                    \lesssim_k \lambda^{-1},\qquad
    \limsup_R\overline{\langle |U_J|^2\rangle}
                    \lesssim_k 1 .
$$

对乘积误差在余图及辅助桥上一起作 Cauchy，(2) 给另一项误差，两项上极限总计 $O_k(\lambda^{-1/2})$。所余两主项都是真实桥上至多两次时间乘以筛选，场只在扣完主桥和辅助桥的末图，故可用[已走路径的总变差](../saturation/zero.md#用已走路径的总变差)撤去。送 $\lambda\to\infty$ 即得 (1)。

由[保留辅助桥的续路推导](../overlap/guest.md#去场和停法)，(1) 给出任意停法的条件式。具体地，在 $s$ 以前可加入辅助桥的任意有界测试，所以从第一枚标记递推的每一步都带同一份报告。主桥的全程边缘由先读主桥再用[弱腿末图](../unmarked/extra/weak.md#结论)积掉其余桥，仍为原单桥乘常数的总变差小扰动。这保证紧性和两端没有瞬时远游。取时间零停止，报告辅助桥上的任意筛选。给定这份筛选后主桥起点的质量也正确，由 (1) 以外的[末图磁矩](../saturation/center.md#结论)直接得到。对给定有界连续测试取条件积分误差的符号作筛选，即得所说的一次均值结论。

只将一枚起窗换成 $\delta_{x_R}/\sqrt{g_R}$，$x_R/R\to x$ 时也成立。用[共同平移](../overlap/level.md#平移给出的整条路)，按平移后的起点还原所有其它窗和停法。平移后的其它端窗全部受固定大窗控制。可对平移参数作有限网近似，实际位置及辅助桥资料仍按准确平移量读，放进 $J_s$ 即可。各窗的近似误差用紧盒时间高矩支付。若原来是真终点，可先反读再用起点结论，此时停法也按反读方向。
