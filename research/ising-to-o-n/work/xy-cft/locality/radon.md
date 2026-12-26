# 各向镜奇读数在平行板中的相干度

**研究推导，待复核。** 在三维最近邻零场自由 XY 的磁场极限中，取一个实三分量随机函数 $A(x)$，支在固定有界区，联合可测、模至多一。固定 $C_0\ge1$，位置 $x$ 的读数只用 $B(x,C_0r)$ 内的真场。对每个单位向量 $n$，要求 $n\cdot A(x)$ 在关于过 $x$ 且法向 $n$ 的平面反射下为奇。允许各点用不同模板。任何确定性标量权 $w$，$|w|\le1$，都保持这些性质。下文允许逐块在有限列候选权中选取。无需尺度律、热迹或任意外部条件混合。

## 一组 Hilbert 空间值的板

取一列互不重叠平板，每板一份镜奇向量 $X_j$，在某个实可分 Hilbert 空间内，$\|X_j\|\le C$。将指标分成若干不交组 $B$，每组不超过 $4m$ 个指标，$m\ge1$。组数记为 $b$，每组可取不同空间。令
$$
       Y_B=m^{-1}\sum_{j\in B} X_j,\quad
       V_B=m^{-1}\sum_{j\in B}\|X_j\|^2,\quad
       \eta_B=\frac{\|Y_B\|^2}{V_B+r^4},
                  \qquad 0<r<e^{-2}.
$$
则存在绝对 $c>0$ 及依赖 $C$ 的 $C_1$，使
$$
                  E\exp\Big(c m\sum_B\eta_B\Big)
                                \le (C_1\log(1/r))^b .             \tag{1}
$$

先投影到有限维。给各组独立取标准高斯向量 $G_B$，任意确定的 $d_B>0$，在[逐板自归一 (1)](normalized.md)中取
$B_j=(m d_B)^{-1/2}\langle G_B,X_j\rangle$。对高斯积分，每组留下
$$
  \det(I+16 T_B/d_B)^{-1/2}
   \exp\!\left(\frac{m}{2d_B}
        \langle Y_B,(I+16 T_B/d_B)^{-1}Y_B\rangle\right),
           \qquad T_B=m^{-1}\sum_{j\in B}X_j\otimes X_j .
$$
当 $V_B+r^4\le d_B\le2(V_B+r^4)$ 时，$\operatorname{Tr}T_B=V_B$，该式至少为 $\exp(c m\eta_B-8)$。在 $[r^4,2(4C^2+r^4)]$ 取二倍网格，每个样本及每组都有合适选择。对所有确定选择的非负量求和，上界各用一次 (1) 的自归一估计。即得本页 (1)，再用有限维投影逼近。

## 分层卷积

固定球内光滑实非负核 $\phi$，积分一，$\phi_s=s^{-3}\phi(\cdot/s)$。支撑球取单位球。记 $F=w A$。对 $n\in S^2$ 把投影坐标分成 $I_k=[ks,(k+1)s)$，只取与支撑的单位邻域相交者。对 $y\in n^\perp,\ u\in I_k$ 定义
$$
    X_{k,n,t}(u,y)
       =s\int_{n^\perp}\phi_s((u-t)n+y-z)\,
                                 n\cdot F(tn+z)\,dz .
$$
将 $(u,y)$ 看成 Hilbert 空间 $L^2(du\,dy/s)$ 的变量。则 $X_{k,n,t}$ 范数至多固定常数，只在 $\operatorname{dist}(t,I_k)\le s$ 时非零。它是以 $t$ 为中面的镜奇板读数。置
$$
 \begin{aligned}
      Y_{k,n}&=s^{-1}\int X_{k,n,t}\,dt
                            = n\cdot(F*\phi_s)|_{I_k},\\
      V_{k,n}&=s^{-1}\int\|X_{k,n,t}\|^2\,dt,\qquad
      \eta_{k,n}(w)=\frac{\|Y_{k,n}\|^2}{V_{k,n}+r^4} .
 \end{aligned}                                                     \tag{2}
$$
以下取 $h=4C_0r\le s\le1$。在同一 $n$ 下，对任意指标集合 $J$，每个 $k\in J$ 可选不同的确定性权 $w_k$，则
$$
        E\exp\!\left(\frac{c s}{r}
                 \sum_{k\in J}\eta_{k,n}(w_k)\right)
                           \le (C_2\log(1/r))^{|J|} .              \tag{3}
$$
先取指标同余于某个固定的模六余类。对每个 $k$ 把 $t$ 积分换成步长 $h$ 的网格和，乘 $h$，取均匀随机偏置。所得两份和的偏置均值正是 (2) 的 $Y,V$。映射 $(y,v)\mapsto\|y\|^2/(v+r^4)$ 为凸，故可将 (3) 归给偏置后的网格。此时 $m=s/h$，每组上界 $4m$ 成立，且所有实际使用的板两两不交。应用 (1) 后对偏置积分。最后用 Hölder 合并六类，只损失绝对倍数。此证明同样允许 $X$ 先乘任意确定性有界标量。

## 同时选择一列权

令 $\mathcal W$ 为至多 $H$ 个确定权的集合。对每个方向记
$$
       B_n=\bigcup\{I_k:\max_{w\in\mathcal W}
                                  \eta_{k,n}(w)>\epsilon\}.
$$
取 $\sigma$ 为球面均匀概率。若
$$
       \epsilon s/r\ \ge\ C_3\log(2+H/r),
$$
则
$$
        \boxed{\qquad
            E\exp\!\left(\frac{c'\epsilon}r
                                  \int |B_n|\,d\sigma(n)\right)\le 2 .
                 \qquad}                                          \tag{4}
$$
确实对固定 $n$ 先展开
$\prod_k[1+(e^{c'\epsilon s/r}-1)\mathbf1_{I_k\subset B_n}]$。对选出的 $J$，每个 $k$ 只在该处确实超标时才枚举权，(3) 使贡献至多
$$
       [C_2 H\log(1/r)\exp(-(c-c')\epsilon s/r)]^{|J|}.
$$
取 $c'<c$，增大 $C_3$，用指标数至多 $C/s$ 即得总和至多二。再对方向用 Jensen。所有量可选联合可测版本，例如用可测正交标架表示积分。这里的选择费用只对超标的层支付。

## 全方向的分母

以上分母有一个不涉及概率的上界
$$
           \int\sum_k s V_{k,n}\,d\sigma(n)
                \le C\int_{\mathbb R^3}
                         \frac{|\widehat F(\xi)|^2}{1+s^2|\xi|^2}\,d\xi .
                                                                    \tag{5}
$$
对切向变量用 Plancherel。每个固定 $u-t$ 的切向卷积核 $s\phi_s$ 的乘子至多
$C(1+s|\xi_\perp|)^{-2}$，只在 $|u-t|\le s$ 贡献。对 $u$ 取 $du/s$，对 $t$ 取 $dt$，再沿法向用 Plancherel。固定 $\xi$，方向平均的
$(1+s|\xi_\perp|)^{-4}$ 至多 $C/(1+s^2|\xi|^2)$，因两端极帽的面积作角半径的平方。这给 (5)。
