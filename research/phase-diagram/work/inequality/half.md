# 任意分量的半格记录与两个温度的边界项

研究推导，待复核。这里把[投影分部](mobility.md)用于**任意固定 $N\ge3$**。只在一个顶点覆盖记录每点 $N-2$ 个实坐标，特别在三维偶环面上可以完全不读一半格点。在小逆温 $\beta$ 取记录而到大逆温 $\theta$ 重采未读部分，能越过原有序球投影的边界。下面证明有限图的一个逐记录比较，然后在任意有序 $\beta$ 得到沿此方向的密度比梯度下界。比较在未读部分改变全部真键，对两侧记录律的区别用同一组角度变化给精确分部式。尚未由此判定 $\theta$ 的真空记录是否保留有序。

## 未读独立集

有限图，$N=k+2$，$k\ge1$。每点记自旋为 $(x_i,z_i)\in\mathbb R^k\times\mathbb C$，$r_i=|z_i|$，逆温 $t$，边强 $tJ_{ij}$，$J$ 非负，最大加权度不超过 $D$。取独立集 $I$，$S=V\setminus I$，记录 $x_S$。每个 $x_i$ 在先验下为单位球内均匀律。写实轴 $y_i=\Re z_i$。只在 $i,j\in S$ 定义两个矩阵
$$
       K^t_{ij}=\mathbb E_t[y_i y_j\mid x_S],\qquad
       C^t_{ij}=\mathbb E_t[y_i y_j\mid x_V]
                  =\tfrac12 r_i r_j G^t_{ij}(r),
$$
其中 $G$ 是边强 $tJ_{uv}r_ur_v$ 的单位圆周零场点积二点。

在固定正紧温区间内，有 $\eta>0$ 仅依赖于区间、$D,N$。若 $\theta>\beta$，令 $\delta=\theta-\beta,\ b=\beta e^{\eta\delta}<\theta$，则按矩阵元有
$$
    \boxed{\qquad
       K^\theta_{ij}(x_S)
          \ \ge\ \mathbb E_{\beta}[C^b_{ij}(x_V)\mid x_S]
          \ \ge\ K^\beta_{ij}(x_S).
          \qquad}                                                    \tag{1}
$$
即从**半张**记录改变温度所得的增益至少覆盖从**整张**记录作一个固定比例的温度变化。对角两边相等。中间相应的比较还可用于任意整数荷表，只要荷的位置都在 $S$，读数为圆周字符实部。第一条比较是对给定 $x_S$ 的条件期望，没有假设 $x_I$ 在真实边缘下彼此独立。

### 单点危险率

给定 $x_S$，先令 $i\in I$，$a=|\sum_j J_{ij}x_j|$，故 $0\le a\le D$。把未读的 $x_i$ 方向积分掉，置 $u=t r_i$。暂不计圆周角配分，$u$ 在 $(0,t)$ 的基密度正比于
$$
       u(t^2-u^2)^{k/2-1}\Phi_k(a\sqrt{t^2-u^2}),
        \qquad \Phi_k(c)=\int_{S^{k-1}} e^{c\omega_1}\,d\sigma(\omega).
$$
$k=1$ 时 $\Phi_1=\cosh$。由偶次幂级数积分，上尾权除以与 $u$ 无关的常数恰是
$$
       H_a(t^2-u^2),\qquad H_a(s)=s^{k/2}\Phi_{k+2}(a\sqrt s).
$$
令 $g_a=(\log H_a)'$。由单球面指数矩的负实根分解，或[非负简单分式](../../../ising-to-o-n/work/phase-diagram/signal.md#得分至多先降后升)，
$$
       g_a(s)>0,\qquad -g_a'(s)\ge k/(2s^2),\qquad
           g_a(s)\le k/(2s)+ D^2/[2(k+2)].
$$
考察 $v=e^{-\eta(t-\beta)}u$。置 $s=t^2-e^{2\eta(t-\beta)}v^2$。在支撑内部，上尾权的对数关于 $t$ 的导数，略去与 $v$ 无关的量，为
$$
                       2[t-\eta(t^2-s)]g_a(s).
$$
在 $0<s\le t^2$，取 $\eta$ 一致充分小，它对 $s$ 严格递减。确实除以二后导数至多为 $\eta g_a(s)-t k/(4s^2)$。支撑上端也随 $t$ 增加。这证明 $v$ 的危险率序，即较大 $t$ 的上尾除以较小 $t$ 的上尾随阈值不减。此序在给两份基律同时乘任一正的非减函数后保留随机序，理由见[上尾比的应用](../../../ising-to-o-n/work/phase-diagram/signal.md#二上尾比与任意非降乘子)。

### 圆周配分和全部隐藏半径

把 $z$ 的方向都放回。圆周配分 $Z_t(v_I)$ 只用以下两种边强，
$$
         e^{\eta(t-\beta)}v_i J_{ij}r_j
                   \quad(i\in I,\ j\in S),\qquad
         t J_{ij}r_i r_j\quad(i,j\in S).
$$
没有两端均在 $I$ 的边。$Z_t$ 逐点不减，异点对数混合偏导非负，而且 $Z_\theta/Z_\beta$ 逐点不减，均由 Ginibre 及链式法则得到。因此在未读半径的两个联合律中，若其余 $v$ 已经按温度排好序，则该坐标条件律也有序。确实，先用两侧共同乘低温度参数一侧的圆周配分时的单点危险率比较，再用配分比的单调性。由有序的单点更新得到两个联合律的有序耦合。有限图上逐点扫过一遍的更新相对于基律的乘积有正下界，故从任意初值迭代均收敛到所在一侧的分布。

在此耦合下，$\theta$ 一侧每条圆周边强均至少是 $\beta$ 一侧的 $e^{\eta\delta}$ 倍。$S$ 上的端点因子未改。再次用 Ginibre 即得 (1)，也给出整数荷的比较。这里不要求 $\theta,\beta$ 两张条件律中的物理半径本身有序。

## 对整个球面投影分部

记 $\mu_t$ 为 $x_S$ 的真实边缘，$p_t$ 为其相对先验乘积的密度，置
$$
        Q=\log(p_\theta/p_\beta),\qquad
        D_{ij}= K_{ij}^\theta-K_{ij}^\beta .
$$
取任意非负权 $f$ 支在 $S$，总和一，记
$$
       M=\sum_i f_i x_i,\qquad B=f^{\mathsf T} D f,\qquad
       U=\sum_{ij} f_i K^\theta_{ij}\nabla_{x_j} Q
                              \in\mathbb R^k .
$$
则对任一光滑向量场 $W$，
$$
          \boxed{\qquad
             \mu_\beta[ W(M)\cdot U]
                 =\mu_\beta[B\,\operatorname{div} W(M)],\qquad B\ge0 .
                   \qquad}                                         \tag{2}
$$
在 $\mu_\theta$ 下左侧改用 $K^\beta$ 也有同样的式子。确实，对每个 $a=1,\ldots,k$，在全图共同转动 $x^a,y$，生成元取 $D_a x_i^a=y_i,\ D_a y_i=-x_i^a$。按[分部式 (2)](mobility.md#精确的两个温度比较)的证明，取测试的第 $a$ 个方向导数为 $W_a(M)$，再对 $a$ 求和即可。也可在 $t=\theta$ 下直接对 $y_i W_a(M)p_\beta/p_\theta$ 作转动分部，减去 $t=\beta$ 下对 $y_i W_a(M)$ 的分部，再以 $f_i$ 求和。记录密度对各 $x_j$ 光滑至球面边界，因为在给定记录处积分圆周角时只保留各半径的偶次项。式 (2) 的下界只用非负权，不要求 $D$ 半正定。

## 原有序球内和边界上的读数

取三维最近邻偶环面，$S$ 为偶子格，$f$ 是边长 $r$ 的立方盒内偶点的均匀权。仍用 $L$ 表示周期边长。固定 $m=m_*(\beta)>0$，$\theta>\beta$。记 $\mathcal B_m$ 为 $\mathbb R^k$ 中的半径 $m$ 球，$|\mathcal B_m|$ 为其体积。若 $\operatorname{div} W\ge0$，则
$$
 \boxed{\quad
 \liminf_{r\to\infty}\liminf_{L\to\infty}
         \mu_\beta[W(M)\cdot U]\ \ge\
 \frac c{|\mathcal B_m|}\int_{\mathcal B_m}
       [\delta(m^2-|z|^2)+\delta^2m^2]\operatorname{div}W(z)\,dz .
 \quad}                                                             \tag{3}
$$
$c$ 可只依赖 $N$ 与温区间。第二项等于
$c\,\delta^2m^2|\mathcal B_m|^{-1}\int_{\partial\mathcal B_m}W\cdot n$。
关键是保留了投影的所有 $k=N-2$ 个坐标，使边界的密度不随 $N$ 增大而消失。

对 $1<p\le\infty$ 及充分大的 $r$，还有
$$
         \boxed{\quad
       \liminf_{L\to\infty}\big\|\mathbb E_{\mu_\beta}[U\mid M]\big\|_p
                          \ \ge\ c_{\beta,\theta,N,p} r^{1-1/p} .
         \quad}                                                       \tag{4}
$$

### 证明

先用 (1) 和 (2) 给左侧下界
$$
        \mathbb E_\beta\big[
              \operatorname{div} W(M)\, f^{\mathsf T}(C^b-C^\beta) f
                          \big].                                     \tag{5}
$$
这里已经恢复整张记录，而且 $b>\beta$。对固定 $r$ 令 $L\to\infty$，可按[平稳圆周环境的夹逼](mobility.md#在真实记录上辨认二点)把 (5) 换为全格纯态 $\nu_e$ 下相同读数对磁化方向 $e$ 的均匀平均。这里圆周图的半径在整格平稳，只有 $f$ 的支撑限制在偶子格，故环境定理不需推广到底图已经减去一个子格的情形。

令 $u$ 为 $e$ 在前 $k$ 个坐标的投影。$u$ 在单位球内均匀且
$$
       \nu_e M=m u,\qquad
      \nu_e[f^{\mathsf T} C^\beta f]
       =\tfrac12\nu_e\left|\sum_i f_i z_i\right|^2
                      \ge \tfrac{m^2}2(1-|u|^2).
$$
右侧的下界是极限值。确实，[共同转动的块估计 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)允许任意模不超过一的盒权，故给出偶子格上相同的方差界及收敛。对 $u$ 在球内部时，利用[单位圆周的严格增益 (6)](mobility.md#不在两个端点时)，原对角只需扣去 $O(r^{-3})$。当 $|u|$ 接近一，先把前 $k$ 轴共同旋转使 $u$ 沿第一轴，再把两根未读轴旋转使 $e$ 的剩余投影沿 $y$。在第一轴和 $y$ 之间作[两端附近的有序耦合](mobility.md#两端附近也有增益)，$b$ 代替 $\theta$，即得
$$
  \liminf_{r\to\infty}\nu_e[f^{\mathsf T}(C^b-C^\beta)f]
          \ge c m^2[\delta(1-|u|^2)+\delta^2].
$$
该步只在两个坐标之间移动平方长度，固定其它项，故可用在每个 $k$。各处的误差由块估计一致控制。$M$ 依概率趋于 $mu$，由有界性和 Fatou 得 (3)。

最后，取 $w=C_*/r$，取 $W(z)=h(|z|)z/|z|$，其中 $h$ 非负、非降，支在 $[m-2w,\infty)$，在 $[m-w,m+w]$ 上导数为 $1/w$，全程不超过四。取光滑版本。则在 $k\ge1$ 均有 $\operatorname{div} W\ge0$，且在此窄环带上至少为 $1/w$。对每个 $e$，令 $n=u/|u|$，零时任选。由共同转动估计，
$$
   \|n\cdot M-m|u|\|_4\le C_\beta(r^{-1}+\sqrt{1-|u|^2}\,r^{-1/2}),
 \qquad
   \|M-(n\cdot M)n\|_8\le C_\beta r^{-1/2}.
$$
沿 $e$ 的自旋均值的一阶转动导数为零，故可用较好的一档。由两式展开 $|M|^2-m^2|u|^2$ 可知，当 $|u|\ge1/2$ 时，
$$
       \|\,|M|-m|u|\,\|_4
                    \le C_{\beta,m}(r^{-1}+\sqrt{1-|u|}\,r^{-1/2}).
$$
在 $|u|<1/2$ 直接用八阶矩。$|u|$ 的密度是 $k s^{k-1}$，在一附近有正上下界。于是与[单轴边界取带](mobility.md#质量集中在有序投影的边界)一样，$W(M)$ 支撑的概率至多 $C/r$。另一方面，在 $1-|u|\le w/(2m)$ 时，$|M|$ 离开窄带的概率可由选 $C_*$ 充分大而小于 $c m^2\delta^2/2$，故 (5) 在极限中有一致正下界。由 Hölder 得 (4)。

## 与排除重入的关系

记 $\widehat\mu$ 为先按 $\mu_\beta$ 抽取半格记录、再按 $\theta$ 的条件律重采全部未读量的自旋律。上面的增益直接给出
$$
       \liminf_{r\to\infty}\liminf_{L\to\infty}
             \widehat\mu\left|\sum_i f_i s_i\right|^2
                       \ \ge\ (1+c'\delta)m^2 .
$$
确实，有限图上左侧读数与原 $\beta$ 读数的差就是 $2\mu_\beta B$，因为记录的分量保持不变，两根未读轴的二阶矩相同。取 (2)、(3) 中 $W(z)=z/k$，再用球内 $m^2-|z|^2$ 的均值 $2m^2/(k+2)$ 即得。特别地，此处超过了原有序球的半径平方。$\widehat\mu$ 保留 $\beta$ 的记录边缘，未证明它是 $\theta$ 的 Gibbs 态。

在 $\theta$ 下用 $\mu_\theta$ **重新抽取**半格记录，若 $m_*(\theta)=0$，同一 $M$ 就趋向原点。又 (1) 说明 (5) 中的角核差在这张新表上的相应二次型也趋零，因为此时上界是新律的真横向块二阶矩。因而一旦出现这种重入，必须能在两张记录之间同时消去 (3) 的内部增益和边界项。以上结果不把密度比梯度的方向符号替换为整个密度比的排序。
