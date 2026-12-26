# 以早期根簇容量放大真实场磁化

**研究推导，待复核。** 取[根容量递推](potential.md)的三维最近邻 $N=2,3$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。用 $M(h)$ 表示原球面沿单轴加齐场 $h>0$ 后的真实磁化。保持原零场平移不变态的 $X$ 轴绝对值记录，改变条件 Ising 边强至 $t r_i r_j$、场为 $h r_i$。记冻结自由图根磁化乘 $r_0$ 后的记录平均为 $\widehat M_t(h)$。仍写 $C_0^a$ 为原开边按 $r_i r_j$ 喷洒到时刻 $a$ 的根簇。

## 结论

对 $0\le a<a+s\le1$、$0<h\le1$ 和每个整数 $k\ge1$，有
$$
 \boxed{\quad
      \widehat M_{\beta+a+s}(2h)
       \ \ge\ c\, \mathbb E[1-e^{-2h|C_0^{a+s}|}]
       \ \ge\ c' s^2\,\mathbb E\min\left\{1,
                 M(h)\sqrt{c_{D_k}(C_0^a)}\right\}.
       \quad}                                                       \tag{1}
$$
有限簇外的标记率按一计。于是对 $h$ 充分小，$k=\lfloor\frac1{100}\log_2(1/h)\rfloor$，
$$
     \boxed{\qquad
          \widehat M_{\beta+a+s}(2h)\ge c s^2 M(h)\psi_a(k) .
             \qquad}                                                \tag{2}
$$
因为[实场压强幂界](../sampling/sparse.md)及凸性给 $M(h)\le C h^{3/61}$，而 $c_{D_k}\le M_k\le C2^{2k}$。在 XY 每个无磁化发散点，取 $0<a=s\le1/2$ 固定，用[容量递推 (2)](potential.md#结论)，得到
$$
            \frac{\widehat M_{\beta+2s}(2h)}{M(h)}
                    \ge c_s \exp(c_s\sqrt{\log(1/h)}).
$$
这些估计固定的是原温度抽到的表，尚未证明相应增强后的冻结图有正自发磁化。

## 从正交方向读硬钉的代价

先用零场有限偶周期。固定一组不交的点集 $A,B$，在 $A$ 上取非负表 $f$，原零场单轴二点满足 $K(f,f)\le1$。记 $\mu^B$ 为在 $B$ 上全钉 $Y+$ 后的自旋律，$m_f(B)=\mu^B Y(f)$。则
$$
                    I(A,B)\ge c\,m_f(B).                           \tag{3}
$$
这里 $I$ 为[同向和正交之差](stiffness.md)。由该文的扩张单调性，第一组用 $f$ 场的同向与正交之差是下界。令 $F(q)$ 是该场与 $Y$ 方向夹角余弦为 $q$ 时的对数配分。由[余弦的零点分解](../interface/spare.md#一条坐标线)，$F(1)-F(0)\ge F'(0)/2$。而
$$
          F'(0)=\frac{\mu^B[Y(f)e^{X(f)}]}{\mu^B e^{X(f)}}
                        \ge e^{-1/2}\mu^B Y(f).
$$
事实上给定半径后 $Y(f)$ 的条件均值非负，$X$ 符号独立于垂直方向且为零场，所以分子至少为 $m_f(B)$。硬钉在 $Y+$ 时，$X$ 半径及其上的零场符号指数矩受原自由表上界，参见[极端半径](../resample/spray.md#半径的最大外界和最小外界)。零场上界由[两色 Wick 比较](../doubling/split.md#分量配对与指数矩)至多为 $e^{1/2}$。这证明 (3)。

## 后验磁化的小均值区间

按[真实场的独立钉扎](../resample/pin.md#独立钉扎支配真场)，取真实球面 $hY$ 场及其条件下的独立计数 $L_i\sim\operatorname{Poisson}(h(1+Y_i))$，以独立 $\operatorname{Poisson}(2h)$ 上包络非零的点作 $B$。记
$$
          Z=\mathbb E_h[Y(f)\mid L],\qquad M_f=\mu_h Y(f).
$$
把 $m_f(B)$ 定义在包括 $B$ 碰到 $A$ 的一切情形。由钉扎比较 $0\le Z\le m_f(B)$，$\mathbb E Z=M_f$。还成立
$$
             \boxed{\qquad
                   \mathbb E Z^3\le 4 M_f^3+3 M_f .
                \qquad}                                            \tag{4}
$$
事实上在给定 $L$ 的自旋律下，单点多出的因子是 $(1+Y_i)^{L_i}$。给定全部 $|Y_i|$ 后，$Y$ 符号为场非负的铁磁 Ising。因此 $Y(f)$ 的条件三阶矩至少为条件均值的三次方，按三个单项式的 Griffiths 逐项应用即可。该条件均值非负，按 Jensen 撤掉 $|Y|$，得 $\mathbb E Z^3\le\mu_h Y(f)^3$。

用[正纵场下的单向系数比较](../anisotropy/clock.md#有效的荷矩母函数)，或直接对 $\mu_h e^{z Y(f)}$ 取 Lee–Yang 多项式逼近。常数项归一以后根在闭左半平面，故为 $1+bz+cz^2$ 一类因子的积，$b,c\ge0$。逐系数上估为
$$
                \mu_h e^{z Y(f)}\le_{\rm coeff}
                      \exp\{z M_f+z^2\mu_h[Y(f)^2]/2\}.
$$
这也可在所引比较中取两荷相等。三次系数给 $\mu_h[Y(f)^3]\le M_f^3+3M_f\mu_h[Y(f)^2]$。纵向方差至多 $K(f,f)\le1$，见[随机钉扎 (3)](../resample/pin.md#任意一组起点)，得到 (4)。

从而取 $H=4(1+M_f)$，有 $\mathbb E[Z\mathbf1_{Z>H}]\le M_f/2$，所以
$$
               \mathbb E_B\min(1,m_f(B))\ge c\min(1,M_f).           \tag{5}
$$
这里小均值时仍保留一次幂。只用未按均值缩小的方差上界会损失这一点。

## 回到喷洒

令 $A=C_0^a$。在 $D_k\cap A$ 的最小能量概率质量上乘 $c_1\sqrt{c_{D_k}(A)}$ 得 $f$。按[二进能量上界](growth.md#由方块人数求容量)选 $c_1$ 使 $K(f,f)\le1$。先固定 $k$，可按有限批支撑同时在充分大的周期图中做到这一点，容量用全格 $M_j$ 计算。使上节的 $B$ 独立于这份喷洒试验。

给定 $A,B$ 及从 $B$ 出发的时刻 $a$ 可达集。若两侧未相交，由[两次时钟 (1)](stiffness.md#条件不相连概率)、扩张单调性和 (3)，后续 $s$ 内到达 $B$ 的条件概率至少是 $c s^2\min(1,m_f(B))$。已经相交时同样成立。先按 $B$ 平均用 (5)，再对 $A$ 平均。由于 $M_f$ 就是当前周期的真实齐场均值乘 $\sum f$，这给出 (1) 的第二步下界。

最后送周期边长到无穷。左边标记概率由簇大小截断取极限，右边只看有限窗内哪些点与根相连，按[有限见证](junction.md#对保留原开边的用途)取极限，正场真实周期均值收敛到 $M(h)$。第一步下界为[喷洒后的振幅补回](../resample/pin.md#补回外场上的真实半径)。这就证明 (1)。
