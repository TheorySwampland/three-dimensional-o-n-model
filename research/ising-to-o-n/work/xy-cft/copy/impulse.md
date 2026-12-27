# 在谱根消去两端的接触项

**条件推导，待复核。** 用[一维三次方向](fraction.md)，略去轨号。$\mathcal K_P=\mathcal H_P$，$\dim\mathcal E_P=1$。以下把标量根 $d(t)=D_*(t)$ 的导数改写成不碰任何磁点的空环上一枚迹的积分。代价是给 $d$ 加上一个 $O(a)$ 的明确修正，微分余项是 $O(a^2)$。记号 $M_{ji},C_i$ 来自[逐层消元](marked.md)，矩阵限制在[有限群不变部](memory.md#对称表的选择)。

## 根的两侧和空环配对

固定 $t$，取 $r_k=B^k$。省略当刻场，记
$$
 \begin{aligned}
   M^+(z)&=\sum_{p\ge1} z^p M_{p0},&
   M^-(z)&=\sum_{q\ge1} z^q M_{0,-q},\\
   C&=C_0,& H(z)&=C-M^+(z),\qquad z_t=B^{3+d(t)}.
 \end{aligned}
$$
$H(z)$ 在 $z_t$ 有单根。由[中心空间 (4)](center.md#中间空间的矩阵恰由低能围道给出)和[首项预解 (5)](memory.md#基点的离散谱)，$\lambda=e^{-bd(t)}$ 是一附近唯一单特征值，首项 $U(t)=p_0 V_t$，故
$$
           w_t=C^{-1} U(t),\qquad H(z_t) w_t=0 .
$$
取唯一的行 $\ell_t$ 满足
$$
        \ell_t H(z_t)=0,\qquad
            -\ell_t z_t H_z(z_t) w_t=1 .                          \tag{1}
$$
单根保证非退化，两列、$z_t$ 及 $C^{-1}$ 都有共同常数界，时间导数 $O(a(t))$。例如可解固定非零小行列式上的有限线性方程，用[生成级数的微分](renew.md#把一次轨道响应传到圆周上)。以下所有级数都可在 $|z|\le B^4$ 使用。

用 $c=64$、$S=\{c/B<|y|<c\}$。定义两份**实际磁词** $F^{\rm in}_q,G^{\rm out}_p$ 如下。由 $F_{-q}$ 开始，逐层在 $-q<k<0$ 做
$$
           F^{\rm old}\ \longmapsto\,
              F^{\rm old}-F_k C_k^{-1}
                                      \langle G_k F^{\rm old}\rangle .
$$
由 $G_p$ 开始，从外向内在 $0<k<p$ 做
$$
          G^{\rm old}\ \longmapsto\,
              G^{\rm old}-\langle G^{\rm old}F_k\rangle C_k^{-1}G_k .
$$
前者是一行制备，后者是一列读数，两者相乘按外读数在左。均只在端内使用真磁矩作标量系数。于是
$$
        \langle G_0 F^{\rm in}_q\rangle=M_{0,-q},\qquad
        \langle G^{\rm out}_p F_0\rangle=M_{p0}.
$$
在原格壁上读这两份词，正是[投影乘积 (4)](marked.md#在真实壁上合并未微分的各段)的相应两段。取 $B$ 充分大，空环和所有出现的点均有正距。置
$$
 \begin{split}
        J_{pq}(t)&=\int_S
             \langle G^{\rm out}_p\,\theta(y)\,F^{\rm in}_q\rangle\,d^3y ,\\
        J(t,z)&=\sum_{p,q\ge1} z^{p+q}J_{pq}(t).
 \end{split}
$$
则存在实修正 $\widetilde d(t)$ 满足
$$
       \boxed{\qquad
           \widetilde d=d+O(a),\qquad
           \widetilde d'=-b^{-1}\ell_t J(t,z_t) w_t+O(a^2).
              \qquad}                                              \tag{2}
$$


## 一层的全部变分

对 $K_{lk}$，$k<l$，把[归一微分 (5)](marked.md#一枚迹如何分到各条边)按如下层号分配。

* $k$ 层取 $|y|<c r_k$ 的迹和内端全部减项。
* $l$ 层取 $|y|\ge c r_{l-1}$ 的迹和外端全部减项。
* $k<s<l$ 层取 $y\in r_s S$ 的迹。对 $C_s$ 的微分全部记在 $s$。

这是空间上的精确分割。与[切分和的分组](marked.md#一枚迹如何分到各条边)相比，只是将每一条空边及其外侧邻壁放在同一层。特别外端的迹可以向内多走一条空边，仍在输入壁的八倍盒之外。

令 $D_p$ 为 $M_{p0}$ 在零层的变分，$E_q$ 为 $M_{0,-q}$ 在零层的变分。直接地，
$$
 \begin{aligned}
   D_p&=\int
      \left\langle G^{\rm out}_p
         \big(\mathbf1_{|y|<c}\theta(y) F_0-F_0[y]\big)\right\rangle d^3y,\\
   E_q&=\int
      \left\langle
        \big(\mathbf1_{|y|\ge c/B}\theta(y)G_0-G_0[y]\big)
                                         F^{\rm in}_q\right\rangle d^3y .
 \end{aligned}
$$
方括号是每腿自己的二点减项。记 $\dot C=\partial_t C(t)$。在 $-M_{p,-q}$ 中取零层变分，$p,q\ge1$，得到
$$
 \begin{split}
    I_{pq}={}&-J_{pq}
          +D_p C^{-1}M_{0,-q}+M_{p0} C^{-1} E_q\\
          &\hspace{14mm}-M_{p0} C^{-1}\dot C C^{-1} M_{0,-q}.
 \end{split}                                                        \tag{3}
$$


确实，未在零切开的项中，覆盖零的唯一一段插入空环的迹。其前后所有其余切分相加，恰得 $-J_{pq}$。在零切开的项本身含 $+M_{p0}C^{-1}M_{0,-q}$，分别在三处取零层变分得到后三项。另置
$$
             I_{p0}=-D_p,\qquad I_{0q}=-E_q,\qquad I_{00}=\dot C .
$$
则
$$
      \|I_{pq}(t)\|\le C B^{-8(p+q)} a(t),\qquad
      \|J_{pq}(t)\|\le C B^{-8(p+q)} a(t).                          \tag{4}
$$
这里从一开始取[消元微分](marked.md)中 $L\ge 12$。对 $D_p,E_q$ 用该文的逐组界 (6)–(8)。外端多出的空边是无接触区，用同样的单处改动，改后从 $S_{-1}$ 读至 $G_0$，迹所在位置始终离输入壁至少固定比例。对 $J_{pq}$，从 $S_{-1}$ 到 $S_1$ 之间的单个算子用迹预测，所余各层全部有任意高幂的原格收缩。再用 $(1+p+q)$ 的固定次幂和 $B^{\nu(p+q)}$ 均有余量即可。这些项的连续性可按固定的有限和及接触处的可积上盖得到。此处绝不利用各 $I_{pq}$ 自身的时间导数界。

## 改时间原点及两端消去

由分配规则，将每项所用层换为尺度原点时，迹的 $r^{-3}$ 与体积完全抵消，参考核同样协变；普通磁点原已分层归一。故对**固定** $z$，
$$
       \partial_t H(t,z)=
                         \sum_{p,q\ge0} z^{p+q} I_{pq}(t+qb).
$$


置
$$
            P(t,z)=\sum_{p,q\ge0} z^{p+q}
                                    \int_t^{t+qb} I_{pq}(s)\,ds .
$$
这里 $P(t,z)$ 是矩阵原函数，与基点 $P$ 区分。它和 $P_z$ 在所用闭盘上均为 $O(a(t))$，由 (4) 和全峰直接求和。因此
$$
       \partial_t(H-P)(t,z)=\sum_{p,q\ge0} z^{p+q} I_{pq}(t).
$$
在右边相加 (3)，以 $D(z),E(z)$ 分别记 $D_p,E_q$ 的正次幂级数，得
$$
 \begin{split}
      {}-J(t,z)&+(1-M^+ C^{-1})\,\dot C\, (1-C^{-1}M^-)\\
              &-D(z)(1-C^{-1}M^-)-(1-M^+ C^{-1})E(z).
 \end{split}                                                       \tag{5}
$$
在 $z=z_t$ 以 $\ell_t,w_t$ 左右相乘。含左因子的项自动消失。右因子本身作用于 $w_t$ 为 $O(a(t))$，因为
$$
            M_{0,-q}(t)=M_{q,0}(t-qb),\qquad
                  \|M^-(z)-M^+(z)\|\le C a(t)
$$
由[消元微分 (2)](marked.md#有限矩阵与结论)按时间积分即得，又 $D(z)=O(a(t))$。故 (5) 只余 $-\ell_t J(t,z_t) w_t+O(a(t)^2)$。

对谱根等式微分，由 (1) 有 $b d'=\ell_t (\partial_t H)(t,z_t)w_t$。取
$$
                 \widetilde d=d-b^{-1}\ell_t P(t,z_t) w_t .
$$
因两端及根位置的导数都是 $O(a(t))$，上述计算给出 (2)。特别在有不动端点时，$a\to0$ 保证修正不改真实根的端值。
