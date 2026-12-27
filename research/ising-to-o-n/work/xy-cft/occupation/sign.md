# 对称矩阵下近一条直线的速度变号

**实变量引理，研究推导待复核。** 推广[标量两端估计](../comparison/stop.md)。本页不要求矩阵有谱隙，也不要求该直线是某一时刻的特征线。

## 两端估计

设 $E$ 为有限维实内积空间，$e$ 为固定单位向量，$S$ 为实对称矩阵。令 $p(t)=H+\min(t,T-t)$，$f=p^{-8}$，$w=|v|$。设 $S,v$ 在 $[0,T]$ 绝对连续，且
$$
 \begin{aligned}
      \|S\|&\le C,\qquad |v'+Sv|\le C(w^2+f),\qquad
                          \|S'\|\le C(w+f),\\
        |v-\langle e,v\rangle e|&\le\tfrac14 w+C f.
 \end{aligned}                                                       \tag{1}
$$
则当 $H$ 充分大，若 $w(z)\le C_0 p(z)^{-7}$，便有
$$
       \boxed{\quad \min\left(\int_0^z w,\int_z^T w\right)
                               \le C_1 H^{-6}.\quad}                 \tag{2}
$$
门槛及常数只依赖 $C,C_0$。特别，取 $C_0=2C+1$，删去两端各 $C_1 H^{-6}$ 的绝对长度后，余下的开段若非空，$\langle e,v\rangle$ 保持严格同号。若用 $o(1)w$ 代替 (1) 的 $w/4$，则对每份子段 $J$ 一致有
$$
     \int_J w\le (1+o(1))\left|\int_J\langle e,v\rangle\right|
                                  +O(H^{-6}).                       \tag{3}
$$
这里只用 $w\le|\langle e,v\rangle|+o(1)w+Cf$ 及 $\int f=O(H^{-7})$。

## 在小速度点作一次谱切分

设 $z\le T/2$，否则反向并将 $S$ 换成 $-S$。写 $p_0=H+z$。令
$$
        P_+=\mathbf1_{(1/p_0,\infty)}(S(z)),\qquad P_-=1-P_+ .
$$
取 $\|P e\|\ge1/\sqrt2$ 的一侧 $P$，并在**整段**使用这同一个投影。记 $u=|Pv|$，则
$$
       w\le C_2(u+f),\qquad
       d(t)=\|S(t)-S(z)\|,\quad |d'|\le C_3(u+f).                  \tag{4}
$$
确实由 (1)，$u\ge 2^{-1/2}(3w/4-C f)-w/4-C f$。这一步允许 $v$ 短时刻过零，也允许 $S$ 的特征方向缓慢漂移。

若取到 $P_-$，从 $z$ 向左用路程时间 $s=z-t$，有
$$
              \partial_s u\le (1/p_0+C_4 d)u+C_4(u^2+f).
$$
因 $P$ 与 $S(z)$ 对易，冻结矩阵的二次型用谱上界，余量至多 $d w$，对 $f$ 的系数用 $d\le 2C$。在 $u=0$ 的集合上导数几乎处处为零。此时 $p=p_0-s$，直接用[朝近端估计 (4)](../comparison/stop.md#朝近端估计)，得到 $u\le C_5 p^{-7}$，故 (2) 成立。

若取到 $P_+$，先向右走到 $T-z$。有
$$
                u'\le (-1/p_0+C_4 d)u+C_4(u^2+f).
$$
在 $C_4(d+u)\le1/(2p_0)$ 的区间上，积分给
$$
          \sup u\le C_6 p_0^{-7},\qquad
               \int u\le 2C_6 p_0^{-6}.
$$
这里 $\int_z^{T-z} f\le 2 p_0^{-7}/7$，估计与两端相距多远无关。由 (4) 得 $d\le C_7 p_0^{-6}$，故临时条件严格保持。剩下右端一段在起点仍有 $-1/p_0+C_4d\le1/p_0$，再用一次朝近端估计得 (2)。两侧使用同一切分的互补谱，避免了对归一方向 $v/w$ 求导。
