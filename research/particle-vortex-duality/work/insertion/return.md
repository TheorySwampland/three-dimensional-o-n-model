# 从单个环面的绕数回到同尺度压强

**原格定理，研究推导待复核。** 固定正逆温，三维零场最近邻铁磁余弦 XY。只在一座边长 $m\ge4$ 的立方环面读一个方向的真空净绕数 $W_m$。$p_m$ 是该环面的单位体积对数配分，$p_\infty$ 是热力学极限。置
$$
       F(m)=m^3(p_m-p_\infty),\qquad
       L_m(s)=\log\mathbb E_m e^{sW_m}.
$$
不用 $m$ 之前或之后的任何尺度假设。对每个 $s>0$，
$$
   \boxed{\qquad
     0\le F(m)\le
      \left[\prod_{k=0}^\infty
           \left(1+\frac{\pi^2}{4^{k+1}s^2}\right)^3-1\right] L_m(s).
                 \qquad}                                            \tag{1}
$$
这是[同号双盖](../../../ising-to-o-n/work/embedding/cover.md)与[净流二次下界](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)合用的同尺度版。积在每个固定 $s>0$ 有限，大 $s$ 时方括号是 $O(s^{-2})$，小 $s$ 时至多 $\exp(C(1+|\log s|)^2)$。

## 一个方向的一步

从 $m$ 立方体开始，依次将三方向各自加倍，然后按同一顺序反复进行。当前长方环面记为 $G$，$v=|G|/m^3$，下一步准备加倍的轴长为 $qm$。写
$$
         \delta_G=m^3(p_m-p_G),\qquad
         a=2\log Z_G-\log Z_{G'},
$$
$G'$ 表示加倍后，$Z_G$ 是零偏移配分。由[双盖代价 (4)](../../../ising-to-o-n/work/embedding/cover.md#横向加倍下的概率比较)，
$$
       0\le\delta_{G'}-\delta_G=\frac{a}{2v}
              \le\frac{\pi^2}{8v}\operatorname{Var} W_G ,             \tag{2}
$$
$W_G$ 就读这一轴。另一方面，在原立方体及 $G$ 的这根方向，每条正向边都给相同的指数权 $s/m$。因绕数跨层不变，总偏移沿原立方为 $sW_m$，在 $G$ 为 $qs W_G$。将原立方到 $G$ 的各次加倍都用于[同号双盖不等式 (1)](../../../ising-to-o-n/work/embedding/cover.md#同号纯虚双盖)，包括这根轴自身曾经的加倍，得到
$$
   \frac{q^2s^2}2\operatorname{Var} W_G
       \le \log\mathbb E_G e^{qs W_G}
       \le v\big(L_m(s)+\delta_G\big).
$$
第一步是两独立流的和差 Gram 给出的指数矩二次下界。最后一步中每一次选定目标轴后，均从原立方出发施加同一边偏移，原立方的对称性使 $L_m(s)$ 不随目标轴而变。这里保留**已经发生的**零偏移压强差，尚未放大到 $F(m)$。

合用 (2) 得
$$
            L_m(s)+\delta_{G'}
              \le \left(1+\frac{\pi^2}{4q^2s^2}\right)
                                \big(L_m(s)+\delta_G\big).
$$
每个 $q=2^k$ 只用三次。起点 $\delta_G=0$，整轮后的终点沿立方体趋于 $F(m)$，即得 (1)。同一推导的有限步版本也允许不同方向各自不同的正剂量及起始上界。

## 单个零绕数概率已经足够

记 $T_m$ 为横截面 $m\times m$ 周期的普通角层转移，
$$
   H_m=\log\operatorname{Tr}(T_m/\|T_m\|)^m,\qquad
   D_m=-\log\mathbb E_m\cos(\pi W_m/2).
$$
在任意稀疏、趋于无穷的偶数列上，以下等价，
$$
   \boxed{\quad
       F(m)=O(1)
       \quad\Longleftrightarrow\quad H_m=O(1)
       \quad\Longleftrightarrow\quad D_m=O(1)
       \quad\Longleftrightarrow\quad
              \inf_m\Pr(W_m=0)>0 .
       \quad}                                                         \tag{3}
$$
所有项均在同一 $m$。由[热迹与压强 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)，$H_m\le F(m)$。后三项的同尺度比较见[从一个原子到所有实角 (2)–(6)](../../../ising-to-o-n/work/ising-ii/winding.md#从一个原子到所有实角)。说明如何从后三项回到 $F(m)$。

已有三个方向全部实扭角的一致界。依[横向加倍 (5)](../../../ising-to-o-n/work/ising-ii/winding.md#横向加倍的关键比较)，每次加倍以后其余轴仍有零绕数下界，故仍有全部实角上界；刚加倍轴的归一化幂迹随幂次不增，故也如此。至多三步即可，因而
$$
       m^3(p_m-p_{2m})\le C,\qquad
       H(m;2m,2m)\le C .
$$
后一项是横截面 $2m\times2m$、时间长 $m$ 的同类幂迹对数。在此横截面，各总荷扇区的相对基态能量 $E_q$ 满足 $E_{2q}\le4E_q$ 及 $E_q\ge|q|E_1$。由[热迹的小剂量推导 (5)–(6)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)，$mE_1$ 有固定正下界，否则一批任意多的二幂荷首态同时贡献近一，违反幂迹上界。因此有某个固定 $s_0>0$ 使
$$
              L_{2m}(s_0)\le H(m;2m,2m)\le C .
$$
代入 (1)，得到 $F(2m)\le C'$，再由
$F(m)=m^3(p_m-p_{2m})+F(2m)/8$ 得 (3)。仅用了同一 $m$ 的输入，不必另选一列好的较大环面。这里也可推得任一固定次加倍后的 $F$ 有界，未反向传到更短周期。

## 只测一张环面上的非恒定波形

令 $b_m$ 是[正弦](wave.md)或[尖峰](peak.md)的横向波形，$m$ 为四的倍数。记
$$
        Y_m=m^{-1}\sum_{t,x,y} b_m(x)b_m(y) I_0(t,x,y),
       \qquad L_m^b(s)=\log\mathbb E_m e^{sY_m}.
$$
周期就是测量环面的边长。两个半波具有镜像和反号关系，且 $m^{-1}\sum_x |b_m(x)|\ge c_b>0$ 于充分大 $m$。由[横向分片 (3)](wave.md#横向分片始终留在大环面)，把四个半波片的系数取成全部相同，再对两个方向的平移平均，得
$$
                  L_m(c_b^2 s)\le L_m^b(s) .
$$
因此由 (1) 和[压强比较 (2)](wave.md)直接有
$$
     \boxed{\qquad
      m^3\Gamma_m^b(s)
          \le \prod_{k=0}^\infty
              \left(1+\frac{\pi^2}{4^{k+1} c_b^4 s^2}\right)^3
                  \log\mathbb E_m e^{sY_m} .
                \qquad}                                              \tag{4}
$$
这里上界前的零偏移压强代价已经吸收到同一个波形的增压中。单个孤立尺度上只假设 $L_m^b(s_0)$ 一致有界，即可用该波形的热力学压强结论。对尖峰这给出[临界及升温的全阶重叠](union.md)。未从单个 $W_m$ 的读数单独推出单个 $Y_m$ 的指数矩上界。
