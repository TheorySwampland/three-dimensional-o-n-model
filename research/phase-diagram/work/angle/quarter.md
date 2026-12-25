# 两组同转的第一角谐波和四组源的异色协方差

研究推导，待复核。先取任意 $N\ge2$ 的有限铁磁球面图。两组外源在同一张平面上的投影原先处在同一闭象限，允许每个方向不同。把第二组的全部平面投影同时反号，其对数配分损失非负，并与相对转角下对数配分的第一余弦系数相差至多一个对数因子。应用于四组纯色源，与[反号控制混合导数](mixed.md)联用，只在异色接触上多出协方差项。

## 同转

令 $R_\theta$ 只绕选定平面转动。外场为 $a_i+R_\theta d_i$，两张表的平面投影均在闭第一象限。平面外可带任意实场及[平面荷定理](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)允许的平面外负二次势，平面边须无定向偏差。写 $F(\theta)$ 为实对数配分，$H=3+\sum_i\|\operatorname{proj} d_i\|$。则
$$
 \boxed{\quad
      0\le B:=\frac1\pi\int_{-\pi}^\pi F(\theta)\cos\theta\,d\theta
        \le L:=F(0)-F(\pi)
        \le C\log H\ B,\qquad B\le4[-F''(0)] .
      \quad}                                                       \tag{1}
$$
更一般地，$|\theta|<\pi/2$ 时
$$
              F(\theta)-F(\pi-\theta)\ge\tfrac12\cos\theta\,B .
                                                                     \tag{2}
$$
若所有平面源同在宽度 $\pi/2-\delta$ 的一段弧内，$\delta>0$，还有 $-F''(0)\le C_\delta B$。

取 $z=e^{\mathrm i\theta}$，用[反号导数](../interface/turn-source.md#右半平面内没有零点)中的 Laurent 多项式逼近。对每个 $\operatorname{Re} z>0$，源的两种荷的辐角在分别取相反符号后，都来自 $[0,\pi/2]$ 及其平移 $\arg z$。总宽度小于 $\pi$。反向共转两列荷使其同时有正实部，不改变多项式，因为总次数相等。零投影点可先补小的第一象限内源再取极限。故逼近多项式的零点只在闭左半平面，且充分大指标时在单位圆上严格正。

同所引证明，每对反演根取内根 $\lambda_l$，置
$$
       u_l=-2\operatorname{Re}\lambda_l/(1+|\lambda_l|^2),\qquad
       v_l=-2\operatorname{Im}\lambda_l/(1+|\lambda_l|^2).
$$
对数配分的逼近式等于常数加 $\sum_l\log(1+u_l\cos\theta+v_l\sin\theta)$，$u_l\ge0,\ u_l^2+v_l^2<1$。单项对 $B$ 的贡献是 $-2\operatorname{Re}\lambda_l\in[u_l,2u_l]$，将 $\log|1-\overline{\lambda_l}e^{\mathrm i\theta}|^2$ 展开可见。对 $L$ 的贡献是 $2\operatorname{arctanh}u_l$，在 $[2u_l,C\log H\ u_l]$ 内。上界仍用[负一附近无零点](../interface/turn-source.md#零点不能太靠近--1)，$1-u_l\gtrsim H^{-2}$。对 (2) 左边的贡献是 $2\operatorname{arctanh}(u_l\cos\theta/(1+v_l\sin\theta))$。对 $-F''(0)$ 的贡献是
$$
                  \frac{u_l}{1+u_l}+\frac{v_l^2}{(1+u_l)^2}.
$$
这就得到 (1)–(2)。有角度余量时，多项式在 $|\arg z|<\pi/2+\delta$ 中仍无零点，故 $|v_l|\le u_l\cot\delta$。全部结论均可由圆上一致收敛和导数收敛取极限。

## 只多出异色接触

考虑[圆周图的四组场](../interface/cone-source.md) $A,D,B,C$。本节用 $B$ 表示第二色的正组，一谐波读数改称 $B_1$。用 $L,a,b$ 分别记两色同时反号、仅第一色反号、仅第二色反号的损失。没有附加的离散符号点。下文协方差只在场 $(A+D,B+C)$ 下算，令 $H=3+\|A+D+B+C\|_1$，
$$
 \begin{aligned}
        U&=\operatorname{Cov}(Y_A,Y_D)+\operatorname{Cov}(X_B,X_C),\\
        V&=-\operatorname{Cov}(Y_A,X_C)-\operatorname{Cov}(Y_D,X_B),\\
        V'&=-\operatorname{Cov}(Y_A,X_B)-\operatorname{Cov}(Y_D,X_C).
 \end{aligned}
$$
每一项均非负。事实上给定第一色的全部振幅，符号为两份独立非负场 Ising。各自的同色场和读数随本色振幅递增，点对协方差非负。两振幅表反向，再用[振幅的 FKG 格条件](../interface/diameter.md#一张冻结圆周图上的两个方向)。

取 $(A,B)$ 与 $(D,C)$ 为同转中的两组。两组同时同角转动不改配分，故 $-F''(0)$ 等于两组角的混合导数，即 $U+V$。交换 $B,C$ 给 $U+V'$，终点配分由全局 $Y$ 反射不变。由 (1) 和[两组混合响应 (5)](mixed.md#四组场) 得
$$
      \boxed{\quad
         L\le C\log H\,[a+b+\min(V,V')].
           \quad}                                                   \tag{3}
$$
每个连通分量也可以单独选取两种分组中较小的一种。若采用 $B_1$，则不需检验 $V,V'$，但积分中包含非正象限的角。

异色项不能直接按 $a+b$ 估计。例如取四个互不相连的普通点，每个点同时接一组第一色场、一组第二色场，按 $(A,B),(A,C),(D,B),(D,C)$ 分派，接入强度全为一。此时 $L=a=b=0$，但两种 $V$ 都严格正，因为单点两种条件均值随第一色振幅严格反向。这说明即便在全正场上已有全部混合导数控制，仍需消去配分中只读异色接触的部分，或直接估计第一余弦系数。
