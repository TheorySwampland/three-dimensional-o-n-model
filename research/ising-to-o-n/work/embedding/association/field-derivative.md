# 外场缩放与无显式角导数的测试

沿用[投影磁化的向量测试](angular-vector.md)的符号。先证有限 Ising 图上的外场比较，再给出一个逐分量单调的向量测试。若[强投影磁化条件](angular-cost.md)成立，这个测试只用**不同振幅坐标的交叉导数**就必须给出发散，显式角导数无需估计其大小。

## 共同缩放非负外场

有限铁磁 Ising 图，任取非负场 $b,H$，在场 $b+sH$ 下读数，$s>0$。对任意三个内点 $i,j,k$，允许重合，写
$$
 m_i(s)=\langle\sigma_i\rangle_s,\quad
 C_{ij}(s)=\operatorname{Cov}_s(\sigma_i,\sigma_j),\quad
 D_{i;jk}(s)=\operatorname{Cov}_s(\sigma_i,\sigma_j\sigma_k).
$$
则有
$$
 \boxed{\qquad
  m_i(s)/s,\qquad C_{ij}(s),\qquad D_{i;jk}(s)/s
                         \quad\text{均非增}.
 \qquad}                                                           \tag{1}
$$
前两项由 GHS，第一项只需从非负初值出发的凹性。末项中 $D$ 自身不必单调。

引入一枚自由鬼点 $g$，以 $b_x+sH_x$ 接到内点 $x$，置 $Z(s)$ 为对所有自旋用均匀概率先验的配分。取 $i,j,k$ 相异。令 $\mathbf n,\mathbf n'$ 为整数边重数，权为各边耦合的相应幂除以各自阶乘再相乘，源是奇度数点集。四点减两对乘积的切换式给
$$
 D_{i;jk}(s)=\frac1{Z(s)^2}
   \sum_{\partial\mathbf n=\{i,j,k,g\},\ \partial\mathbf n'=\varnothing}
          w(\mathbf n)w(\mathbf n')
             \mathbf1_{\{i\not\leftrightarrow g\text{ 于并图}\}} .
$$
确实，固定总重数且编号所有副本，各种分色等重。在 $i$ 接到 $g$ 时选定并图的一条路，将其颜色互换即把两份源改为 $\{j,k\}$ 和 $\{i,g\}$，后者总有这样的连接。

令 $S$ 是并图中 $i$ 的整个连通分量。它不含 $g$，在 $j,k$ 中恰含一个。设另一点为 $x(S)$。所有跨出 $S$ 的边重数为零，分量内部的总权 $d_S$ 非负且不依赖 $s$。分量外是两份独立重数，第一份的源为 $x(S),g$，第二份无源。以 $Z_{S^c},m_{S^c}$ 记诱导子图的配分和磁化，得
$$
       D_{i;jk}(s)=\sum_S d_S
          \left(\frac{Z_{S^c}(s)}{Z(s)}\right)^2
                            m_{S^c,x(S)}(s).
$$
对数配分比的导数非正，因为删去 $S$ 只会减小其余各点的磁化，而删点处原导数贡献非负。于是由第一项比较，除以 $s$ 后每项都非增。若 $j=k$ 则 $D=0$。若 $i=j\ne k$，则 $D=m_k-m_i\langle\sigma_i\sigma_k\rangle$。仍可用上式，视 $\mathbf n$ 的源为 $k,g$，切换 $i,g$ 后两源分别为 $i,k$ 和 $i,g$。此时 $S$ 同时不含 $k,g$，余点总取 $k$，比较相同。$i=k\ne j$ 同理。

## 在固定振幅上变角

给定 $t$，记 $a=\mathbb E[X_o\mid t]$，$a_j=\partial_{t_j}a$。固定 $0<u<v<\pi/2$，以下角偏导只改变两色边界场，保持 $t$ 不动。令
$$
                 B_j(\theta,t)=a_j(\theta,t)/\cos\theta.
$$
则 $B_j\ge0$ 且
$$
                 \partial_\theta B_j(\theta,t)\ge0.                 \tag{2}
$$
事实上写 $s=\cos\theta$、$r_j=\sqrt{t_j}$，内边原强度 $J_{jl}$，$h_j$ 为接入 $j$ 的所有外边强度之和。对第一色符号核取 (1) 的 $b=0,H_j=r_jh_j$，有
$$
    2t_j B_j
      =\mathbf1_{\{j=o\}} a/s
          +r_o\sum_{l\in V}J_{jl}r_jr_l D_{o;jl}(s)/s
          +r_o r_j h_j C_{oj}(s).
$$
右侧关于 $s$ 非增，给出 (2)。此外
$$
             a(0,t)\cos\theta\le a(\theta,t)\le a(0,t).
$$

用 $P(\theta),Q(\theta)$ 分别记第一色和第二色坐标的条件二点矩阵。置 $K_\theta=P(\theta)\circ Q(\theta)$，
$$
             K_*=P(u)\circ Q(v).
$$
二者均半正定且逐项非负。对区间内各角有逐项比较
$$
                   c_{u,v} K_*\le K_\theta\le K_* .                  \tag{3}
$$
右侧由 Griffiths。左侧使用 (1) 的前两项，将未截断二点分为协方差与两个磁化的积。将场从 $s$ 降至 $s'\le s$，前者不减，后者至少保留 $(s'/s)^2$。两色分别取余弦和正弦即得 (3)，没有将它用于含负坐标的二次型。

## 单调向量

令 $V(\theta)=B(\theta)^{\mathsf T}K_*B(\theta)$，仅本节使用这个归一。它在固定 $t$ 后非降。取光滑非降 $0\le\psi\le1$，在 $[0,\delta/2]$ 为零，在 $[\delta,1]$ 为一，$\delta$ 为[强水平带](angular-cost.md#任意小角区间中的发散)的常数。定义
$$
 \boxed{\quad H(\theta,t)=\psi(a(0,t))\left[
     \frac{B(u)}{\sqrt{1+V(u)}}+
      \int_u^\theta \frac{\partial_s B(s)}{\sqrt{1+V(s)}}\,ds\right].
 \quad}                                                            \tag{4}
$$
括号内各项非负，$\partial_\theta H_j\ge0$。另外逐项有
$$
      H(\theta,t)\ge\psi(a(0,t))\frac{B(\theta)}{\sqrt{1+V(\theta)}}.
$$
用 (3) 即得
$$
       H^{\mathsf T}K_\theta\nabla a\ge
              c_{u,v}\psi(a(0,t))(\sqrt{V(\theta)}-1).
                                                                    \tag{5}
$$
另一方面，对 (4) 分部积分得到
$$
 H=\psi(a(0,t))\left[
   \frac{B(\theta)}{\sqrt{1+V(\theta)}}
       +\int_u^\theta\frac{B(s)}{2(1+V(s))^{3/2}}\,dV(s)\right].
$$
故由 $K_*$ 的半范数三角不等式，
$$
     \|H\|_{K_\theta}\le\|H\|_{K_*}
        \le\psi(a(0,t))\left[1+\tfrac12\log(1+V(\theta))\right].
                                                                    \tag{6}
$$
这里第一步只在 $H$ 非负时用 (3)。

## 必须发散的空间交叉项

设 $[u,v]$ 在强投影结论所用的角区间内部。取非负、非零 $w\in C_c^2((u,v))$。记
$$
      U_{jk}=Q_{jk}(\theta)\operatorname{Cov}
                            (X_o,X_jX_k\mid t).
$$
若强磁化条件成立，则
$$
 \boxed{\qquad
  \frac1{m_n}\int w(\theta)\,
       \mathbb E\sum_{j\ne k} U_{jk}\partial_{t_k}H_j\,d\theta
                       \longrightarrow+\infty .
 \qquad}                                                            \tag{7}
$$

由[向量恒等式](angular-vector.md#有限盒恒等式)和 $C_{oj}g_j\ge0$，其中含 $-\partial_\theta H_j$ 的一项非正。将全导数转给 $w$，其余误差不超过
$$
 C_{u,v}\int (w+|w'|)\mathbb E\|H\|_{K_\theta}\,d\theta .
$$
对任意 $\epsilon>0$ 和 $x\ge0$ 有
$$
       (w+|w'|)\left[1+\log(1+x)\right]
                        \le \epsilon w\sqrt x+C_{\epsilon,w}.
$$
例如 $|w'|\le\sqrt{2\|w''\|_\infty w}$，而 $1+\log(1+x)\le C(1+x^{1/4})$，再用 Young 即可。因此 (6) 将误差控制在任意小倍的 (5) 主项积分加 $O(m_n)$，因为 $\mathbb E\psi(a(0,t))\le 2m_n/(\delta\cos v)$。

最后，(5) 的主项积分除以 $m_n$ 趋于无穷。事实上给定振幅后，$\dot a-a_\theta$ 的二阶矩是 $4(\nabla a)^{\mathsf T}K_\theta\nabla a\le4V$，且 $a_\theta\le0$。故 $\mathbb E[(\dot a)_+\mid t]\le2\sqrt V$。在 $\delta\le a\le2\delta$ 上 $\psi(a(0,t))=1$。取 $w$ 有正下界的小区间，应用[角正变差的发散](angular-cost.md#任意小角区间中的发散)即得所称发散。结合误差吸收便证 (7)。

由于 $U_{jj}=0$，在 (4) 中对所有振幅读数做微分时可以完全忽略第 $j$ 个分量对 $t_j$ 自身的导数。(7) 允许把交叉导数换成其正部。这里未证明该正部的积分上界。
