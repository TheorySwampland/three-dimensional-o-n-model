# 一次正场屏蔽下，热磁位移的有限稍高于一次的矩已给正质量

**研究推导，待复核。** 取[质量塌缩的局部探针](nearzero.md)相同的三维最近邻自由 XY、$R,b_R,\mu_R,X_R,h_0$ 和
$$
                     Rm_T(b_R,h_0)\ge a>0 .
$$
无需柱曲率。记 $\nu_R=X_R^{-1}\sum_xG_{b_R}(x)\delta_{x/R}$，设沿所用列有局部弱极限 $\nu$。则
$$
     \boxed{\qquad
       \liminf_R\mu_R>0
        \quad\Longleftrightarrow\quad
        \int(1+|x|)^{1+\epsilon}\,d\nu(x)<\infty
                           \quad\text{对某个 }\epsilon>0 .
         \qquad}                                                    \tag{1}
$$
更精确地，若沿一条子列 $\mu_R\to0$，则对充分大 $L$
$$
    \boxed{\qquad
      W(L)=\int \min\{1,(|x|_\infty/L)^{3/2}\}\,d\nu(x)
                   \ \ge\ c\,L^{-1}\log^{-4}(2L).
          \qquad}                                                    \tag{2}
$$
所以在 (1) 中换成有限的 $\int(1+|x|)\log^4(2+|x|)\,d\nu$ 也成立。仅需在格距极限的位移测度上读这些矩。若 $\nu$ 为无限测度，(2) 自动成立。

## 两个直径

以 $G$ 表原格点积，$g$ 为轴值，$X_i$ 为第一色，实际逆温 $b_R$。对 $i_1,\ldots,i_4$ 这四枚可重合的点，由[同色 Wick 和余弦 Ginibre](../mass/screen.md#三枚自由标签中的远端)
$$
    0\le -\kappa(X_1,X_2,X_3,X_4)
            \le C\big[G(i_1-i_3)G(i_2-i_4)+
                        G(i_1-i_4)G(i_2-i_3)\big]
$$
并可任意置换，左侧下标只表示标签。用最大范数，把总直径加一按二进档 $d$ 归类。有以下两种上盖。

* 若每枚点在距它 $d/16$ 内都有另一枚点，则 $d$ 充分大时，四点可分成两对小簇，跨簇距离都 $\gtrsim d$。取两条均跨簇的两种配法，费用至多 $C g(\lfloor c d\rfloor)^2$。
* 若有孤立点，令其余三点直径加一在二进档 $r\le d$。三点中有一枚距另外两枚都至少 $c r$，有界 $r$ 时允许重合。选取孤立点不与这一枚配对的两种配法，费用至多 $C g(\lfloor c d\rfloor)g(\lfloor c r\rfloor)$。

有界 $d$ 直接取 $g(0)=1$。固定任意一枚点为原点，另三枚在 $Q_{LR}$，第一种点表数至多 $C d^9$，第二种至多 $C d^3r^6$，与原点处在哪一簇无关。因为 $d^3r^6\le d^{9/2}r^{9/2}$，可把两种相加得到
$$
 0\le -\kappa\left(X_0,\sum_{Q_{LR}}X,\sum_{Q_{LR}}X,\sum_{Q_{LR}}X\right)
       \le C\left(\sum_{d\le C LR}^{\rm dyad}
                           d^{9/2}g(\lfloor c d\rfloor)\right)^2 .
$$
每个 $d^3 g(\lfloor c d\rfloor)$ 由半径 $\asymp d$ 的同温壳质量上盖，取一范数半径小于 $c d$ 的一片即可，各片有界重叠。小 $d$ 单独留常数。于是右端除以 $R^3 X_R^2$ 后，在送格距时的上极限至多
$$
                   C\left(\int_{Q_{C L}}|x|_\infty^{3/2}
                                      d\nu(x)\right)^2
                       \le C' L^3 W(L)^2 .                         \tag{3}
$$
可以用稍大的闭盒取得这一上盖。此处保留了两段距离的对称权重，比只用一次远距三阶矩更有利。

## 回到正场读数

沿 $\mu_R\to0$ 用[中心磁化的两个读数](nearzero.md#只读一个局部正场) $D(x),D_L(x)$，自变量是相对剂量的平方。由同页[端点下界 (5)](nearzero.md#全格在李杨边的下界与局部磁化的上界)，对每个固定 $0<u\le1/4$，
$$
         \liminf_R[D(u^2)-D(2u^2)]\ge c_a u/\log^6(2/u).
$$
只保留距根坐标一至多 $2u^2$ 的谱，两个分母的倒数之差至少 $c/u^2$。对第一项，(3) 号[局部截场](nearzero.md#只读一个局部正场)的余项在格距上极限至多 $C W(L)$。确实先用固定剂量 $u$ 的真实横向质量下界去掉任意远的尾，再用 $K_h\le G/2$，最后送外半径。第二项直接以下界 $D_L(2u^2)$ 代替。由[单点磁化的首矩](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，局部差
$$
           D_L(u^2)-D_L(2u^2)
      \le C \frac{H_0^2 u^2}{R^3 X_R^2}
             [-\kappa(X_0,\sum_{Q_{LR}}X,\sum_{Q_{LR}}X,\sum_{Q_{LR}}X)] .
$$
故 (3) 给
$$
                   c_a u/\log^6(2/u)
                      \le C W(L)+ C u^2 L^3 W(L)^2 .
$$
取 $u=L^{-1}\log^2(2L)$，这就是 (2)。若 $\int (1+|x|)\log^4(2+|x|)d\nu<\infty$，则 $L\log^4(2L)\,W(L)\to0$，只须用该可积函数的常数倍作支配，逐点极限为零。反向由[真实几何尾](../mass/limit.md#同一格距和磁单位)，$\liminf\mu_R>0$ 时 $\nu$ 有严格正的指数矩。
