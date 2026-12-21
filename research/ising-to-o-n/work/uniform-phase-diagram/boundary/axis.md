# 一根无场轴与两份任意实场的比较

取 $2\le N<\infty$，每点写 $s_i=Y_i e+V_i$，$e$ 是同一根固定单位轴，$V_i\in E=e^\perp$。下文给出[半圆插值](../../ising-ii/semicircle.md)在余维一的版本，并将它用于外部图任意、内部场只加在有限盒里的情形。[质量判据](gap.md)将用到这一步。以下为研究推导，待复核。

## 两份实场

在有限图上，考虑单位球面乘积先验及作用

$$
 \sum_{ij}\left[J_{ij}Y_iY_j+V_i^{\mathsf T}L_{ij}V_j\right]
       +\sum_i\left[H_i\cdot V_i-V_i^{\mathsf T}A_i V_i\right],
 \qquad J_{ij}\ge\|L_{ij}\|_{\mathrm{op}},\quad A_i\succeq0 .
$$

每边定向计一次，矩阵和场都实。令 $m_i(H)=\langle V_i\rangle_H$，$K_H(i,j)=\langle Y_iY_j\rangle_H\ge0$。非负性来自给定全部 $V$ 后的零场铁磁符号。对 $E$ 中任意两份场表有

$$
 \boxed{\quad
 |m_i(H')-m_i(H)|
    \le \sum_j |H'_j-H_j|\sqrt{K_H(i,j)K_{H'}(i,j)} .
 \quad}                                                               \tag{1}
$$

所有 $N-1$ 个可见坐标允许同时使用。不同点的改场方向可以不同。直接沿场线积分[最后一轴的协方差估计](../../continuity/last-axis.md)只得到沿途横核，(1) 只读两端。图中还允许一些点本身为两值自旋 $\pm e$，这是令其 $A_i=aI$ 后送 $a\to\infty$ 的极限。

**锥中的微分。** 暂时加 $\sum_i y_iY_i$，$y_i>0$。记 $M_i=\langle s_i\rangle$，$u_i=e\cdot M_i$，有 $u_i>0$，可条件于 $V$ 用带正场的符号展开。对任意实场曲线都成立

$$
       \frac{|M_i'|}{u_i}\le
           \max_j\frac{\sqrt{(y'_j)^2+|H'_j|^2}}{y_j} .                \tag{2}
$$

用复变量 $(z_{j0},z_j)$ 使场为 $(-\mathrm i z_{j0},z_j)$。[实图的锥定理](../../continuity/cone-source.md#实铁磁图)给出在 $\operatorname{Im}z_{j0}>|\operatorname{Im}z_j|$ 的乘积中无零的配分 $Z$ 和多项式逼近。对任意 $w\in E$，$|w|=1$，全纯函数

$$
             G=-(\partial_{z_{i0}}+w\cdot\partial_{z_i})\log Z
$$

在该域中虚部非负。事实上对逼近多项式沿第 $i$ 点的方向 $(1,w)$ 作一元限制，基点就在开域中，故全部有限根都在闭下半平面。取负对数导数再送极限即可。实场处 $G=\mathrm i u_i-w\cdot M_i$。

在曲线某时刻，选单位 $a_j\in E$ 使 $H'_j=|H'_j|a_j$，另选 $w$ 平行于 $M_i'$ 的可见投影。零向量时方向任选。以该时刻的 $H_j$ 为常量，代入

$$
  z_{j0}=(p_j+q_j)/2,\qquad z_j=H_j+(p_j-q_j)a_j/2 .
$$

$\operatorname{Im}p_j,\operatorname{Im}q_j>0$ 正好落在上述锥管中，故 $G$ 在这批变量的上半平面乘积上取值于上半平面，严格性用实场处的正值。基点 $p_j=q_j=\mathrm i y_j$，切向量为 $\mathrm i y'_j\pm |H'_j|$。将输入和输出半平面分别分式线性变换到单位圆盘，基点及其像都送到零。对各输入速度除以它们模长的最大值，沿这条复直线用 Schwarz 引理。换回半平面得到 (2)，因为输出速度的模正是 $|M_i'|$。

**两端。** 记 $m=m_i(H)$，$d_j=H'_j-H_j$，另取正数 $b_j$。置 $p_j=d_j/b_j$，$c_j=(|d_j|^2+b_j^2)/b_j$。沿 $0<r\le1$ 的实场曲线

$$
          H_j+c_j\frac{r^2p_j+r e}{1+r^2|p_j|^2}
$$

式 (2) 的右边为 $1/r$。又 $\log(|M_i-m|^2/u_i)$ 对 $M_i$ 的梯度模长为 $1/u_i$。当 $r\downarrow0$，$u_i/r\to\sum_j K_H(i,j)c_j$，可见投影只变 $O(r^2)$，因 $Y$ 轴同时反号。因此 $|M_i-m|^2/(r u_i)$ 不增，在 $r=1$ 时至多为 $\sum_j K_H(i,j)c_j$。取 $b_j=\epsilon t_j$，$t_j>0$，送 $\epsilon\downarrow0$ 得

$$
 |m_i(H')-m_i(H)|^2
       \le \left(\sum_j K_{H'}(i,j)t_j\right)
            \left(\sum_j K_H(i,j)|d_j|^2/t_j\right) .
$$

取下确界即为 (1)，零系数可先在两组系数中都加正小量。对任意局部弱极限，(1) 在两份改场都有固定有限支撑时原样传递。

## 一根轴下的可逼近态

以下取三维最近邻单位球面铁磁，固定 $\beta>0$。称 $\lambda$ 可沿 $e$ 逼近，如果它是第一节有限图的局部弱极限，并且在原点附近增长的每个固定内窗最终只有格点最近邻边，趋于原模型，即 $J_{ij}\to\beta$，$L_{ij}\to\beta I$，$H_i,A_i\to0$。外部无大小限制，允许图和场随体积改变。内窗条件包含接触内窗的全部边。于是 $\lambda$ 满足原格零场 Gibbs 更新。特别包括

* [零场有限铁磁图的任意局部极限](../../os/vector/fixed.md)，对每根轴都适用。
* 确定性外自旋均落在 $E$ 内的自由内图加边界场极限。
* 只有这一根轴的条件符号唯一的纯态。其有限图实现见[符号边界](interface.md)。

记 $X$ 为 $E$ 中任意指定的单位轴，也用 $X_i$ 记相应坐标。取固定有限支撑 $E$ 值实场 $t$，上标 $t$ 表示以 $\exp(\sum_j t_j\cdot V_j)$ 重加权。正场平移不变态记作 $\pi_h$，场为 $hX$，$h>0$。令

$$
  Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
  \lambda_R=\lambda^{hX\mathbf1_{Q_R}},\qquad
  K_\nu(i,j)=\nu(Y_iY_j).
$$

对所有这类 $\lambda$，有

$$
  \boxed{\begin{gathered}
    \lambda_R\xrightarrow[R\to\infty]{\mathrm{loc}}\pi_h,\\
    |\lambda^t(V_i)-\pi_h^t(V_i)|
       \le h\sum_{j\in\mathbb Z^3}
                  \sqrt{K_{\lambda^t}(i,j)K_{\pi_h^t}(i,j)} .
  \end{gathered}}                                                     \tag{3}
$$

这里没有要求 $\lambda$ 纯，亦无须先验的条件符号唯一性。外部图上可以有任意 $E$ 值场，故不宜直接把正场加到整张图后使用齐次场行和。

## 用中间壳控制整个外区

固定 $h$。在 $\lambda_R^t$ 下写 $K=K_{\lambda_R^t}$。每对 $i,j$ 的 $K(i,j)$ 非负，且任意只读 $V$ 的有界柱函数 $B$ 满足 $|\lambda_R^t(BY_iY_j)|\le\|B\|_\infty K(i,j)$，先对连续测试从有限图的条件符号传入，再取单调类。特别任何有限支撑实场 $t$ 都有

$$
        0\le K_{\lambda_R^t}(i,j)\le e^{2\sum_k|t_k|}K_{\lambda_R}(i,j). \tag{4}
$$

对 $\lambda,\pi_h$ 同样成立。固定 $i$，可将 $i$ 及 $t$ 的支撑放入同一固定盒。取 $d(j)=|j|_\infty$，在 $Q_R$ 上取

$$
       f_j=\exp\big(c_h\min(d(j),R-d(j))\big),
$$

外面取零。由[逐点旋转](../../ising-ii/positive.md#加权旋转)，只在 $Q_R$ 内旋转 $X,Y$ 平面，得

$$
   h\sum_{j\in Q_R} f_jK(i,j)
       \le C_{t,i,h}+\beta\sum_{j\sim k}
                    |f_j-f_k|\,[K(i,j)+K(i,k)] .
$$

固定 $t$ 的附加项只用一致有界的局部 $f$。跨界边上 $f$ 的跳跃为一，总代价为 $O_\beta(R^2)$。取 $6\beta(e^{c_h}-1)\le h/2$，可吸收内部边项。这先给出 $R/3\le d(j)\le 2R/3$ 上的指数小上界。再在半径 $\lfloor R/2\rfloor$ 的盒上用权 $e^{c_h d(j)/2}$，跨界边代价由刚才在该壳的原权 $e^{c_h(R/2-O(1))}$ 估计而一致有界。于是

$$
       \sum_{d(j)\le R/2} e^{c_h d(j)/2} K(i,j)\le C_{t,i,h} .           \tag{5}
$$

外区的上界可用同一轴的符号实现。令 $S$ 为 $d=\lfloor R/2\rfloor$ 一层，$d(j)>R/2$。在有限图中给定所有 $V$，写 $r_u=|Y_u|$。$Y$ 的符号是零场 Ising。可在符号相等的边上以概率 $1-e^{-2J_{uv}r_ur_v}$ 独立开边，其余边关闭。给定开边后各簇符号独立公平，直接将每条边的符号指数拆成常数项和相等指示可见。因此 $K(i,j)=\mathbb E[r_i r_j\mathbf1_{\{i\leftrightarrow j\}}]$，此处暂指有限图。任何这类连接都经过 $S$。对 $0<\delta<1/2$ 有

$$
   K(i,j)\le
       \sum_{u\in S}\left[\Pr(r_u<\delta)+\delta^{-1}K(i,u)\right] .
$$

固定 $R,j$ 后送有限图极限。壳上各点相对于球面先验的密度有与 $R$ 无关的上界，故每个概率至多为 $C_{h,t}\delta$。由 (5) 取指数小的 $\delta$，调整常数得到

$$
                   \sup_{d(j)>R/2}K(i,j)\le C_{t,i,h}e^{-b_h R}
                          \qquad(b_h>0).                              \tag{6}
$$

这一步只在有限图使用无穷远处的连接。结论没有把极限核直接等同于全格有限路径的连通概率。

## 正场极限与跨场求和

在 $Q_{\lfloor R/2\rfloor}$ 的一阶外邻层加 $R^{12}X$，并在内侧每点减去沿 $X$ 的 $\beta$ 乘其外邻数。由 (1)、(5)、(6)，$\lambda_R^t(V_i)$ 的改变量是指数小量，改后横核只用上界一。钉扎层每点到正 $X$ 单位向量的期望距离为 $O_{h,t}(R^{-6})$，因给定其余自旋后的密度与单点 $R^{12}$ 场律之比一致有界。给定钉扎层后，内盒相对自由正场加 $t$ 的指数误差至多为 $\beta$ 乘跨界边上的这些距离之和。沿这项误差插值可知有界测试差的平均至多为 $O_{h,t}(R^{-4})$。由[普通自由盒正场极限](../../ising-ii/positive.md#居中局部极限)，固定 $t$ 后重权取极限得到 $\lambda_R^t(V_i)\to\pi_h^t(V_i)$。

沿 $t$ 积分即得所有 $V$ 有限窗的矩母函数收敛。任一聚点是齐次 $hX$ 场的 Gibbs 态。给定全部 $V$ 后，$\pi_h$ 的 $Y$ 符号规格几乎处处唯一。这是[一维块平稳替换](../../ising-ii/quartet.md#一维块也可只取绝对值)的同一证明。按 $\pi_h$ 抽 $V$，用全正符号边界极限补齐。所得联合律平移不变，给定 $V$ 后与原律的盒内对数密度差只需支付跨界符号边，沿用所引表面积熵论证可知满足全部原 Gibbs 更新，因为 $hX$ 只读 $V$。由[正场平移不变态唯一](../../continuity/face.md)，新律是 $\pi_h$。正边界的非负符号均值因 $\pi_h(Y_i)=0$ 及 $r_i>0$ 而逐点为零，再用反号及单调耦合即得唯一性。故所有聚点都等于 $\pi_h$，证明 (3) 首行。

最后在 (1) 比较 $\lambda^t,\lambda_R^t$。右侧只需对 $j\in Q_R$ 求和。由 (5)，$d(j)\le R/2$ 时 $\sqrt{K_{\lambda_R^t}(i,j)}$ 有与 $R$ 无关的可和指数上界。由 (6)，其余项的和至多为 $C_{t,i,h}R^3e^{-b_hR/2}$。另一份核只用上界一，故可以先对固定 $h$ 传入极限，得 (3) 次行。这里的尾估计无需对 $h\downarrow0$ 一致。
