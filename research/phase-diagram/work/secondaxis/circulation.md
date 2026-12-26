# 绕孔电流不能由平方阶以下的共同记录承载

**研究推导，待复核。** 假设三维最近邻零场 XY 有 $\beta_\chi<\beta_c$。[厚环奇通量](annulus.md)此时给出一列在整个较小开温带内都有效的试验。在单次配对中，所有真正绕孔的物理闭迹的步数期望严格低于平方阶。然而只给定两份物理流的合计无向重数后，任何平均步数严格低于平方阶的选取都只承载趋于零的带方向绕孔读数。推导不使用临界点的严格三半下界。

## 两种取样

取 $\beta_\chi\le\beta_0<\beta_1\le\beta_c$，厚度比例可取一。令 $r$ 沿[厚方环 (2)](annulus.md#结论和输入)的正下密度二进尺度列趋于无穷。下文在该文的自由图 $V_r$ 中取齐次 $\beta\in[\beta_0,\beta_1]$。取绕孔的闭实边表 $a$，要求
$$
                |a_e|\le C/r,\qquad W(I)=\sum_e a_e I_e
$$
在无散整数流上等于整数绕数。例如在每条定向边上取 $(a,b)$ 平面中辐角的连续增量除以 $2\pi$，取正负使之符合所选切口。孔的半径保证此上界。每条无向键有固定参考方向。

取两份独立真空有向 Taylor 流 $U,V$，无向合计次数为 $k$，各键上的副本均匀随机编号。对副本 $i$ 记底边为 $e(i)$，记方向为 $\sigma_i=\pm1$，另列方向 $\xi$ 仅在 $V$ 中反号。给定 $k$ 是指只给合计次数和每条键上的编号集。此时 $\sigma,\xi$ 独立同律，都是均匀平衡定向，见[两列方向](../neutrality/euler.md#两套方向)。写
$$
     W_\sigma=\sum_i a_{e(i)}\sigma_i=W(U)+W(V),\qquad
     S=\mathbb E W(V)^2,\qquad
     j_i(k)=\mathbb E[\sigma_i W_\sigma\mid k].
$$
另一方面在 $V$ 中各点独立均匀配对入出半边，得到有向闭迹 $\gamma$，其绕数记为 $w_\gamma$。记
$$
             p_i(k)=\Pr(i\in V,\ w_{\gamma(i)}\ne0\mid k),
$$
其中 $\gamma(i)$ 为含该副本的物理闭迹。$i$ 属于哪份物理流也未给定。此处不能用合并后再对 $\sigma$ 做的配对来代替 $V$ 的配对。

## 结论

取[普通严格幂](../xy/endpoint.md#结论) $1<p<3/2$。有
$$
 \boxed{\begin{aligned}
  & S\ge c,\qquad
    \mathbb E\sum_{\gamma:w_\gamma\ne0}|\gamma|
        =\mathbb E\sum_i p_i(k)\le C r^{3-p},\\
  & 2S=\mathbb E\sum_i a_{e(i)}j_i(k),\qquad
    \int_{\beta_0}^{\beta_1}
         \frac{\mathbb E\sum_i j_i(k)^2}{S^2}\,\frac{d\beta}{\beta}
             \le C .
 \end{aligned}}                                                       \tag{1}
$$
$|\gamma|$ 是带重数的步数。于是对温带中几乎每个 $\beta$，充分大时对任意由 $k$ 决定的副本集 $T$，同时有
$$
 \boxed{\quad
  \frac{\mathbb E\sum_{i\in T}|a_{e(i)}j_i(k)|}{2S}
       \le C_\beta\,\frac{\log(2r)}r\,(\mathbb E |T|)^{1/2}.
 \quad}                                                               \tag{2}
$$
选 $0<q<p-1$，$T=\{i:p_i(k)\ge r^{-q}\}$，右侧至多 $C_\beta\log(2r)r^{-(p-1-q)/2}$。因此
$$
      \frac1{2S}\mathbb E\sum_{0<p_i(k)<r^{-q}}
                        a_{e(i)}j_i(k)=1+o(1).                         \tag{3}
$$
在 (3) 中先给定无向表再取带方向均值。这不表示物理闭迹的步数有同样比例来自该集合。

## 配对步数

奇绕数概率给 $S\ge c$。为估计第一行的步数，固定一条底边 $e=uv$。从 $a=0,b=0$ 两个镜面中选一个，使 $u,v$ 同在一侧且均距之至少 $2r-1$。这样的面存在，因为 $V_r$ 避开中心方孔。非零绕数的闭迹必触此面。在 $V$ 上标记一支 $u\to v$ 的箭，拿掉这支箭，保留原入出配对并在两个端口接外腿。标号计数消去该键的阶乘，余下恰是 $v$ 到 $u$ 的普通开迹测度，乘 $\beta/2$。其触面质量由[混合触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)上界为 $G_{V_r}(v,\vartheta u)$，$\vartheta$ 表该镜像。另一方向相同。放大到全格后用严格幂，给每键至多 $Cr^{-p}$。共有 $O(r^3)$ 条键，得到 (1) 第一行。

给定 $V$ 的无向配对，每个闭迹的方向可以独立公平反转。因此
$$
        S=\mathbb E\sum_\gamma w_\gamma^2,\qquad
        j_i(k)=2\mathbb E\!\left[
                   \mathbf1_{\{i\in V\}}\sigma_i w_{\gamma(i)}\mid k
                              \right].                              \tag{4}
$$
第二式先用两份物理流可交换，将 $\sigma_i$ 所属流及另一流分开。另一流的总绕数因整体反转均值为零，所属流中其余各圈的贡献由逐圈反转消失。特别 $p_i(k)=0$ 时 $j_i(k)=0$。

## 温度的平方公式

第一个恒等式 $2S=\mathbb E\sum a_{e(i)}j_i$ 是展开 $W_\sigma^2$。再用两列的条件独立性，
$$
 \begin{aligned}
     \mathbb E\sum_i j_i(k)^2
        &=\mathbb E\sum_i \sigma_i\xi_i W_\sigma W_\xi\\
        &=\mathbb E[(|U|-|V|)(W(U)^2-W(V)^2)]\\
        &=2\beta\,\partial_\beta S .
 \end{aligned}                                                       \tag{5}
$$
$|U|,|V|$ 为两份流的总箭数。末步是对 Taylor 权直接求导，在单边上也成立。除以 $S^2$ 积分恰为 $2/S(\beta_0)-2/S(\beta_1)$。把 (1) 的积分按二进 $r$ 除以 $\log^2(2r)$ 后求和，对几乎每个温度便有 $\mathbb E\sum j_i^2\le C_\beta S^2\log^2(2r)$。再用 $|a_e|\le C/r$ 及 Cauchy 即得 (2)，它对 $T$ 的选择一致。由 (4) 的零支撑及 $\mathbb E|T|\le r^q \mathbb E\sum_i p_i$ 得 (3)。

## 绕孔问题的一个充分条件

给定 $k$，将所有 $j_i$ 按底边相加，得到无散实流。其绕数为 $s(k)=\mathbb E(W_\sigma^2\mid k)$。定义 $C(k)$ 为合计多重图上绕孔的电导，具体取
$$
       C(k)=\sup_{\substack{v\ne0\\{\rm div}\,v=0}}
                    \frac{(\sum_i a_{e(i)}v_i)^2}{\sum_i v_i^2},
$$
没有非零无散流时取零。于是 $(2S)^2\le \mathbb E C(k)\,\mathbb E\sum_i j_i^2$。由 (5) 立即得到
$$
              \int_{\beta_0}^{\beta_1}
                        \frac1{\mathbb E C(k)}\,\frac{d\beta}{\beta}
                                     \le \frac1{2S(\beta_0)}.         \tag{6}
$$
若能在固定温区间和这些真实方环上证明 $\mathbb E C(k)$ 沿同一子列几乎处处趋零，Fatou 即给矛盾。等价的变分表示是 $C(k)=\min_\psi\sum_i(a_{e(i)}+\nabla_{e(i)}\psi)^2$，由散度核的正交投影即得。尤其可以按每份合计图自适应地选梯度。

一个直接的上界是将边按同处一条简单圈生成的等价关系分块，只保留含某条非零绕数圈的块，再用这些块的总边数乘 $C/r^2$。无散流是简单圈流的线性组合，不同块的边不交，故只含零绕数圈的块不影响电导。式 (1) 的步数只数一次随机配对真正产生的闭迹，尚未给出这些块的总边数上界。两份不同温度的真空流及其独立删边后的径向电导可对照[环带电导](../xy/window.md#结论)。[条件闭迹界](conceal.md)进一步处理了两温度下每条可能的真实闭迹。
