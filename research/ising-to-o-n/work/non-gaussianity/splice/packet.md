# 未动盒内任意一批磁窗的方差下界

**研究推导，待复核。** 在真实首达以后的余图上，整盒磁方差可以下界一批小窗的初图方差之和，主项常数为一。对任意指定的正向量，各小窗对该向量的响应若低于自己的初图方差所给的对角项，归一亏损的平方和至多是盒长乘对数平方。此处没有对后段的远端归一二点直接作比较。

## 设置及结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)取[指定周期极限态](../../continuity/sphere.md)，记为 $\pi$。对非负窗 $u,v$，用单根实轴 $X$ 记
$$
    V(u,v)=\pi(X_u X_v),\qquad X_u=\sum_i u_i X_i .
$$
另取零场铁磁球面图 $\lambda$，在 $Q_{3L}$ 与原格相同，$L\ge2$，其余耦合和格点半径可以改变，用实际半径读端点，记其二点为 $V_\lambda$。先取有限图，亦可取此类图的局部极限。给任意有限组非负窗 $w_j$ 支在 $Q_L$，置 $w=\sum_j w_j,\ \xi_j=V(w_j,w_j)$。允许交叠。则
$$
  \boxed{\qquad
      V_\lambda(w,w)\ge
          \sum_j\xi_j-C\sqrt L\log(2+L)
                            \left(\sum_j\xi_j^2\right)^{1/2}.
       \qquad}                                                      \tag{1}
$$
若将 $V$ 和 $V_\lambda$ 同时换成平面 $z,\bar z$ 的核，结论相同。常数与窗数及所有外部改动无关。特别在[真实首达以后](../continuation/first.md#结论)，只要 $Q_{3L}$ 位于前方未动侧，就可对每份实际前缀单独使用 (1)。不需要 W。

另外设各 $u_j$ 已按 $V(u_j,u_j)=1$ 归一。令
$$
          A_{ij}=V_\lambda(u_i,u_j),\qquad a_i>0 .
$$
则
$$
       \boxed{\quad \sum_i\left(1-\frac{(Aa)_i}{a_i}\right)_+^2
                                 \le C L\log^2(2+L).\quad}           \tag{2}
$$
例如可取 $a_i=V_\lambda(y,u_i)>0$，$y$ 为实际入点，逐图放入。若有零项也可先加常数再取限。对任意 $b_i\ge0$，由 (1) 应用于 $w_i=b_i u_i$ 和 $A$ 的逐项非负性，
$$
      \sum_i b_i^2-C\sqrt L\log(2+L)\sqrt{\sum_i b_i^4}
          \le b^\mathsf T A b\le\sum_i b_i^2 (Aa)_i/a_i .
$$
最后一步将 $b_i b_j$ 界为 $(b_i^2 a_j/a_i+b_j^2a_i/a_j)/2$。取 $b_i^2$ 为 (2) 中的正部即得结论。

## 一根轴上的叠加

对任意有限非负窗组和 $s\ge0$，
$$
    \log\pi(e^{sX_w})\ge
               \tfrac12 s^2\sum_j\xi_j-\tfrac38 s^4\sum_j\xi_j^2 .
                                                                    \tag{3}
$$
先用零场周期盒。固定所有自旋除 $X$ 外的坐标，剩余为零场 Ising 符号，振幅固定。以 $\nu$ 记其条件律。由正关联，递增函数 $e^{s X_{w_j}}$ 的乘积均值至少为各均值的乘积。再用指数的 Jensen 不等式，得
$$
 \log\pi(e^{sX_w})
   \ge\sum_j\pi\big(\log\nu(e^{sX_{w_j}})\big)
   \ge\sum_j\pi\left(\log(1+\tfrac12s^2\nu(X_{w_j}^2))\right).
$$
第二步用符号反演。对 $u\ge0$ 用 $\log(1+u)\ge u-u^2/2$，再用条件 Jensen 和[零场磁四阶矩界](../../continuity/response-volume.md) $\pi(X_{w_j}^4)\le3\xi_j^2$。有限盒上先使用实际二点，再送周期热力学极限，得到 (3)。

## 内外压强差

写 $P_\lambda(h)=\log\lambda(e^{X_h})$。对非负窗 $h$ 支在 $Q_L$ 且 $\|h\|_\infty\le C_0 L^2$，有
$$
         |P_\lambda(h)-P_\pi(h)|\lesssim_{C_0} L\log^2(2+L).          \tag{4}
$$
这是[内外压强比较 (3)](../../uniform-phase-diagram/center/shell.md#任意深内磁窗)的有限图证明。说明对窗高的调整。在 $Q_{2L}$ 表层加 $t$ 倍单位轴场，内窗用 $s h$，$0<s\le1,\ 0<t\le L^4$。该文的旋转及行和界给
$$
    |st\,\partial_s\partial_t P|
           \lesssim\min\{L,\ s\|h\|_1,\ t L^2\}.
$$
此处 $\|h\|_1\lesssim_{C_0} L^5$，按 $ds\,dt/(st)$ 积分仍为 $O_{C_0}(L\log^2(2+L))$。在 $t=L^4$ 时表层到场方向的期望弦长逐点 $O(L^{-2})$，因表层不与内窗重叠，给定其余点后该处只有有界邻场扰动。将表层全固定到同一方向，内窗的对数增压只差 $O(1)$。两图固定以后内窗完全相同。先比较到大周期盒再取限即得 (4)。外面任意半径只改边强，内三倍盒上的旋转及表层估计均未碰到这些边。

## 选择强度

记 $S=\sum_j\xi_j$，$T=\sum_j\xi_j^2$。只须考虑 $0<V_\lambda(w,w)<S$。由非负二点及单位半径对角项，
$$
      \|w\|_2^2\le N V_\lambda(w,w)<NS,\qquad
       \sum_j\sqrt{\xi_j}\le\|w\|_1\lesssim L^{3/2}\sqrt S .
$$
Hölder 给 $S^3\le(\sum_j\sqrt{\xi_j})^2 T$，从而 $S^2\lesssim L^3 T$。取
$$
                     s^4=L\log^2(2+L)/T ,
$$
则 $(s\|w\|_\infty)^4\lesssim L^4\log^2(2+L)$，可以对 $s w$ 用 (4)。另一方面由同轴磁窗的次高斯界，$P_\lambda(s w)\le s^2V_\lambda(w,w)/2$。合并 (3)、(4)，除以 $s^2/2$ 即得 (1)。

## 整盒的一个后果

写 $X_r^{\rm sum}=\sum_{Q_r}V(0,x)$。取边长可比于 $r$ 的不交小立方体铺入 $Q_L$，$w_j$ 为各自的指标。每个 $\xi_j$ 都可取至少 $c r^3 X_r^{\rm sum}$，只须使小盒边长大于 $4r$。对
$1\le r\le c_0 L^{2/3}\log^{-2/3}(2+L)$，$c_0$ 充分小，窗数至少为 (1) 误差系数平方的四倍。因此
$$
             V_\lambda(\mathbf1_{Q_L},\mathbf1_{Q_L})
                         \gtrsim L^3 X_r^{\rm sum}.                 \tag{5}
$$
即使给定全部首段，此处的 $\lambda$ 仍可取当前未归一余图所用的零场自旋概率。该式把下界放在一批盒内端点上，不能直接把其中一个端指定为首达点。
