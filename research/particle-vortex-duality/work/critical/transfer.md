# 不要求磁二点倍增的流谱下界

**研究推导，待复核。** 取[长尺度也受控制的红外极限](horizon.md#两个长度)，记 $S(r)$ 为极限单位反荷二点，$F(q)$ 为同一极限中真空磁通的协方差乘子，$p$ 为每点上界指数。下文把[正方形下界](square.md#结论)中的四点及轴向二点比都消掉。额外用到的是整个长度区间的实源及单极压强界。

## 结论

有共同常数 $C$ 使
$$
       \boxed{\qquad
              S(r)\le C r^{-2p}\,K(r),\qquad
                  K(r)=r F(1/r),\quad 0<r<\infty .
          \qquad}                                                   \tag{1}
$$
由[磁标量谱 (1)](half.md#二点谱)，$S(r)=r^{-1}\int e^{-mr}\,d\rho(m)$，常量项因聚簇为零。因此
$$
               F(q)\ge c q^{\,2-2p}\int e^{-m/q}\,d\rho(m).         \tag{2}
$$
若磁场非零且 $p<1$，真空流质量谱总量必为无穷，且 $F(q)$ 在高频至少按 $q^{2-2p}$ 增长。若 $\rho$ 总量无穷，则还须有 $q^{2p-2}F(q)\to\infty$。在任何满足 $S(r)\gtrsim r^{-2p}$ 的长度集合，流谱同时有 $F(1/r)\asymp 1/r$。没有对一般质量或任意临界极限断言 $S$ 达到此量级。

## 正面的小片

取单位反荷 $A=0,B=r e_1$。记 $[\cdot]_{A,B}$ 为含这两点的未再归一积分。按[六片外壳](shell.md#事件的横向平移)，把截断的长度改为 $r/10$，使六片外流的和读得一。只有正向第一片与线段 $AB$ 相交，该片的时间支撑在 $[0.4r,0.5r]$。将它再乘一枚横向光滑截断 $\eta(x_\perp/(\epsilon r))$，其中 $\eta$ 在单位圆盘为一，支在半径二内，$0<\epsilon<1/100$。所得小片为
$$
        X_\epsilon=Z\big(r^{-1}e_1 \alpha(x_1/r)
                                      \eta(x_\perp/(\epsilon r))\big).
$$
这里 $\alpha$ 固定光滑。则
$$
                |[X_\epsilon]_{A,B}|
                         \le C\sqrt\epsilon\, S(r/2).             \tag{3}
$$

确实，以第一轴为时间，切口在 $r/4,3r/4$。在每个物理预极限，以与 $\epsilon r L$ 可比的 $a\in d\mathbb N$ 作为[法向板的长度单位](array.md#板界)。先固定 $r,\epsilon$，则 $a\le T$ 对充分大的 $L$ 成立。因 $D_a\le A$，法向板 (1) 的常数共同。小片在 $a$ 单位内的横向支撑有界，幅度及固定阶横向导数为 $O(\epsilon)$，持续时间为 $O(1/\epsilon)$。复剂量 $z$ 的板范数至多
$$
            \exp\{C(\epsilon |z|^2+\epsilon^2|z|^3)\}.
$$
在 $|z|=\epsilon^{-1/2}$ 用 Cauchy 估计一次导数。两个端点反射范数的乘积恰为归一的 $r/2$ 二点。由固定配置上的[混合收敛](functional.md#共同子列及碰撞)得 (3)。这里切口的选择与 $\epsilon$ 无关。

## 把其余片反射到真空

负向第一片可由一张第一轴法向的镜面与两荷分开。其它四片也分别有这种镜面。正向第一片的余项按另两坐标的带号投影作光滑分割，支撑上至少一项绝对值为 $\epsilon r$ 的正固定倍以上，故有与两荷分开的对应坐标镜面。只需固定个小片，至镜面的间隙及各点镜距均至少 $c_\epsilon r$。

每个这样的流窗 $X$ 在空侧的反射平方不超过普通真空二阶矩，至多 $C_\epsilon K(r)$，用[单频比较](crossing.md#只看一枚正动量)。点侧的反射平方含四枚荷，互距至少 $c_\epsilon r$。由[联合旋转](rotate.md#结论)，可另选一根时间轴使四个投影互距仍至少 $c'_\epsilon r$。只须在球面删掉有限个窄带。两端各留一小段，最外点的反射范数各至多 $\sqrt{S(c''_\epsilon r)}$。两枚中间点各付 $C_\epsilon r^{-p}$ 的板范数。这个估计是[两面正传播式 (3)](operator.md#两面正传播的点单极)在此处的全尺度版，因[全尺度逐点界 (3)](horizon.md#两个长度)不把最近邻距离截在一。在板数复制中每个内部标号都在其它标号的 $c''_\epsilon r$ 之外，所以该费用对 $r>1$ 也成立。或者在预极限选边长与 $c''_\epsilon r L$ 可比的几何胞，按[居中单极板的复制](../bound/sandwich.md#一个格板的反复拼接)，将每点常数换成 $U_1/s_L$，再取极限。

于是原点侧反射范数至多 $C_\epsilon r^{-p}\sqrt{S(\lambda_\epsilon r)}$，其中 $0<\lambda_\epsilon<1$。合并全部流窗与 (3)，Ward 给
$$
       S(r)\le C\sqrt\epsilon\,S(r/2)
           + C_\epsilon r^{-p}\sqrt{K(r)S(\lambda_\epsilon r)} .     \tag{4}
$$

## 递推吸收

先取 $\epsilon$ 使 $C\sqrt\epsilon\,2^{2p+1}\le1/4$，固定相应的 $\lambda=\lambda_\epsilon$。再用 Young 不等式取第二项中 $S(\lambda r)$ 的系数至多 $\lambda^{2p+1}/4$。记 $U(r)=r^{2p} S(r)$，有
$$
          U(r)\le a U(r/2)+b U(\lambda r)+C' K(r),\qquad
                           2a+b/\lambda\le1/2 .
$$
$U$ 由[全尺度磁二点界](horizon.md#两个长度)一致有界。又 $K(c r)\le c^{-1}K(r)$ 对 $0<c<1$ 成立。将上式反复代入，第 $j$ 层源项总和至多 $2^{-j} C' K(r)$，末端余项至多 $(a+b)^j\sup U$。求和即得 (1)。这里全过程未除过 $S$。
